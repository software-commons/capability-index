# Prespecified comparisons

This addendum follows source inspection and precedes the first experimental
call. The release note and implementation difference motivated a deliberate
search for ordering disagreements. This is a targeted check, with no claim of
blind prediction. Named inputs and a finite census serve different purposes.

## Named inputs

Each case uses a fresh document per operation so a local-only constraint
cannot mask an independently meaningful direct query. The selected relation
is `needs`. Ignore the other relation from r to x. Write `uv` for an edge
from u to its prerequisite v. The base edges in input order are rd, rb, bz,
dz and da. The intended sorted walk takes b before d. It finishes z, b,
a and d, having already handled z on the first branch. Reversing record and
edge input order leaves these requirements unchanged.

| Case | Immediate targets | Local prerequisites |
| --- | --- | --- |
| shared, reversed | b and d, resolved | z b a d |
| disjoint, remove dz | b and d, resolved | z b a d |
| leaf z | empty | empty |
| branch b | z, resolved | z |
| cycle, add zr | b and d, resolved | reject |
| external, add pinned unavailable target a at r | local b and d, unresolved external a | outside local domain |
| absent root | no successful lookup predicted | no successful lookup predicted |
| omitted id, extra field, unsupported contract | reject | reject |
| conflict on rd | flag dispute | flag dispute |
| withdrawal on da | b and d, resolved | flag withdrawal |
| withdrawn operation | withhold | withhold |

Check presence of the exact affected evidence and unknown fields separately
from values. Resolution of an id is insufficient to authorize any inference.
Blocked evidence must stay visible. Do not score the precise residual list
under a disputed or withdrawn edge. Keep traces and observed error phases.
Missing-root handling and the exact response outside the local domain are
exploratory. A successful local lookup of an unavailable external target by
same-spelled id would be adverse evidence.

## Four-label census

Construct every subset of forward edges in every permutation of a, b, c, d.
Every finite acyclic directed graph admits a topological order, so taking
the union and deduplicating edge sets spans this specific population. Test
every root and both operations on each graph with supported synthetic premises.
No parallel edges, loops, external targets or unrelated relations here.

For direct links, compare the full one-hop target set, relation, resolution,
evidence and multiplicity, independently of list order. For prerequisites,
enumerate every path from the requested root. The first path to a shared
node in a sorted depth-first walk is the lexicographically least path. Add a
terminator greater than any label to each first path before sorting. This
places descendants ahead of their prefixes and keeps sibling subtrees in
order. Compare exact sequences, and separately check the weaker alternative
of the same reachable set once each with every prerequisite before its user.
The once-per-node reading is a study convention where the general profile
is silent. The disjoint example tests order without that dependency.

Retain every difference. A discrepancy flags that particular demand, without
establishing overall compatibility or the distribution of real requests.
The fixed 1.1.1 and 1.2.1 readers share implementation ancestry. Reproducible
differences do not by themselves settle contractual interpretation.
