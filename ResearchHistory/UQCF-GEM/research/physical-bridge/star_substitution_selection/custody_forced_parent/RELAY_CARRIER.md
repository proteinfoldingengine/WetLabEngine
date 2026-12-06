# One earlier membership loss identifies the relay tree before the source choice

On the seven named sites of the [nested relay](NESTED_REPETITION.md), two consecutive membership tables determine all six physical parent edges without supplying the tree, child order or rank vector to the inverse calculation. Either table alone is ambiguous. The inference assumes that the same rooted tree underlies both tables, that children's holdings are subsets of their parents' holdings, and that each internal vertex has two or three children. The earlier event and these model premises are supplied.

## Two observations

| Site | Before the marker loss | After the marker loss |
|---|---|---|
| R | xyzw | xyzw |
| A | xyz | xyz |
| B | xyw | xy |
| C | w | w |
| U, V | xy | xy |
| Z | z | z |

The single change is a legal loss of w at B. There has been no choice between x and y. In the first table, R is the only possible root because its row contains all roles. Only R can parent A and B. In the second table, only R can parent C. Together the tables exhaust R's three child positions with A, B and C. Z must then descend directly from A, the only remaining possible parent holding z. Hence A is internal. Only three sites remain to attach below the root's children: Z,U,V. A needs at least two children, and a second internal node below R would also need at least two. There are only three edges available there. A must therefore parent all three sites. The twin permutation changes their order and preserves every edge.

Both arity restrictions matter for this calculation. Allowing four or more children admits the flat six-leaf star if arity is unrestricted above; even with a maximum of four one can place U at R while A retains V and Z. Allowing unary vertices permits B to parent U while A parents V and Z. The mathematical reconstruction identifies an existing hierarchy on known sites.

## Enumeration and actual edit controls

The enumerator allows every parent compatible with every observed row, rejects cycles, checks arity, and repeats the count with the original per-site cover numbers supplied. A rank-zero site is a leaf in that additional control. Counts are numbers of named edge sets, without child order. The table below is the same for either later source choice.

| Available observations | Trees without ranks | Trees with ranks |
|---|---:|---:|
| Before the marker loss alone | 4 | 1 |
| After the marker loss alone | 7 | 3 |
| Both sides of the marker loss | **1** | **1** |
| After the later x or y loss at B alone | 6 | 3 |
| Both sides of that later loss, with the marker history omitted | 6 | 3 |

In the three rank-compatible trees without the marker history, exactly one of B,U,V is attached directly to R; the other two are below A. The ambiguity affects actual transport. With x removed at B and the checked fixed palette, the unmodified v16.52 worker makes x losses at U and V and sends both units to A on the reconstructed tree. On the alternative with U attached to R, the first U loss sends y to R and the first V loss sends x to A. The same physical entry rows and named ranks admit both replays. The corresponding edit receipts and independent complete-path checks are recorded for all three trees and both source choices. Each topology uses its documented deterministic site traversal; the difference in the parent destination of a loss at U follows directly from the different edge.

There is also a later informational substitute: among the six unranked candidates surviving the ordinary source cut, the receipt that B sent its original directly to R singles out the same tree. This receipt is available after the x/y decision. The w history identifies the tree before that decision. The historical loss at B and both subsequent candidate source losses have verified stock v16.26 atomic receipts. [Code](relay_carrier.py) · [Receipts and counts](relay_carrier.json)

## What the marker cannot select

Exchanging x and y fixes both observed membership tables. It also fixes a preparation with one equal original per occupied role/site up to the same role relabeling, including the w loss. Both proposed source cuts at B are legal on the uniquely recovered tree and the exchange interchanges them. A deterministic rule invariant under role renaming cannot select exactly one from those data: its output would have to be fixed by that exchange. Cutting both would empty B and violate coverage. Thus this particular history removes the topological ambiguity while leaving a precise symmetry obstruction to a single source loss. This scoped obstruction does not rule out an asymmetric incoming operation, a richer preparation, or a separately justified stochastic law.

The inverse calculation has access to both tables and persistent site identities. The stock normalizer still receives an explicit tree and an externally prepared source state. No live normalizer call here builds the inferred tree, reads a stored w receipt, or launches a loss from that receipt. Extending the result to repeated network formation requires both a mechanism retaining the relevant constraint and an inherited operation that uses it.

From the repository root, run the following with Python.

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
python -B "$audit/relay_carrier.py" "$PWD" | diff - "$audit/relay_carrier.json"
```

[Prospective question](RELAY_CARRIER_PLAN.md)
