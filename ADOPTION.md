# Capability Index review proposal

The [charter](README.md) defines the scope. This first adoption has no predecessor selection.
See [NOTICE](NOTICE) for authorized original material and exclusions.
This proposal establishes no external facts or product qualification.

## Protection and review

The [main ruleset](https://github.com/software-commons/capability-index/rules/30917108) requires pull requests, resolved review threads
and an up-to-date branch. Both `Evidence / SCES validation` and `Domain fixtures`
must come from GitHub Actions (app 15368). The ruleset blocks force pushes and
branch deletion and lists no bypass actors.

The ruleset requires zero approvals and no code owner review. A matching check
name alone cannot authenticate the workflow. Before merging this adoption or
changes to the workflows, pins, manifest, source filters, selection or publication
paths, record an authorized review of the exact commit in an authenticated GitHub
context with limited permissions.

Verify both jobs on the pull request, on any merge queue entry and on the resulting
push to `main`. Defer substantive research until protected adoption is verified.
Withhold canonical publication while any mandatory control is unavailable.

## Scientific review

Normative operation definitions, implementation-independent interface contracts and conformance suites are the starting points. Check exact editions and corrections.
Scope predicates to the dimensions in [the manifest](sces/adoption.json).
Documented claims require official documentation. Limit normative claims to governing
text and reported claims to the original study. Derive results from exact qualified
premises. Retain failed and disputed cases and seek independent counterevidence.

Reverse import and export. Challenge a read-only caller, a rejected record type and a weaker guarantee that permits duplicate writes.

## Proposed operations

- [accept-request](fixtures/accept-request/knowledge.json) — Match the requested operation, input, output and authorization precondition before checking the inclusive batch limit. The conflict case disputes `maxBatch`.
- [satisfy-contract](fixtures/satisfy-contract/knowledge.json) — An offer may accept a wider input range and supply stronger effects. It may not require a permission the caller lacks. The conflict case disputes `maximum`.
- [identify-contract](fixtures/identify-contract/knowledge.json) — An operation can enter conformance review when a versioned contract defines its input, effect and acceptance test. A marketing label alone leaves conformance open. The conflict case disputes `revision`.

The supported state models a premise inside a synthetic fixture only.
Source is SHA-256 of the compact, sorted JSON array containing the records array
and the sole operation definition, without a trailing newline. Recheck each premise
on correction, new edition, dispute, expiry or withdrawal.

## External scope

The [dependency register](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/docs/DEPENDENCY_ARCHITECTURE.md#register)
names the combined output `operation definition`. C inputs are required when the listed condition applies.

- Computing Concept (C) for technical semantics when material.
- Measurement (C) for measurable acceptance conditions.

Check the owner, edition, record revision, digest, rights, evidence and applicability
before using a peer. Missing or withdrawn premises withhold the dependent conclusion.

## Records and replay

Allocate opaque lowercase UUIDs without hyphens once. Use registry/entities/SHARD/ID.json
with the first two characters as SHARD. Retain prior IDs and directed changes.
Record leads in registry/candidates/, cutoffs and dispositions in registry/coverage/current.json
and immutable snapshots in registry/coverage/snapshots/. Store domain schemas in schemas/domain/,
plans in research/, SCES revisions in sces/records/ and permitted bytes in sces/artifacts/.

Use SCES at the [protected baseline](https://github.com/software-commons/.github/tree/ab26f278422772f2d9e5d4dd016407d14372a710)
and the [SCIRS standard](https://github.com/software-commons/.github/tree/6f4a00c43d0fa31469294469ce9df0bf785f534f).
Use a clean Python 3.12 virtual environment with the packages pinned in
`$POLICY/tools/sces/requirements.txt`. Set `POLICY` and `STANDARD` to the absolute
paths of the respective clean checkouts above. Set `READER` to the absolute path
of a clean [Commons Engine 1.1.1 checkout](https://github.com/software-commons/commons-engine/tree/a86b40ced8a6c064b47033a14bcfcbd16f16a35f)
and `BASE_SHA` to the full trusted base commit of this index. From this index's
root, run these commands in a POSIX shell.

```sh
set -eu
test "$(git -C "$POLICY" rev-parse HEAD)" = "ab26f278422772f2d9e5d4dd016407d14372a710"
test "$(git -C "$STANDARD" rev-parse HEAD)" = "6f4a00c43d0fa31469294469ce9df0bf785f534f"
test "$(git -C "$READER" rev-parse HEAD)" = "a86b40ced8a6c064b47033a14bcfcbd16f16a35f"
export PYTHONPATH="$READER"
python -I -B "$POLICY/tools/sces/validate.py" --repo . --base "$BASE_SHA" --repository software-commons/capability-index
python -B -m unittest discover -s tests -v
for p in fixtures/*/; do
  python -B "$STANDARD/tools/qualification/knowledge.py" "$p" "${p}cases.json" --fixture
done
```

For a real selection freeze the source in an earlier commit, bind the exact report to
the protected knowledge workflow and replace the bootstrap restriction with active
selection verification. Require separate research, independent review and release
authority. Keep prior reports and reader pins available for historical replay.
