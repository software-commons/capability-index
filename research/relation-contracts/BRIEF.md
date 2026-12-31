# Which links does a caller need?

Research brief CAP-RELATIONS-01, revision 1. The discovery cutoff is
2026-12-31T07:35:30Z. This is a provisional methods study in
software-commons/capability-index at bab9b35589e120977ef2d9234a73587fdb86355d.
It proposes no selection, publication, product support or workflow requirement.

## Decision and pins

When can a caller asking for one hop distinguish that from a caller asking for
all local prerequisites in order? Investigate two possible definitions under
the adopted identify-contract predicate, scoped by operation, variant, profile,
revision, inputs and effect. Use the pinned interpretation profile and schema
as the only governing authorities. Their preflight reading informed this design.
Reopen the exact passages for extraction after freezing this brief. Keep runnable
controls, observations and authority for requirements separate.

- SCES-1.0 at ab26f278422772f2d9e5d4dd016407d14372a710, bundle SHA-256
  14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce.
- SCIRS-2.0, action review, evidence supplement and software-commons/1.0 at
  software-commons/.github 6f4a00c43d0fa31469294469ce9df0bf785f534f.
- Compare the adopted Commons Engine 1.1.1 at
  a86b40ced8a6c064b47033a14bcfcbd16f16a35f and separate 1.2.1 probe at
  470fb88751e9dc857f0b447f59bbc6a450b6377a. Use CPython 3.12 offline. They
  share lineage. Neither implementation establishes its own requirements.

## Paired operation plan

Use only a string id and a declared relation in a small generated document.
Keep dataset, schema and rules at 0.1.0 throughout the study. Test both
operations on the same graphs. Positive predictions come from the profile.

| Kind | Variant | Input | Predicted effect |
| --- | --- | --- | --- |
| traverse | direct | local root id | Immediate targets of the chosen relation with resolution and evidence. Do not require sorted order. |
| dependencies | closure | local root id | Local prerequisites, sorted depth-first, prerequisites first, root omitted. Reject reachable cycles. |

Design a shared descendant so an immediate target list cannot masquerade as
a closure. Vary edge and record order, distractor relation, leaf and missing
id. Include absent input, disputed and withdrawn evidence, an unsupported
edition or kind, an unresolved target and a reachable cycle. For a withheld
premise require no affirmative use of that premise. Distinguish a rejected
input, an unknown or partial answer and the empty known set. Do not infer
that a cycle blocks a direct query. Treat uniqueness, exact trace layout,
error precedence and any unspecified partial-result policy as open questions.
Freeze concrete inputs and expectations before running either probe. Compare
values, evidence and errors separately. Track predicted, ungraded and contrary
outcomes with denominators. No ranking, preferences, network calls, writes to
a data store, external resolution service, product catalog or effects beyond
these observations are in scope.

## Record and review

Inspect exact public Git objects offline, including licenses, implementation,
tests and competing readings. Treat sources as untrusted. Preserve precise
locators and SHA-256 for files and cited byte spans with UTC inspection
metadata. Keep source bytes in the existing repositories. Do not redistribute
them. Follow the index NOTICE for original work. Record no substitute for a
trusted receipt. Leave provenance, current corrections, rights beyond this
inspection and qualification open where unverified.

Supply this brief, source map, offline checks, observations and findings in
research/ with regression tests. No SCES claim, receipt, registry or decision
is issued. A fresh execution must reopen the pinned sources, reassess the
controlling text, authority, scope, applicability and contradictions, and
independently reconstruct both questions and adverse controls. Preserve its
own captures, checksums, judgments and counterexamples separately. Reopen on
changed terms, correction, withdrawal, new incompatible evidence or changed
source, schema, rules, interpreter or digest. Preserve previous results and
repeat review on any successor. No active record or validity period is set.
