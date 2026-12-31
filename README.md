# Capability Index

Capability Index is intended to define what a solution must be able to do in terms that demand and supply can share. It will make this knowledge independently usable by software researchers and practitioners, with the distinctions needed to interpret and compare it.

## Development status

[Protected adoption](https://github.com/software-commons/capability-index/pull/2) established the [review process](ADOPTION.md) and three synthetic examples. No dataset has been selected or qualified.

[Run the offline example](research/README.md) to see how a request can fail even when one condition is unknown. Compare the missing evidence with the decision. Two cases involving a blocked rule and a missing record remain open.

## Compare offers with missing or disputed evidence

With Python 3.12 and the [pinned Engine 1.1.1 checkout](ADOPTION.md#records-and-replay)
on `PYTHONPATH`, run these commands from the repository root.

```sh
python -BS -m examples.offers
python -BS -m examples.offers --rule withdrawn
python -BS -m examples.offers --rule conflicting --full
```

The default request asks which offers meet the entire inclusive range and
guarantee a unique effect for a caller with write permission. To change it,
save this example as `request.json` and run `python -BS -m examples.offers request.json`.

```json
{
  "offers": ["premise", "conflict", "absent"],
  "minimum": 1,
  "maximum": 100,
  "requireUnique": true,
  "canWrite": true
}
```

| Scenario | `premise` | `conflict` | `absent` |
| --- | --- | --- | --- |
| Default | true | null, disputed maximum | no request |
| Change only `canWrite` to false | false | false, disputed maximum | no request |
| Change only `maximum` to 101 | false | null, disputed maximum | no request |
| Withdraw the rule | null, unresolved | null, unresolved | no request |
| Dispute the rule | null, conflicting | null, conflicting | no request |

The [example](examples/offers.py) checks exact IDs against the same pinned
document the reader uses. Check `present` and `ruleEvidence` separately.
A missing ID has no result, even with a blocked rule. The example skips that
call and leaves the [reader precedence question](research/README.md#two-open-counterexamples)
open. A present offer can have a withheld value (`null`). An empty `unknown`
list on a blocked rule tells you nothing about the fields. Read the status
and gaps even for a decisive failure. Both offers require write permission.

Supply exactly those five fields in UTF-8 JSON up to 64 KiB. Select 1–16
distinct IDs matching `[a-z][a-z0-9-]{0,63}`. Use integer bounds from
-9,007,199,254,740,991 through 9,007,199,254,740,991 in ascending or equal
order and JSON booleans for both flags. The default `--rule supported` uses
the [unchanged fixture](fixtures/satisfy-contract/knowledge.json). The two
other scenarios create separate pinned documents in memory with new rule
evidence. Use `--full` to replay each present offer from the included document
with its `id` and the shared `contract` arguments. All examples are synthetic.
They grant no permission, perform no write and assess no product.

## Purpose

Define what a solution must be able to do in terms that demand and supply can share. This domain merits independent stewardship because its identities, evidence, revisions, and maintenance cadence differ from those of its neighbors. A completed index should let a reader identify the relevant subject, distinguish its variants and conditions, trace its evidence, and understand where the answer is unknown.

## Information coverage

The intended inventory includes: Operations, accepted inputs and outputs, preconditions, postconditions, limits, failure semantics, equivalence, specialization and conformance questions. Records should preserve stable identities and aliases, applicable classifications and relationships, source editions, version or time boundaries, historical changes, and conditions that affect interpretation. Where quantities or results are relevant, record their units, method, context and uncertainty rather than treating a bare value as universal. Expected evidence includes standards, published interface contracts, documented alternative implementations and reviewed tests.

## Examples

These are illustrative modeling examples, not qualified research findings:

- Reading a record and writing one are distinct operations with different preconditions and effects.
- An import capability does not imply export; accepted input and produced output must be specified independently.

## Scope limits

Keep inputs and outputs abstract. Exclude named product support and workflow necessity.

[Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md)

## Evidence and methodology

Future work should identify authoritative primary sources for each kind of claim, inspect exact editions and relevant passages, and record provenance, scope, conditions and reuse restrictions. Claims need stable identities and revisions, explicit evidence and independent verification; preserve conflicting evidence and distinguish unknown, untested and inapplicable from negative results. Explain discovery methods, coverage, exclusions and remaining gaps without implying completeness. Publish reproducible versioned outputs with immutable references and qualification evidence only when applicable gates have been satisfied.

The [index policy](https://github.com/software-commons/.github/blob/main/docs/INDEX_POLICY.md), [index repository standard](https://github.com/software-commons/.github/blob/main/docs/standards/INDEX_REPOSITORY_STANDARD.md), and [evidence standard](https://github.com/software-commons/.github/blob/main/docs/standards/EVIDENCE_STANDARD.md) govern future work. Verify the protected checks against each candidate before relying on them.

## License and attribution

For authorized original contributions, [Apache-2.0](LICENSE) covers code and tests. [CC BY 4.0](LICENSE-DATA) covers data and documentation. Credit Software Commons Capability Index contributors and retain individual credits. See [NOTICE](NOTICE) for attribution, exclusions and upstream terms. Existing grants and specific notices remain in effect.
