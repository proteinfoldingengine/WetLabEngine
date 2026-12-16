# Can existing relationships carry the record of their own change?

UQCF-GEM · December 15, 2026 (Arizona) · Exploratory, pending independent review

**Yes for a specified closed representation.** The same finite set of membership configurations gives both the number of orthogonal origins requiring room and the number of orthogonal outputs that can preserve a given consequence. In the archived examples two sources can leave different records in a row that already exists. Those records select different legal withdrawals. A third source competing for the same consequence gives a strict capacity deficit. Nothing here forces an occurrence.

## What counts as an existing relationship?

Use exactly the rooted tree, row positions and possible ancestor-closed memberships for that tree. There is one basis vector per complete chart, including configurations with repeated rows allowed by [atomic](../kl_leaf_access/stock/atomic.py). There is no tensor factor for history, actor, clock or environment. Renaming rows or tree vertices acts by permutation. Distinct memberships are distinguishable in the model even when symmetry exchanges them. Identifying all renamed copies as a single physical state would change both the demand and the available capacity.

This is a precise closure hypothesis. Restricting records to existing relationships does not by itself specify the number of physical states per relationship. Here the membership basis is exhaustive by assumption. A record can change an existing incidence. If absolutely every incidence is fixed, a complete chart spans just one ray and no two orthogonal histories fit there. Relative phases require at least two basis components.

The [earlier capacity audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/d49b9a64a301f50c5d9f1165ce925567de5d011f/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_conservation/capacity/README.md) counted the complementary records needed behind exact endpoints. Here a coarser consequence can leave room *inside* the chart. Following the [twenty cases](../kl_stationarity/audit.txt) and [stationary dependency tests](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7757397203), keep the same holders of every global leaf and require the inherited cover number h to increase by one. h is the largest, over parents, of the minimum number of rows covering their children, with floor one. Choose this observable because every strict withdrawal route from these twenty produces that increase. It is a diagnostic, not a derived obligation. The proposed outputs need not be deletion-only descendants.

## Counting both sides

For fixed leaf holdings and starting h, let S contain the selected distinct starting charts. Let Z contain **all** valid charts on the same rows and tree with those holdings and cover h+1. The trimmed chart T keeps only root-to-leaf paths for the leaves each row holds. In the twenty cases T is in Z. We consider both the gross size of Z and the capacity when T is required to remain fixed, as in a terminal-preserving model.

With T fixed, unitarity makes outputs of all other inputs orthogonal to T. Thus the available dimension is $K=|Z|-1$, and the demand for certain arrival from each selected source is $D=|S|$. For any unitary U fixing T,

$$
\sum_{s\in S}\Vert P_Z U|s\rangle\Vert^2 \le K .
$$

Indeed the source columns are orthonormal and their summed squared projections on each free basis direction are at most one. Each source can arrive with certainty only if $D\le K$. Without additional constraints that inequality is sufficient by swapping the source vectors with distinct free output vectors. This counts mutually distinguishable states, not bits or a rate. Additional transformation or symmetry restrictions can lower feasibility. The number of archived sources is a specified demand, not a census of every preparation physically required to move.

### A pair that fits and a third source that does not

IDs 11–13 already contain three rows. A slash separates rows and each digit denotes a vertex. Vertex 0 is the root. Below the source cover is one and the output cover is two.

| Source | Initial chart | Reorganized chart | Only next legal withdrawal there |
|---|---|---|---|
| 11, P | 0/013/0124 | 01/013/024, A | Vertex 1 from the first row |
| 12, Q | 0/0123/024 | 02/013/024, B | Vertex 2 from the first row |
| 13, C | 012/013/024 | Competes for A and B | Its own two stock withdrawals already lead to A and B |

Both P and Q have just one stock withdrawal, to the same T = 0/013/024. Their extra internal vertex can instead move to the first, previously root-only row. The global leaf owners, row count, tree and total number of incidences are unchanged by that transfer. A and B are also actual stock descendants of C. They are not additional dimensions. Applying the original legality test at A and B gives different single legal edits. Each edit leads to T. The code verifies the alternatives by enumeration. The stock function still takes a caller, row and vertex. A usable distinction does not prove autonomous invocation.

Exactly three charts qualify for Z, namely T, A and B. Swapping P with A and Q with B while fixing C and T gives a unitary permutation. Extending these swaps to every renaming is consistent on all 36 renamed configurations, with 24 moved. The exchange is a proposed reversible reorganization, outside the deletion-only rule. Restricting every column to deletions or idling on this finite closed basis would force a diagonal unitary, since it would be triangular in order of total memberships.

**Sharp three-source bound.** With T fixed, at least one of P,Q,C has probability at most 2/3 of producing the cover increase. All three can attain 2/3 simultaneously without a tag. In the ordered source basis P,Q,C let

$$
D_0=(1,1,-2)/\sqrt6,\qquad E_0=(1,-1,0)/\sqrt2 .
$$

Swap these orthonormal vectors respectively with $(A+B)/\sqrt2$ and $(A-B)/\sqrt2$, fixing the orthogonal complement. The missing direction is the uniform source vector. Each source has squared projection 1/3 there. The transformation respects the exchange of P,Q and A,B. The result concerns a single coherent unitary with source mixing allowed. It is not a probability forced by the archive. If T may move, all three outputs are available and the permutation can also swap C with T. The deficit depends on keeping the terminal occupied.

### When even the type of distinction matters

For an involution exchanging two sources, their sum and difference are even and odd. A commuting unitary can transfer both fully only if the target contains both symmetry types. With the terminal fixed, the exhaustive counts are

| Source IDs | Gross rank | Free rank | Free even | Free odd |
|---|---:|---:|---:|---:|
| 09,10 | 1 | 0 | 0 | 0 |
| 11,12 | 3 | 2 | 1 | 1 |
| 17,18 | 1 | 0 | 0 | 0 |
| 19,20 | 2 | 1 | 1 | 0 |

For 19 and 20 even freeing T leaves two even directions and no odd direction. A count of two for two sources would incorrectly predict symmetric feasibility. With T fixed the only free chart is 01/02/03/014. The even source combination can swap with it, leaving the odd direction at the source. This gives at most and exactly one half arrival probability per source under the exchange symmetry when arbitrary within-sector mixing is allowed. Comparing 09,10 with 11,12 illustrates the role of an already-present row. No row is created during any transformation.

## Interpretation and audit

The capacity is relative to which consequences must survive. Preserving the complete terminal, the cover observable, or the full future menu are different requirements. Our positive example uses a change in that menu to encode origin. There is no conclusion that nature fixes T, preserves h+1, exhausts all physical states in the chart, or requires these inputs to leave. A stationary identity is always admissible here. A stronger test would derive which distinctions an existing participant must retain from its allowed interactions alone.

Run `python3 -B check.py` in this directory with Python 3.10+ and compare with [results.txt](results.txt). The [script](check.py) reruns the archived 3,522-chart scan, checks its saved output and stock blob, enumerates each larger output set including repeated rows, resolves the four collision symmetries, verifies the permutation and checks the balanced projection with exact rational arithmetic. The input study is pinned by parent commit `4cce0d93cb482f4882621176db26fbd4873fd4fe`. No experimental verification, physical activation or project review closure is claimed.
