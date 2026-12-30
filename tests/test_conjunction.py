"""Research controls for the governed reader. Synthetic evidence only."""
from hashlib import sha256
from itertools import product
import unittest

from commons_engine import DataError, Engine, VERSION, encode
from research.conjunction import example


STATES = ("supported", "withdrawn", "conflicting")
# Columns are the answers when withinLimit is true and false, respectively.
TABLE = {True: (True, False), False: (False, False), None: (None, False)}


class ConjunctionTests(unittest.TestCase):
    def test_decisions_and_evidence(self):
        self.assertEqual(VERSION, "1.1.1")
        for record, field, rule, value, within in product(STATES, STATES, STATES, TABLE, (True, False)):
            with self.subTest(record=record, field=field, rule=rule, value=value, within=within):
                if rule != "supported":
                    decision, gaps, consulted = None, [], ["rule"]
                    status = "conflicting" if rule == "conflicting" else "unresolved"
                else:
                    premise = value if record == field == "supported" else None
                    decision = TABLE[premise][0 if within else 1]
                    gaps = [{"id": "sample", "field": "acceptsKind"}] if premise is None else []
                    consulted = ["record", "field", "rule"]
                    status = "unresolved" if gaps else "unqualified"
                    if "conflicting" in (field, record):
                        status = "conflicting"

                for reverse in (False, True):
                    doc = example(value, record=record, field=field, rule=rule, reverse=reverse)
                    request = {"id": "sample", "withinLimit": within}
                    answer = Engine(doc).run("check", **request)
                    self.assertIs(answer["value"], decision)
                    self.assertEqual(answer["status"], status)
                    self.assertEqual(answer["unknown"], gaps)
                    self.assertIsNone(answer["identity"]["approval"])
                    evidence = {key: doc["evidence"][key] for key in consulted}
                    self.assertEqual(answer["trace"], [{"identity": answer["identity"], "evidence": evidence}])
                    operation = doc["rules"]["operations"]["check"]
                    self.assertEqual(answer["explanation"], operation["explanation"])
                    for actual, data in ((answer["identity"]["sha256"], doc),
                                         (answer["operation_sha256"], operation),
                                         (answer["input_sha256"], request)):
                        self.assertEqual(actual, sha256(encode(data)).hexdigest())

    def test_invalid_requests(self):
        for rule in STATES:
            reader = Engine(example(True, rule=rule))
            for request in ({"id": "sample"}, {"withinLimit": True}, {"id": None, "withinLimit": True},
                            {"id": "sample", "withinLimit": True, "extra": True}):
                with self.subTest(rule=rule, request=request), self.assertRaises(DataError):
                    reader.run("check", **request)
            for argument in (None, 0, 1, "true", [], {}):
                with self.subTest(rule=rule, argument=argument), self.assertRaises(DataError):
                    reader.run("check", id="sample", withinLimit=argument)

    def test_missing_record_precedence_observations(self):
        # Initial hypothesis: reject an unknown selector in every case.
        # Preserve the two contrary observations as reader regressions only.
        for within in (True, False):
            with self.assertRaisesRegex(DataError, "unknown identifier"):
                Engine(example(True)).run("check", id="absent", withinLimit=within)
            for rule, status in (("withdrawn", "unresolved"), ("conflicting", "conflicting")):
                doc = example(True, rule=rule)
                answer = Engine(doc).run("check", id="absent", withinLimit=within)
                self.assertIsNone(answer["value"])
                self.assertEqual(answer["status"], status)
                self.assertEqual(answer["unknown"], [])
                self.assertEqual(answer["trace"], [
                    {"identity": answer["identity"], "evidence": {"rule": doc["evidence"]["rule"]}}
                ])

    def test_invalid_document_and_edition_drift(self):
        for doc in (example(1), example("true"), example(True) | {"contract": "unsupported"}):
            with self.assertRaises(DataError):
                Engine(doc)
        incomplete = example(True)
        incomplete["records"][0]["facts"].clear()
        with self.assertRaises(DataError):
            Engine(incomplete)
        original = sha256(encode(example(True))).hexdigest()
        for part in ("dataset", "schema", "rules"):
            doc = example(True)
            section = doc if part == "dataset" else doc[part]
            section["edition"] = "2.0.0"
            with self.subTest(part=part), self.assertRaises(DataError):
                Engine(doc, sha256=original)
