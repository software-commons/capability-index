# Capability Index

Capability Index is intended to define what a solution must be able to do in terms that demand and supply can share. It will make this knowledge independently usable by software researchers and practitioners, with the distinctions needed to interpret and compare it.

## Development status

[Protected adoption](https://github.com/software-commons/capability-index/pull/2) established the [review process](ADOPTION.md) and three synthetic examples. No dataset has been selected or qualified.

[Run the offline example](research/README.md) to see how a request can fail even when one condition is unknown. Compare the missing evidence with the decision. Two cases involving a blocked rule and a missing record remain open.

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
