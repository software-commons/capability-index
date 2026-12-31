# One hop or every prerequisite?

**Provisional study CAP-RELATIONS-01, revision 1.** A caller asking for the
immediate links of **b** and one asking for the work needed before **b** can
receive different valid answers. Consider three edges. **b** needs **c** and
**d**, and **d** needs **a**.

| Request at b | Acceptance condition | Example answer |
| --- | --- | --- |
| Show direct links | Both linked targets, resolution and evidence | c, d with their link details |
| List prerequisites in any valid order | Each prerequisite precedes its user | a, c, d or c, a, d |
| Walk from b in sorted depth-first order | Finish the c branch before starting d | c, a, d |

The middle row is a deliberately weaker demand. It exposes a difference
between the two exact readers in this study. On this input, **1.1.1 returned
a, c, d** and **1.2.1 returned c, a, d**. A test that checks only precedence
would accept both. The last row is our reading of the pinned profile.

## What defines the two operations?

The [operation profiles](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/docs/standards/INTERPRETATION_1.md#L13-L23)
and [schema](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/knowledge/v1/schema.json#L647-L710)
govern the two candidate definitions below. Both concern profile
`software-commons/1.0` at that exact revision, a declared relation and a
single input `id` of type string. The [brief](BRIEF.md) and [plan](PLAN.md)
specify the variants, effects, limits and acceptance tests. They are questions
for [contract identification](../../ADOPTION.md#proposed-operations).

- **traverse, direct variant.** Inspect links of the chosen relation from
  the given record. Return each immediate target with resolution and evidence.
  No target order is required here. A pinned but unavailable external target
  remains unresolved even if the same id exists locally.
- **dependencies, closure variant.** Use a local relation. Visit prerequisites
  in sorted depth-first order with prerequisites before users. Omit the root
  and reject cycles. We interpret the input as the start of the walk and count
  a shared prerequisite once. The profile leaves the precise handling of
  repeated visits implicit. We also test disjoint branches.

The alternative reading first gathers reachable records and then starts a
sorted walk at the least identifier in that subset. It can preserve every
precedence constraint. Starting at the requested record explains why a
separate branch with an alphabetically earlier leaf can finish later. The
[1.2.1 note](https://github.com/software-commons/commons-engine/blob/470fb88751e9dc857f0b447f59bbc6a450b6377a/releases/1.2.1/README.md#L5-L13)
documents this interpretation for that reader. It does not amend the profile.
The two methods appear in the
[1.1.1 dispatch](https://github.com/software-commons/commons-engine/blob/a86b40ced8a6c064b47033a14bcfcbd16f16a35f/commons_engine/runtime.py#L186-L216)
and [1.2.1 dispatch](https://github.com/software-commons/commons-engine/blob/470fb88751e9dc857f0b447f59bbc6a450b6377a/commons_engine/runtime.py#L188-L212).

## Observations on generated inputs

The [probe](../relation_contracts.py) tested all 543 acyclic directed graphs
on four fixed labels at all four roots. Each reader received 2,172 requests
per operation. The [tests](../../tests/test_relation_contracts.py) also
enumerate all 4,096 loop-free directed graphs, eliminate cycles and compare
the expected orders with a separate recursive walk.

| Disagreements per 2,172 requests | 1.1.1 | 1.2.1 |
| --- | ---: | ---: |
| Direct targets, resolutions and link details | 0 | 0 |
| Reachable nodes and prerequisite precedence | 0 | 0 |
| Exact rooted order | 6 | 0 |

All six sequences are preserved below. Each row covers two graphs, with and
without the optional edge. An edge `bc` means b needs c. Each disagreement
appears even without a shared prerequisite.

| Root | Required edges | Optional | Rooted expectation and 1.2.1 | 1.1.1 |
| --- | --- | --- | --- | --- |
| b | bc bd da | dc | c a d | a c d |
| c | cb cd da | db | b a d | a b d |
| d | ca db dc | cb | b a c | a b c |

There were no discrepancies in status, approval absence, field gaps or the
set of evidence keys checked across 4,344 census calls per reader. These
are finite observations on synthetic data. They cannot estimate real demand
or establish general conformance.

### Adverse controls

Each reader also faced 14 named inputs per operation. Of the 28 calls, two
absent-root probes and the external dependency probe were exploratory.
Both readers rejected the absent root at invocation and the nonlocal
dependency at document validation. Of the other 25 checks per reader,
1.1.1 differed on the three exact dependency orders for shared, reversed
and disjoint branches. All 25 matched the plan on 1.2.1. A passing regression
suite preserves this disagreement.

- Both returned a known empty list for the leaf. Omitted or extra arguments
  failed at invocation. The unsupported contract failed at document validation.
  A cycle still allowed one-hop inspection in a separate traversal document.
  The dependency document failed before the call.
- The absent external peer left a linked target with `resolved: false`
  and an unknown relation. A disputed direct edge instead left both lists
  populated, status `conflicting`, and no field gap. A withdrawn indirect
  edge left the direct query unaffected and the dependency list populated
  with status `unresolved`. We did not grade the residual order for these
  blocked edges. Withdrawing the operation itself yielded a null value.
- Treat resolution as an identity lookup. Check status and traced evidence
  before using any edge. A populated list can still depend on a withdrawn
  premise. All results here lack approval.

## Replay offline

Use Python 3.12 from the index root. Set `READER` and `PROBE_READER` to
absolute paths of clean local checkouts of these public commits. No network
or site packages are needed for the probe or tests.

```sh
set -eu
test "$(git -C "$READER" rev-parse HEAD)" = a86b40ced8a6c064b47033a14bcfcbd16f16a35f
test "$(git -C "$PROBE_READER" rev-parse HEAD)" = 470fb88751e9dc857f0b447f59bbc6a450b6377a
for source in "$READER" "$PROBE_READER"; do
  test -z "$(git -C "$source" status --porcelain)"
  PYTHONPATH="$source" python -BS -m unittest discover -s tests -p test_relation_contracts.py -v
done
PYTHONPATH="$READER" python -BS -m research.relation_contracts --full --census
PYTHONPATH="$PROBE_READER" python -BS -m research.relation_contracts --reader 1.2.1 --full --census
```

Omit `--full` for shorter controls. Omit `--census` for named cases only.
The version check guards against an accidental switch. Verify the Git pin
separately. Preserve earlier approval and interpreter pins for replay.

The recorded comparison used CPython 3.12.16 on Windows and the exact source
files in the two Git trees. Its observation window was 2026-12-31 07:39:12
through 07:39:17 UTC. SHA-256 over UTF-8 stdout with LF line endings for the
two full commands was as follows.

| Reader | Bytes | SHA-256 |
| --- | ---: | --- |
| 1.1.1 | 258544 | `80d271cc516264660c5ba801c468fb7c68451cb207bad71fdc46fa841e72d52f` |
| 1.2.1 | 256884 | `14166e753f973dae0732c001332b191dce55cf59991194663df219654cec0ca8` |

The census input digest was
`39eeb5dfdb12ca642ce28e666f0e9bb030aeb3a39a507d8be2f8c60bf1b730ef`
for both. It covers each pair of documents in operation order and then the
four shared root inputs per graph. The output digest covers each ordered pair
of raw answers. Both streams use compact sorted JSON with a final LF per item.
The document's own source field follows [the local convention](../../ADOPTION.md#proposed-operations).
The complete document digest additionally binds evidence status.

## Scope and provenance

The [source map](sources.tsv) records direct local Git blob reads, with
inclusive one-based line ranges and zero-based half-open byte ranges. Reopen
each exact object with `git cat-file blob REVISION:PATH` in the named source
repository and compare the file and span hashes before interpreting it.
Timestamps describe local rereads. Original acquisition, remote authenticity
and correction history beyond these pins remain unverified. A digest
identifies bytes. No trusted receipt or independent decision is asserted.

| Source keys | Use and limitation |
| --- | --- |
| scope, arguments, direct, order, links, schema, states, status, error | The adopted contract, exact argument policy, operation declarations, external references and evidence limits. |
| old-* and new-* | The two implementations, including validation, resolution, sort, dispatch, trace and terms. These share lineage. |
| release, regression | The later publisher's description and test of rooted ordering. Neither is independent corroboration. |
| charter, adoption, predicate | Index boundaries and required research dimensions. |
| reliance, upstream, workflow, offer | Proposed [dependency register](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/docs/DEPENDENCY_ARCHITECTURE.md#register). No peer release is consumed. |

Task describes steps and outcomes. Workflow would establish which capability
alternatives a step needs. Capability describes how to distinguish those
operations. Software would need separate evidence for each versioned offer.
An observed reader result supplies no workflow requirement or product support
declaration. Technical semantics and measurable acceptance conditions would
need the applicable Computing Concept and Measurement bindings before reuse.

Credit Software Commons and Commons Engine contributors. The organization
documents identify [Apache-2.0 terms](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/README.md#license).
Retain the reader licenses and notices with their sources. See the
[1.2.1 attribution](https://github.com/software-commons/commons-engine/blob/470fb88751e9dc857f0b447f59bbc6a450b6377a/ATTRIBUTION.md)
for its distinct code and documentation terms. The study redistributes no
upstream source files. The [index notice](../../NOTICE) covers authorized
original contributions. All findings remain provisional pending the separate
source, interpretation, rights and protected review described in the brief.
