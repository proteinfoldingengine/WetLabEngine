# When one chart supplies both alternatives

UQCF-GEM · Exploratory research · 15 December 2026 (Arizona) · Independent review pending

**The archived relationships can supply both branches, both common results and a different next legal interaction. They do not require a coherent physical implementation.** A three-row example separates the two claims. No endpoint search is passed to the withdrawal function. The coherent example below is a conditional construction and does not establish a physical Genesis Pin.

## What the scan asks

The [prior single-use result](../kl_one_use/README.md) considered arbitrary pairs. Here start from one [stock chart](../kl_leaf_access/stock/atomic.py) and take all legal first withdrawals. For every unordered pair X,Y of different children, let M be their rowwise intersection. Depth counts strict withdrawals after reaching either child. It is a graph distance, with no assertion of a clock or an executed sequence.

If M fails coverage then no common descendant exists. Otherwise M is the unique common chart at depth one. Both deleted incidences were terminal in their rows and the remaining one can still be deleted from either child. At depth two the shared charts are **exactly** the legal children of M. Each has one fewer incidence than M and lies inside M. Conversely the route through M reaches each such result. Thus two is the earliest equal depth at which a sibling pair can have multiple shared charts. Deletions only shrink the set of all descendants. The fork exposes an existing set of possibilities and does not manufacture a previously unreachable chart.

The [scan](scan.py) used every distinct-row cover of the archived tree representatives through five vertices and four initial rows. Children may have identical rows. Counts refer to the enumerated charts, without a further symmetry quotient.

| Test | Count |
|---|---:|
| Starting charts and accepted first edits | 3,522 and 19,995 |
| Sibling pairs with common parent counted per parent | 59,997 |
| One common chart at depth one | 54,842 |
| Multiple common charts at depth two | 52,467 |
| At least two such charts with different counts of next moves | 27,814 |
| Both an active and a terminal result among those common charts | 196 |
| Parent has exactly two first moves and multiple common charts at depth two | 4 |

Only the last four require no choice of a pair among additional initial moves. They are two examples with and without an extra root-only row. They establish minimality of the tree size and row count **within this scan for that last test**, not universal physical minimality. We selected examples retrospectively. The code compares the complete depth-two sets by enumeration against the intersection formula.

## Positive example with a relationally identifiable next actor

The tree has a root 0 with children 1 and 2 and a chain 1–3–4. Each string is a row. The holder of 2 has an intrinsic role because 2 is the only global leaf directly attached to the root. The root is part of the inherited data. No extra marker, memory or named address is needed to define this role.

| Chart | Memberships | Legal consequence |
|---|---|---|
| R | 013 / 0123 / 0134 | Exactly X or Y |
| X | 01 / 0123 / 0134 | Two more withdrawals can reach A or B |
| Y | 013 / 012 / 0134 | Two more withdrawals can reach A or B |
| A | 0 / 012 / 0134 | Only the holder of 2 can withdraw vertex 1 |
| B | 01 / 02 / 0134 | Only the other short row can withdraw vertex 1 |
| T | 0 / 02 / 0134 | No withdrawal |

A and B exhaust the two-step results from either X or Y. Both permit exactly one further move, to the same T. The operational difference is **who can move**, even though the final chart and move count agree. Swapping names preserves the distinction. The [witness](witness.py) checked all 24 permutations of nonroot vertices times all six row orders. The roles define consistent blocks on the resulting renamed configurations.

## What interference would require

Consider a closed two-input, two-output isometry taking X,Y to A,B with no auxiliary record and all four entries nonzero. For an equal superposition of X and Y with phase φ the probability of A is

$$
p_A(\phi)=\tfrac12+\mathrm{Re}\big(e^{i\phi}\overline{U_{AX}}U_{AY}\big).
$$

Thus **every** such realization has some phase sensitivity in the identity of the next eligible actor. This claim requires no chosen mixing angle. It assumes both amplitudes exist and a coherent relative phase is accessible. A resolved terminal alone would miss the distinction.

For an illustrative fully specified control, count ordered two-step paths using every permitted intermediate. The counts and one signed isometry are

$$
N=\begin{pmatrix}2&1\\1&2\end{pmatrix},
\qquad U=\frac{1}{\sqrt5}\begin{pmatrix}2&1\\1&-2\end{pmatrix}.
$$

Rows are A,B and columns X,Y. Counts alone give normalized column overlap 4/5, which is incompatible with preservation of distinguishability. If one *assumes* magnitudes proportional to counts, orthogonality requires opposing overlap phases. The displayed real convention is one choice. It gives A probabilities 9/10 and 1/10 for the plus and minus preparations, and 1/2 after dephasing. These are conditional calculations. Neither coherent preparation nor a phase convention relative to that preparation follows from the chart. A permutation restricted to X→A and Y→B also respects legal support but has zero interference. Retaining orthogonal source records can preserve all four nonzero probabilities while removing the interference.

**Why the aggregate isometry cannot simply be identified with the stock moves.** The first layer from X,Y has only one shared intermediate. If both reach it, isometry forces their records there to be orthogonal. With one basis state per chart and no other record this is impossible. Even allowing fresh records, each one-step chart channel is insensitive to input phase in all displayed probabilities by the one-shared-result theorem. If the next channel acts on the chart alone, its output probabilities depend only on the preceding chart diagonal, so composing such channels cannot realize the illustrated contrast. A collective operation or coherent access to retained records would need a separate derivation. The two-dimensional map extends by the adjoint on the output sector, which would allow gains outside the stock rule.

## Negative control from the other fork

For the chain 0–1–2–3–4, describe rows by their maximum depth. The source (2,3,4) has children X=(2,2,4) and Y=(1,3,4). The swapped source also has X and gives Y′=(3,1,4). The two depth-two outputs shared by X and Y leave different counts of further moves. But Y and Y′ have just one common output, (1,1,4). A single untagged, row-equivariant isometry on this entire renamed input family must assign equal magnitudes there to the two mirror inputs. Orthogonality forces both to vanish. Each mirror then occupies its sole remaining output, leaving only (1,1,4) for X. No mixing remains. Silently retaining which parent led to X would change the problem.

The [recent common-predecessor audit](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7758768041) likewise distinguishes coherent addition of alternatives from separately recorded terms. Here the next unresolved test is whether an existing operation can coherently consume the distinguishable records required at the single shared intermediate without an externally selected interaction or readout.

## Reproduction

Run `python3 -B scan.py` and `python3 -B witness.py` in this directory with Python 3.10+ and compare with [scan.txt](scan.txt) and [witness.txt](witness.txt). The scan checks all first edits against the pinned source, uses the local terminal-and-coverage test deeper in the graph and replays the positive example directly through stock at every depth. Parent commit `a152fc385e5fc76c351ab0bbfb5fb5dbb79281be`. No physical implementation, independent project review or merge is claimed.
