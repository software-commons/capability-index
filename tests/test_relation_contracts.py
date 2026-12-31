"""Local regression checks. A reader-specific counterexample must stay visible."""

from itertools import permutations
import unittest

from commons_engine import VERSION
from research import relation_contracts as study


class RelationContracts(unittest.TestCase):
    def test_reachability_and_order_are_different_demands(self):
        self.assertIn(VERSION, ("1.1.1", "1.2.1"))
        expected = list("azbd" if VERSION == "1.1.1" else "zbad")
        for case in ("shared", "disjoint", "reversed", "branch", "leaf"):
            with self.subTest(case=case):
                direct, order = (study.observe(kind, case) for kind in study.KINDS)
                targets = sorted(v["link"]["id"] for v in direct["value"])
                self.assertEqual(targets, {"branch": ["z"], "leaf": []}.get(case, ["b", "d"]))
                self.assertTrue(all(v["resolved"] for v in direct["value"]))
                self.assertEqual(order["value"], {"branch": ["z"], "leaf": []}.get(case, expected))
                for row in (direct, order):
                    self.assertNotIn("other", row["evidence"])
                    self.assertNotIn("node-x", row["evidence"])
                    self.assertEqual(row["status"], "unqualified")

    def test_cycle_and_missing_external_peer(self):
        direct = study.observe("traverse", "cycle")
        self.assertCountEqual([v["link"]["id"] for v in direct["value"]], ["d", "b"])
        self.assertEqual(direct["status"], "unqualified")
        external = study.observe("traverse", "external")
        self.assertEqual(external["status"], "unresolved")
        self.assertEqual(external["unknown"], [{"id": "r", "field": "needs"}])
        self.assertEqual({v["link"]["id"]: v["resolved"] for v in external["value"]},
                         {"d": True, "b": True, "a": False})
        self.assertIn("outside", external["evidence"])
        self.assertNotIn("node-a", external["evidence"])
        for case, reason in (("cycle", "cyclic"), ("external", "local targets")):
            result = study.observe("dependencies", case)
            self.assertEqual(result["rejected"], "open")
            self.assertIn(reason, result["reason"])

    def test_rejection_is_not_an_empty_list(self):
        for kind in study.KINDS:
            for case in ("absent", "omitted", "extra", "unsupported"):
                with self.subTest(kind=kind, case=case):
                    result = study.observe(kind, case)
                    self.assertEqual(result["rejected"], "open" if case == "unsupported" else "run")
                    self.assertNotIn("value", result)
                    self.assertEqual(result["error"],
                                     "UnsupportedOperation" if case == "unsupported" else "DataError")

    def test_evidence_is_separate_from_value_and_resolution(self):
        for kind in study.KINDS:
            disputed = study.observe(kind, "conflict")
            self.assertEqual(disputed["status"], "conflicting")
            self.assertEqual(disputed["evidence"]["link-rd"], "conflicting")
            self.assertTrue(disputed["value"])
            self.assertEqual(disputed["unknown"], [])
            blocked = study.observe(kind, "blocked")
            self.assertIsNone(blocked["value"])
            self.assertEqual(blocked["status"], "unresolved")
            self.assertEqual(blocked["evidence"], {"rule": "withdrawn"})
        direct, order = (study.observe(k, "withdrawal") for k in study.KINDS)
        self.assertNotIn("link-da", direct["evidence"])
        self.assertEqual(direct["status"], "unqualified")
        self.assertEqual(order["evidence"]["link-da"], "withdrawn")
        self.assertEqual(order["status"], "unresolved")
        self.assertIn("a", order["value"])

    def test_replay_identity_and_explanations(self):
        for case in study.CASES:
            for kind in study.KINDS:
                row = study.observe(kind, case, full=True)
                doc = row["document"]
                self.assertEqual(study.digest(doc), row["document_sha256"])
                if "answer" not in row:
                    continue
                answer = row["answer"]
                op = doc["rules"]["operations"]["inspect"]
                self.assertEqual(answer["operation_sha256"], study.digest(op))
                self.assertEqual(answer["input_sha256"], study.digest(row["inputs"]))
                self.assertEqual(answer["explanation"], op["explanation"])
                self.assertEqual(answer["identity"]["sha256"], row["document_sha256"])
                self.assertEqual(answer["identity"]["engine"], VERSION)
                self.assertIsNone(answer["identity"]["approval"])
                self.assertEqual(len(answer["trace"]), 1)
                trace, = answer["trace"]
                self.assertEqual(trace["identity"], answer["identity"])
                self.assertEqual(trace["evidence"], {k: doc["evidence"][k] for k in row["evidence"]})

    def test_population_by_cycle_elimination_and_oracle_by_recursive_walk(self):
        labels = "abcd"
        pairs = ["".join(pair) for pair in permutations(labels, 2)]
        retained = set()
        for mask in range(1 << len(pairs)):
            edges = tuple(e for i, e in enumerate(pairs) if mask & (1 << i))
            remaining = set(labels)
            while remaining:
                leaves = remaining - {u for u, v in edges if v in remaining}
                if not leaves:
                    break
                remaining -= leaves
            if remaining:
                continue
            retained.add(edges)
            for root in labels:
                visited = []

                def walk(node):
                    for target in labels:
                        if node + target in edges and target not in visited:
                            walk(target)
                    visited.append(node)

                walk(root)
                self.assertEqual(study.expected_order(edges, root), visited[:-1])
        self.assertEqual(len(retained), 543)
        self.assertCountEqual(study.graphs(), retained)

    def test_all_disagreements_with_the_prespecified_order(self):
        result = study.census()
        self.assertEqual((result["graphs"], result["roots"]), (543, 2172))
        for field in ("direct_mismatches", "metadata_mismatches", "precedence_mismatches"):
            self.assertEqual(result[field], [])
        # Keep the six known disagreements separate from the requirement.
        old = [
            ("b", "bc bd da", "cad", "acd"), ("b", "bc bd da dc", "cad", "acd"),
            ("c", "cb cd da", "bad", "abd"), ("c", "cb cd da db", "bad", "abd"),
            ("d", "ca db dc", "bac", "abc"), ("d", "ca cb db dc", "bac", "abc"),
        ]
        actual = [(m["root"], " ".join(m["edges"]), "".join(m["expected"]), "".join(m["observed"]))
                  for m in result["order_mismatches"]]
        self.assertCountEqual(actual, old if VERSION == "1.1.1" else [])
