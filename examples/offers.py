"""Compare exact offer IDs under one synthetic contract and one rule evidence state."""
import argparse
import json
from pathlib import Path
import re
import sys

from commons_engine import Engine, VERSION, digest, encode, parse, read_package


OPERATION = "satisfy-contract"
FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / OPERATION / "knowledge.json"
PINS = {
    "supported": "ca2af166ef307eb2e67ffdf2b6c8a1ebf76143a655810929e057f68b1b88c0c2",
    "conflicting": "180976e577ac0ce1bcad05ae6a147f8204e4aea6af36e519fce327738f4c6d85",
    "withdrawn": "c3ec047b0c8990560eae3bef7de14800b1e7ea0d2e81e19a675c4399cf167301",
}


def _document(state):
    """Create a separate, pinned scenario without changing record or field evidence."""
    if VERSION != "1.1.1":
        raise ValueError("Use Commons Engine 1.1.1")
    if type(state) is not str or state not in PINS:
        raise ValueError("Unknown rule scenario")
    doc = read_package(FIXTURE)
    if digest(encode(doc)) != PINS["supported"]:
        raise ValueError("Unexpected contract fixture digest")
    if state != "supported":
        key = "rule-" + state
        doc["dataset"] += "-" + key
        doc["rules"]["edition"] += "-" + key
        doc["evidence"][key] = dict(revision="1", locator="synthetic/satisfy-contract/" + key,
                                    status=state)
        operation = doc["rules"]["operations"][OPERATION]
        operation["evidence"] = [key]
        # ADOPTION.md hashes the compact pair without a final line break.
        pair = json.dumps([doc["records"], operation], sort_keys=True, separators=(",", ":"))
        doc["source"] = digest(pair.encode())
    return doc


def _validate(request):
    # Even a request with no matching IDs must satisfy the whole input contract.
    if type(request) is not dict or request.keys() != {
        "offers", "minimum", "maximum", "requireUnique", "canWrite"
    }:
        raise ValueError("Supply exactly the five fields in the example")
    ids = request["offers"]
    if type(ids) is not list or not 1 <= len(ids) <= 16:
        raise ValueError("Select between 1 and 16 offers")
    if any(type(i) is not str or not re.fullmatch("[a-z][a-z0-9-]{0,63}", i) for i in ids):
        raise ValueError("Expected short lower-case offer IDs")
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate offer ID")
    for field in ("minimum", "maximum"):
        if type(request[field]) is not int or abs(request[field]) >= 2**53:
            raise ValueError("Use portable integer bounds")
    if request["minimum"] > request["maximum"]:
        raise ValueError("Empty range")
    if any(type(request[k]) is not bool for k in ("requireUnique", "canWrite")):
        raise ValueError("Use boolean flags")


def compare(request, *, rule="supported", full=False):
    """Check membership independently and evaluate only exact matches."""
    _validate(request)
    doc = _document(rule)
    reader = Engine(doc, sha256=PINS[rule])
    operation = doc["rules"]["operations"][OPERATION]
    available = sorted(record["id"] for record in doc["records"])
    contract = {k: v for k, v in request.items() if k != "offers"}
    offers = []
    for key in request["offers"]:
        if key not in available:
            offers.append({"id": key, "present": False})
            continue
        result = reader.run(OPERATION, id=key, **contract)
        if not full:
            result = {k: result[k] for k in ("value", "status", "unknown")}
        offers.append({"id": key, "present": True, "result": result})

    report = {
        "synthetic": True, "published": False, "operation": OPERATION, "contract": contract,
        "fixture_sha256": PINS["supported"], "identity": reader.identity, "available": available,
        "ruleEvidence": {k: doc["evidence"][k] for k in operation["evidence"]}, "offers": offers,
    }
    if full:
        report["document"] = doc
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("request", nargs="?", type=Path, help="UTF-8 JSON request")
    parser.add_argument("--rule", choices=PINS, default="supported")
    parser.add_argument("--full", action="store_true", help="Include the document and full results")
    args = parser.parse_args()
    request = dict(offers=["premise", "conflict", "absent"], minimum=1, maximum=100,
                   requireUnique=True, canWrite=True)
    try:
        if args.request:
            if not args.request.is_file():
                raise ValueError("Expected a regular request file")
            with args.request.open("rb") as stream:
                raw = stream.read(65537)
            if len(raw) > 65536:
                raise ValueError("Request exceeds 64 KiB")
            request = parse(raw)
        report = compare(request, rule=args.rule, full=args.full)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.full:
        sys.stdout.buffer.write(encode(report))
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
