"""Synthetic offline example. Run python -BS -m research.conjunction from the index root."""
import argparse
import hashlib
import json

from commons_engine import DataError, Engine, VERSION


def example(accepts_kind, *, record="supported", field="supported", rule="supported",
            reverse=False):
    """Make a fresh one-record document for each experiment."""
    operands = [{"field": "acceptsKind"}, {"input": "withinLimit"}]
    operation = {
        "kind": "rule", "inputs": {"withinLimit": "boolean"}, "output": "boolean",
        "expression": {"all": operands[::-1] if reverse else operands},
        "explanation": "The record kind must be accepted and the request within the limit.",
        "evidence": ["rule"],
    }
    records = [{
        "id": "sample", "label": "Synthetic request", "aliases": [], "links": [],
        "facts": {"acceptsKind": {"value": accepts_kind, "evidence": ["field"]}},
        "evidence": ["record"],
    }]
    # ADOPTION.md defines this digest over records and operation, without final LF.
    source = json.dumps([records, operation], sort_keys=True, separators=(",", ":")).encode()
    return {
        "contract": "software-commons/1.0", "requires": ["rule"],
        "dataset": "synthetic-conjunction", "edition": "0.1.0",
        "source": hashlib.sha256(source).hexdigest(),
        "coverage": {
            "scope": "One synthetic request with two boolean conditions",
            "limitations": ["No qualification. The caller supplies the limit check."],
            "exclusions": {"write": "Read-only example"},
        },
        "schema": {"id": "sample", "edition": "0.1.0", "fields": {"acceptsKind": "boolean"}},
        "rules": {"edition": "0.1.1" if reverse else "0.1.0", "operations": {"check": operation}},
        "records": records,
        "evidence": {
            key: {"revision": "1", "locator": "synthetic/" + key, "status": state}
            for key, state in (("record", record), ("field", field), ("rule", rule))
        },
    }


def demonstrate():
    print("Synthetic requests only. No approval or action.")
    print("Accepts kind   Within limit   Decision   Status        Missing field")
    for value, state in [(True, "supported"), (False, "supported"), (None, "supported"),
                         (True, "withdrawn"), (True, "conflicting")]:
        label = json.dumps(value) if state == "supported" else state
        reader = Engine(example(value, field=state))
        for within in (True, False):
            answer = reader.run("check", id="sample", withinLimit=within)
            gaps = ", ".join(item["field"] for item in answer["unknown"])
            print(f"{label:14} {json.dumps(within):14} {json.dumps(answer['value']):10} "
                  f"{answer['status']:13} {gaps or '-'}")

    print("\nMissing record with a valid argument. Original prediction for all three was rejection.")
    print("Rule evidence  Observed response                Evidence consulted")
    for state in ("supported", "withdrawn", "conflicting"):
        reader = Engine(example(True, rule=state))
        try:
            answer = reader.run("check", id="absent", withinLimit=True)
        except DataError as error:
            print(f"{state:14} rejected ({error})")
        else:
            result = f"{json.dumps(answer['value'])} ({answer['status']})"
            consulted = ", ".join(sorted(answer["trace"][0]["evidence"]))
            print(f"{state:14} {result:32} {consulted}")
    print("The two blocked-rule cases remain open. No precedence policy is assumed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe-1-2-0", action="store_true",
                        help="Use the optional research reader instead of the governed baseline.")
    optional = parser.parse_args().probe_1_2_0
    expected = "1.2.0" if optional else "1.1.1"
    if VERSION != expected:
        parser.error(f"Expected reader {expected}, found {VERSION}. See research/README.md.")
    mode = "Optional research probe" if optional else "Baseline reader"
    print(f"{mode} {VERSION}")
    demonstrate()


if __name__ == "__main__":
    main()
