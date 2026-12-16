# Is exclusive redistribution intrinsic?

UQCF-GEM · Exploratory result following [record response](../kl_record_response/README.md) · Independent project review pending

**No universal requirement follows from conservation.** On the same 25 charts a relative sign can change the number of legal next withdrawals from two to three without any vertex losing its sole holder to another sole holder. A different sign record on the same tree obeys a sharp obstruction. If its two basis alternatives disagree on every leaf, perfect transfer of that sign to the other memberships requires at least 1/4 exclusive reassignment weight. The weight is on the two basis inputs. It is neither an event frequency nor a law requiring an occurrence.

## Premises

Use the [archived membership model](../kl_leaf_access/stock/atomic.py) with root 0 and chains 0–1–3 and 0–2–4. Each row contains its ancestors, and together the rows cover the tree. Every vertex can occur in either or both rows whenever those conditions permit. All 25 ordered charts are basis states. No ownership rule, fixed number of copies, time parameter, auxiliary or scheduled reuse is imposed. The distinction between the two rows is part of this representation. Both row and branch relabelings are respected in the examples.

Define an exclusive reassignment by comparing an input and an output chart. Some vertex occurs only in one row initially and only in the opposite row finally. For two rows this is exactly disjointness of its two holder sets. A change from one occurrence to two or the reverse is different. This is a test on net support. There is no intermediate trajectory assumed. Our principal counterexample has no such reassignment for **any vertex on any matrix entry**. The quantitative bound counts leaf reassignments on a specified pair of columns only.

Conservation means preservation of all inner products and global vertex coverage. We check the stronger property that every terminal chart is fixed. The positive examples are possible reversible maps used to disprove a necessity claim. The archive does not supply them as physical interactions.

## A consequential change with zero exclusive redistribution

| State | Rows | Legal next withdrawals |
|---|---|---:|
| X | 01 / 01234 | 1 |
| Y | 013 / 0124 | 1 |
| M | 013 / 01234 | 2 |
| N | 0123 / 01234 | 3 |

X and Y differ only in which row contains leaf 3. Their relative signs $(X+Y)/\sqrt2$ and $(X-Y)/\sqrt2$ have identical membership probabilities and identical reduced states outside that leaf's incidences. Both M and N contain every incidence of both X and Y. Leaf 3 is shared at output. M and N differ in whether vertex 2 is present in the first row.

Exchange the plus state with M and the minus state with N. Use the same rule on the three renamed copies and fix everything else. The four blocks are disjoint. This is an involutive unitary with no preferred row or branch. The sign becomes perfectly distinguishable in the parent memberships. The number of legal withdrawals is two versus three. Even the uniform mixtures over all four renamings retain the full contrast. All 32 directed off-diagonal entries connect comparable charts. The support consists of additions and their reverses. Every addition can be checked as an inverse of one or more archived withdrawals. The coherent combination is supplied. A different equivariant permutation exchanging X with M and Y with N instead gives zero sign contrast in the parent memberships.

If fixed total incidence is also demanded, a distinct permutation exchanges the two placements of the redundant parent membership with leaf assignments held fixed on each split chart with three parent incidences. It moves four charts, changes no exclusive holder and preserves total incidence. This control establishes nontrivial change only. It makes no claim of perfect sign transfer under that extra constraint.

The earlier [unresolved-sector study](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759957270) found a different restriction for a nine-chart star. There is an internal parent degree of freedom here that the star does not have. Forward withdrawal alone on the full finite chart basis would give a triangular unitary, hence a diagonal one. That additional restriction cannot force a nonzero transfer either.

## When exclusive redistribution becomes necessary

Take two basis charts A and B on any finite two-row rooted tree. Suppose each global leaf occurs exactly once in each input and all its holders are opposite between the two inputs. Compare the signs $R_\pm=(A\pm B)/\sqrt2$. A and B may themselves have different parent memberships. No additional degrees beyond the complete chart are available. For any isometry on this space, define

- $e$ as the mean squared weight in the A and B output columns on charts with at least one exclusive leaf reassignment relative to that column's input.
- $D$ as the trace distance between the remaining membership states of the two output signs after all leaf memberships are removed by partial trace.

The trace distance is a mathematical contrast. No physical measurement is required to define it. If neither input changes any exclusive leaf holder, the only leaf pattern they can share has **every leaf duplicated**. Ancestor closure then forces both rows to be the full tree. Its chart direction is unique. Orthogonality forbids a nonzero overlap there when all other patterns are disjoint. Thus $e=0$ implies $D=0$, even allowing arbitrary parent changes and shared leaves.

### Bound for a limited reassignment budget

For $0\le e\le1/4$ the bound is

$$
D\le 4(\sqrt e-e).
$$

For larger e use $D\le1$. In particular $D=1$ requires $e\ge1/4$. The proof requires neither exchange symmetry nor terminal fixation.

Write the A and B output columns as vectors $a_z,b_z$ on the remaining memberships for each leaf pattern z. At the fully duplicated pattern F there is just one chart. Put $w=(\|a_F\|^2+\|b_F\|^2)/2$. Row normalization of an isometry gives $w\le1/2$. Let $L=\sum_{z\ne F}\|a_z\|\|b_z\|$. Partial trace and the trace-norm triangle inequality bound D by L plus the product of norms at F. The latter is at most w and also at most L since its scalar overlap must cancel the sum of the other column overlaps. Hence $D\le L+\min(w,L)$.

Assign each non-F pattern to the input that can reach it without exclusive reassignment, if any. This is unique when it exists. Assign the remaining patterns arbitrarily. The mean weight m on incorrect assignments is at most e. By Cauchy–Schwarz within the two classes and again across the two cross products,

$$
L\le2\sqrt{m(1-w-m)}\le 2\sqrt{e(1-w-e)}=f(w).
$$

The second step uses $e\le1/4\le(1-w)/2$. The envelope $f+\min(w,f)$ increases up to $w=f(w)=2(\sqrt e-e)$ and decreases thereafter. Indeed $1+f'(w)\ge0$ before the crossing since $w\le1-2e$. This proves the bound, including e=0 by continuity.

### Saturation on the five-vertex tree

Use A = 0123 / 0124 and B = 0124 / 0123 from the previous study. Let $w_A,w_B$ be normalized equal sums of their respective two one-withdrawal children. Write $W_\pm=(w_A\pm w_B)/\sqrt2$ and F for the full chart. For $0\le a\le1$, send

$$
R_+\mapsto aW_+ +\sqrt{1-a^2}F,\qquad R_-\mapsto W_-.
$$

A swap of each sign with its W mode followed by a rotation of $W_+$ and F gives a full unitary, preserving the two exchange symmetries and fixing all four terminal states. This describes a single matrix. The weight on the opposite split pattern in either basis column is $e=(1-a)^2/4$. F duplicates all leaves and costs no exclusive transfer. The contrast in having all four parent memberships is $1-a^2=4(\sqrt e-e)$. The bound is therefore sharp. At the endpoint, the positive sign reaches F and the negative sign remains a superposition of one-withdrawal charts.

The previous 1/2 threshold concerned **any** change to the leaf pattern including duplication. At the new endpoint the total change weight is 3/4, with 1/2 on duplication and 1/4 on opposite split assignments. The definitions are consistent. A simple exchange of A and B leaves the sign states unchanged as density matrices, so even unit reassignment weight need not yield a response.

## Reproduction

Run `python3 -B check.py` with Python 3.10+ and SymPy from this directory. The [script](check.py) reruns the [preceding audit](../kl_record_response/check.py), checks all 25 columns of the symmetric controls, and verifies 21 exact points on the sharp envelope. See [results.txt](results.txt). The general bound is analytic. Parent commit `565d33280557f4d074ec329c02ec40b2eed8f7d5`. No physical mixing, activation, observer or time evolution is derived.
