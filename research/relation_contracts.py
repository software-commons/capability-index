"""Offline, unqualified comparison of two relation queries on synthetic graphs."""

import argparse
from hashlib import sha256
from itertools import combinations, permutations
import json

from commons_engine import DataError, Engine, VERSION


KINDS = ("traverse", "dependencies")
CASES = ("shared", "reversed", "disjoint", "leaf", "branch", "cycle", "external",
         "absent", "omitted", "extra", "unsupported", "conflict", "withdrawal", "blocked")


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()


def digest(value):
    return sha256(compact(value) + b"\n").hexdigest()


def document(kind, vertices, edges, case):
    """Declare one operation per document to isolate validation failures."""
    ledger = {}

    def basis(key, state="supported"):
        ledger[key] = {"revision": "1", "locator": f"synthetic/{case}/{key}", "status": state}
        return [key]

    operation = {
        "kind": kind, "relation": "needs",
        "explanation": ("Show immediate links." if kind == "traverse"
                        else "List local prerequisites before their users."),
        "evidence": basis("rule", "withdrawn" if case == "blocked" else "supported"),
    }
    rows = {}
    for key in vertices:
        evidence = basis("node-" + key)
        rows[key] = {"id": key, "label": key, "aliases": [], "evidence": evidence,
                     "facts": {"name": {"value": key, "evidence": evidence}}, "links": []}
    changes = {"conflict": {"rd": "conflicting"}, "withdrawal": {"da": "withdrawn"}}
    for edge in edges:
        source, target = edge
        state = changes.get(case, {}).get(edge, "supported")
        rows[source]["links"].append({"relation": "needs", "id": target,
                                      "evidence": basis("link-" + edge, state)})
    if "x" in rows:
        rows["r"]["links"].append({"relation": "other", "id": "x", "evidence": basis("other")})
    if case == "external":
        # An exact pin to a different synthetic document. Never supply that peer.
        peer = document("traverse", "a", (), "peer")
        rows["r"]["links"].append({
            "relation": "needs", "id": "a", "evidence": basis("outside"),
            "external": {"dataset": peer["dataset"], "edition": peer["edition"],
                         "digest": digest(peer)},
        })
    records = list(rows.values())
    content = sha256(compact([records, operation])).hexdigest()
    return {
        "contract": "software-commons/2.0" if case == "unsupported" else "software-commons/1.0",
        "dataset": f"synthetic-{kind}-{case}-{content}", "edition": "0.1.0",
        "source": content, "requires": [kind],
        "coverage": {"scope": "Synthetic relation controls", "limitations": ["No approval"],
                     "exclusions": {"write": "Read-only study"}},
        "schema": {"id": "node", "edition": "0.1.0", "fields": {"name": "string"}},
        "rules": {"edition": "0.1.0", "operations": {"inspect": operation}},
        "records": records, "evidence": ledger,
    }


def control(kind, case):
    vertices = "rbdzax"
    edges = ["rd", "rb", "bz", "dz", "da"]
    if case == "disjoint":
        edges.remove("dz")
    if case == "cycle":
        edges.append("zr")
    if case == "reversed":
        vertices = vertices[::-1]
        edges.reverse()
    args = {"leaf": {"id": "z"}, "branch": {"id": "b"}, "absent": {"id": "missing"},
            "omitted": {}, "extra": {"id": "r", "extra": True}}.get(case, {"id": "r"})
    return document(kind, vertices, edges, case), args


def observe(kind, case, full=False):
    doc, args = control(kind, case)
    result = {"case": case, "kind": kind, "document_sha256": digest(doc), "inputs": args}
    if full:
        result["document"] = doc
    phase = "open"
    try:
        reader = Engine(doc, sha256=digest(doc))
        phase = "run"
        answer = reader.run("inspect", **args)
    except DataError as error:
        result.update(rejected=phase, error=type(error).__name__, reason=str(error))
    else:
        if full:
            result["answer"] = answer
        result.update(value=answer["value"], status=answer["status"], unknown=answer["unknown"],
                      evidence={k: v["status"] for k, v in answer["trace"][0]["evidence"].items()})
    return result


def graphs():
    seen = set()
    for order in permutations("abcd"):
        candidates = ["".join(edge) for edge in combinations(order, 2)]
        for size in range(7):
            for subset in combinations(candidates, size):
                edges = tuple(sorted(subset))
                if edges not in seen:
                    seen.add(edges)
                    yield edges


def expected_order(edges, root):
    """Independent path enumeration on four labels, as specified in PLAN.md."""
    first = {}
    for length in range(1, 4):
        for tail in permutations("abcd".replace(root, ""), length):
            path = root + "".join(tail)
            if all(path[i:i + 2] in edges for i in range(length)):
                end = path[-1]
                first[end] = min(path, first.get(end, path))
    return sorted(first, key=lambda key: first[key] + "~")


def before_users(edges, expected, actual):
    if sorted(expected) != sorted(actual):
        return False
    return all(actual.index(v) < actual.index(u) for u, v in edges if u in actual)


def census():
    result = {"graphs": 0, "roots": 0, "direct_mismatches": [], "order_mismatches": [],
              "precedence_mismatches": [], "metadata_mismatches": []}
    inputs, outputs = sha256(), sha256()
    for edges in graphs():
        result["graphs"] += 1
        readers = {}
        for kind in KINDS:
            doc = document(kind, "abcd", edges, "census")
            readers[kind] = Engine(doc, sha256=digest(doc))
            inputs.update(compact(doc) + b"\n")
        for root in "abcd":
            result["roots"] += 1
            key = {"edges": edges, "root": root}
            inputs.update(compact({"id": root}) + b"\n")
            direct, ordered = (readers[k].run("inspect", id=root) for k in KINDS)
            outputs.update(compact([direct, ordered]) + b"\n")
            expected = expected_order(edges, root)
            targets = [v for u, v in edges if u == root]
            wanted = [{"link": {"id": v, "relation": "needs", "evidence": ["link-" + root + v]},
                       "resolved": True, "label": v} for v in targets]
            if sorted(direct["value"], key=lambda item: item["link"]["id"]) != wanted:
                result["direct_mismatches"].append(key)
            actual = ordered["value"]
            if expected != actual:
                result["order_mismatches"].append(dict(key, expected=expected, observed=actual))
            if not before_users(edges, expected, actual):
                result["precedence_mismatches"].append(key)
            for kind, answer, visited in zip(KINDS, (direct, ordered), (targets, expected)):
                used = [root] if kind == "traverse" else [root, *visited]
                evidence = {"rule", "node-" + root, *("node-" + v for v in visited),
                            *("link-" + edge for edge in edges if edge[0] in used)}
                if (answer["status"] != "unqualified" or answer["unknown"]
                        or answer["identity"]["approval"] is not None
                        or set(answer["trace"][0]["evidence"]) != evidence):
                    result["metadata_mismatches"].append(dict(key, kind=kind))
    return dict(result, inputs_sha256=inputs.hexdigest(), outputs_sha256=outputs.hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reader", choices=("1.1.1", "1.2.1"), default="1.1.1")
    parser.add_argument("--full", action="store_true", help="Include named documents and raw answers")
    parser.add_argument("--census", action="store_true", help="Check all four-label DAGs")
    args = parser.parse_args()
    if VERSION != args.reader:
        parser.error("Unexpected reader version. Check the source pin before replay.")
    report = {"reader": VERSION, "synthetic_inputs": True, "qualified": False,
              "controls": [observe(kind, case, args.full) for case in CASES for kind in KINDS]}
    if args.census:
        report["census"] = census()
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
