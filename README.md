# Capability Index

Capability Index is intended to define what a solution must be able to do in terms that demand and supply can share. It will make this knowledge independently usable by software researchers and practitioners, with the distinctions needed to interpret and compare it.

## Development status

This repository is in preparation for development. The descriptions and examples below describe intended scope; they do not assert that a dataset, implementation, research result, qualification process, or release exists.

## Purpose

Define what a solution must be able to do in terms that demand and supply can share. This domain merits independent stewardship because its identities, evidence, revisions, and maintenance cadence differ from those of its neighbors. A completed index should let a reader identify the relevant subject, distinguish its variants and conditions, trace its evidence, and understand where the answer is unknown. Software Commons can reuse that reference across domains; engineers can use it to make decisions without conflating different meanings or contexts.

## Information coverage

The intended inventory includes: Operations, accepted inputs and outputs, preconditions, postconditions, limits, failure semantics, equivalence, specialization and conformance questions. Records should preserve stable identities and aliases, applicable classifications and relationships, source editions, version or time boundaries, historical changes, and conditions that affect interpretation. Where quantities or results are relevant, record their units, method, context and uncertainty rather than treating a bare value as universal. Expected evidence includes standards, published interface contracts, documented alternative implementations and reviewed tests.

## Examples

These are illustrative modeling examples, not qualified research findings:

- Reading a record and writing one are distinct operations with different preconditions and effects.
- An import capability does not imply export; accepted input and produced output must be specified independently.

## Scope and ownership boundaries

No named product support or workflow necessity. Keep input and output roles abstract. Workflow binds business objects, Integration binds concrete endpoints. References to entities governed elsewhere should identify the owner and immutable release or revision; they do not transfer authority. Distinguish an external source citation from a cross-index data dependency.

## Dependencies

Required inputs apply to the named cross-index output at the proposed scope, not to all independent research. Conditional inputs become necessary for the specific assertion or question that activates them. An external source can be consulted without requiring a Commons release.

### Required upstream data

None.

### Conditional upstream data

- [computing-concept-index](https://github.com/software-commons/computing-concept-index) — technical semantics when material.
- [measurement-index](https://github.com/software-commons/measurement-index) — measurable acceptance conditions.

### Independent external evidence

Standards, published interface contracts, documented alternative implementations and reviewed tests.

### Direct downstream consumers

- [workflow-index](https://github.com/software-commons/workflow-index) — alternative capability requirements.
- [software-index](https://github.com/software-commons/software-index) — version-scoped capability declarations.
- [failure-index](https://github.com/software-commons/failure-index) — affected operations.
- [integration-index](https://github.com/software-commons/integration-index) — operations at each endpoint.
- [observation-index](https://github.com/software-commons/observation-index) — ability under test.
- [software-atlas](https://github.com/software-commons/software-atlas) — required and available abilities.

## Evidence and methodology

Future work should identify authoritative primary sources for each kind of claim, inspect exact editions and relevant passages, and record provenance, scope, conditions and reuse restrictions. Claims need stable identities and revisions, explicit evidence and independent verification; preserve conflicting evidence and distinguish unknown, untested and inapplicable from negative results. Explain discovery methods, coverage, exclusions and remaining gaps without implying completeness. Publish reproducible versioned outputs with immutable references and qualification evidence only when applicable gates have been satisfied.

The [index policy](https://github.com/software-commons/.github/blob/main/docs/INDEX_POLICY.md), [index repository standard](https://github.com/software-commons/.github/blob/main/docs/standards/INDEX_REPOSITORY_STANDARD.md), and [evidence standard](https://github.com/software-commons/.github/blob/main/docs/standards/EVIDENCE_STANDARD.md) govern future work. SCES adoption is required before substantive research. This charter does not claim those controls have already been implemented or passed.

## Relationship to Software Atlas

[Software Atlas](https://github.com/software-commons/software-atlas) is intended to use independently versioned knowledge to compare existing alternatives and evaluate opportunities for improvement. For example, reading a record and writing one are distinct operations with different preconditions and effects. Atlas would combine the applicable evidence with a user's requirements and scenario, retaining uncertainty rather than treating this example as a finding.

## Related repositories

- [computing-concept-index](https://github.com/software-commons/computing-concept-index) — Give recurring technical concepts precise, reusable meanings.
- [measurement-index](https://github.com/software-commons/measurement-index) — Make numerical and qualitative comparisons interpretable.
- [workflow-index](https://github.com/software-commons/workflow-index) — Represent how work gets done and which combinations of abilities can achieve it.
- [software-index](https://github.com/software-commons/software-index) — Identify available products and the capabilities actually offered in each configuration.
- [Software Commons governance](https://github.com/software-commons/.github) — shared mission, policies and standards.
