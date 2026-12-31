"""Synthetic offer membership, interpretation and replay checks."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from commons_engine import Engine, encode, parse
from examples import offers


DEFAULT = dict(offers=["premise", "conflict", "absent"], minimum=1, maximum=100,
               requireUnique=True, canWrite=True)
STATES = ("supported", "withdrawn", "conflicting")


class OfferTests(unittest.TestCase):
    def test_contracts(self):
        ranges = ((0, 1), (1, 1), (1, 100), (1, 101), (100, 100), (101, 102))
        for rule, (low, high), unique, write in product(STATES, ranges, (True, False), (True, False)):
            request = dict(DEFAULT, minimum=low, maximum=high, requireUnique=unique, canWrite=write)
            with self.subTest(rule=rule, request=request):
                report = offers.compare(request, rule=rule, full=True)
                self.assertTrue(report["synthetic"])
                self.assertFalse(report["published"])
                self.assertIsNone(report["identity"]["approval"])
                self.assertEqual(report["available"], ["conflict", "premise"])
                evidence, = report["ruleEvidence"].values()
                self.assertEqual(evidence["status"], rule)
                first, disputed, missing = report["offers"]
                self.assertEqual(missing, {"id": "absent", "present": False})
                self.assertEqual(report["contract"], {k: request[k] for k in request if k != "offers"})
                reader = Engine(report["document"], sha256=report["identity"]["sha256"])
                for entry, key in ((first, "premise"), (disputed, "conflict")):
                    self.assertEqual(entry["id"], key)
                    self.assertIs(entry["present"], True)
                    expected, gaps = None, []
                    if rule == "supported":
                        fails = low < 1 or not write
                        if key == "conflict":
                            status = "conflicting"
                            gaps = [{"id": key, "field": "maximum"}]
                            expected = False if fails else None
                        else:
                            status = "unqualified"
                            expected = not fails and high <= 100
                    else:
                        status = "unresolved" if rule == "withdrawn" else "conflicting"
                    result = entry["result"]
                    self.assertIs(result["value"], expected)
                    self.assertEqual(result["status"], status)
                    self.assertEqual(result["unknown"], gaps)
                    args = dict(report["contract"], id=key)
                    self.assertEqual(result, reader.run("satisfy-contract", **args))
                    if rule != "supported":
                        self.assertEqual(result["trace"], [
                            {"identity": report["identity"], "evidence": report["ruleEvidence"]}
                        ])

    def test_membership_before_evaluation(self):
        for rule in STATES:
            with patch.object(Engine, "run", side_effect=AssertionError("Lookup attempted")):
                report = offers.compare(dict(DEFAULT, offers=["missing"]), rule=rule)
                self.assertEqual(report["offers"], [{"id": "missing", "present": False}])
                evidence, = report["ruleEvidence"].values()
                self.assertEqual(evidence["status"], rule)
            reverse = dict(DEFAULT, offers=DEFAULT["offers"][::-1])
            forward = offers.compare(DEFAULT, rule=rule)
            backward = offers.compare(reverse, rule=rule)
            self.assertEqual(backward, dict(forward, offers=forward["offers"][::-1]))

    def test_source_and_pins(self):
        fixture = parse(offers.FIXTURE.read_bytes())
        for state in STATES:
            report = offers.compare(DEFAULT, rule=state, full=True)
            doc = report["document"]
            if state == "supported":
                self.assertEqual(doc, fixture)
            self.assertEqual(doc["records"], fixture["records"])
            self.assertEqual(report["identity"]["sha256"], offers.PINS[state])
            pair = [doc["records"], doc["rules"]["operations"]["satisfy-contract"]]
            raw = json.dumps(pair, sort_keys=True, separators=(",", ":")).encode()
            self.assertEqual(doc["source"], sha256(raw).hexdigest())
        with tempfile.TemporaryDirectory() as folder:
            changed = Path(folder) / "knowledge.json"
            changed.write_bytes(encode(dict(fixture, edition="2.0.0")))
            with patch.object(offers, "FIXTURE", changed):
                for state in STATES:
                    with self.assertRaisesRegex(ValueError, "digest"):
                        offers.compare(DEFAULT, rule=state)

    def test_invalid_inputs_even_when_blocked(self):
        absent = dict(DEFAULT, offers=["absent"])
        bad = [None, [], {}, dict(absent, extra=0), dict(absent, minimum=101)]
        bad.extend({k: v for k, v in absent.items() if k != missing} for missing in absent)
        for key, values in {
            "offers": (None, ["a", "a"], [], [1], "premise", [""], ["Premise"], ["a\n"],
                       ["x" * 65], [f"x{i}" for i in range(17)]),
            "maximum": (None, False, 1.0, 2**53),
            "minimum": ("0", True, -(2**53)),
            "requireUnique": ([], 0),
            "canWrite": (None, "true", 1),
        }.items():
            bad.extend(dict(absent, **{key: value}) for value in values)
        for request in bad:
            with self.subTest(request=request), self.assertRaises(ValueError):
                offers.compare(request, rule="withdrawn")
        with self.assertRaises(ValueError):
            offers.compare(DEFAULT, rule="other")

    def test_cli(self):
        def invoke(*args):
            return subprocess.run([sys.executable, "-B", "-m", "examples.offers", *args],
                                  capture_output=True, timeout=20)

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "request.json"
            request = dict(DEFAULT, canWrite=False)
            path.write_bytes(encode(request).ljust(65536))
            full = invoke(path, "--full")
            self.assertEqual(full.returncode, 0, full.stderr)
            self.assertEqual(full.stdout, encode(offers.compare(request, full=True)))
            for raw in (path.read_bytes() + b" ", b"\xff", b'{"a":1,"a":1}', b"{"):
                path.write_bytes(raw)
                failed = invoke(path)
                self.assertEqual(failed.returncode, 2)
                self.assertEqual(failed.stdout, b"")
                self.assertNotIn(b"Traceback", failed.stderr)
