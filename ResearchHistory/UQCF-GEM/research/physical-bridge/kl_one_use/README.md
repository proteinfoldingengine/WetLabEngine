# Does a reversible occurrence have to leave a usable decoder?

UQCF-GEM · 15 December 2026, Arizona · Exploratory derivation, independent review pending

**No.** Orthogonality supplies a mathematical discriminating projector. It does not put that projector, a suitable interaction or an inverse in the physically available set. Below a single isometry between two sectors of the same membership space hides a previously visible distinction from **every** chart test compatible with the downstream support, even allowing coherent operations. We never invoke the original interaction again.

This follows the [future-access calculation](../kl_future_access/README.md), the [internal capacity audit](../kl_internal_capacity/README.md) and the [agent's assessment of retained grades](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7758180965). That assessment concerns a separate P1 interface. We have no identification of the chart construction with P1.

## One occurrence, two physically different possibilities

For an isometry V and any old effect E, the operator $VEV^\dagger$ is a valid effect and has exactly the old probabilities on the image. This follows from $V^\dagger V=I$. It does not require recurrence or an inverse operation. Implementability is a separate statement. If the apparatus or records can realize this transported family, access survives. A different measurement may also suffice.

Here is a test without selecting a preferred final result. For each input chart i let $N(i)$ be its permitted output charts. Consider **any** one-use isometry W with this support, with arbitrary complementary records,

$$
W|i\rangle=\sum_{z\in N(i)}|z\rangle |r_{zi}\rangle .
$$

A chart test may distinguish every z but cannot directly measure the complement. If i and j have only one common destination z, input orthogonality gives $\langle r_{zi}|r_{zj}\rangle=0$ since no other term can cancel it. If they have none, there is no cross term at all. Consequently the probability of every output chart is independent of relative phase on any set of inputs whose destination sets meet pairwise in at most one chart. This includes every classical postprocessing and any coherent implementation with that support and readout. An extra accessible outcome flag must be included in the displayed interface if it is measurable.

**Sharp converse for the permissive support model.** Two common destinations z,w permit columns $(|z\rangle+|w\rangle)/\sqrt2$ and $(|z\rangle-|w\rangle)/\sqrt2$. Opposite real superpositions can then be perfectly distinguished by the chart. A phase adjustment handles a different quadrature. This proves possibility on that pair. Extending to arbitrary extra inputs may use orthogonal complementary flags and at least one allowed destination each. It does not establish an inherited mixer or a fixed-space extension for every domain.

## What the archived support actually permits

The [stock rule](../kl_leaf_access/stock/atomic.py) removes one membership without losing coverage or ancestor closure. If idling or a single withdrawal is allowed, **every distinct pair has at most one common outcome**. Equal-size charts must meet at their intersection after removing one incidence apiece. For unequal sizes only the smaller input itself can be shared. Thus even an arbitrary coherent lift of that one-step support cannot convert relative phase into displayed chart probability.

For a stronger control give the decoder every withdrawal descendant, including the input itself, as a single possible output relation. We do not assume that any sequence is run. Intersect the two charts row by row. If coverage fails there is no common descendant. Otherwise the intersection is ancestor closed and is the largest common descendant. Every covered closed subchart is reachable by removing excess tips first while retaining the target. The intersection is the only shared result exactly when it has no legal removal. A repeated global leaf or a local tip internal to the tree permits a removal. In the latter case another row must contain a child. These observations give a direct test without searching paths.

For the 3,522 archived starts, comparing only charts on the same rooted tree with the same row count in their archived order, the count is:

| Allowed support | No shared chart | Exactly one | At least two |
|---|---:|---:|---:|
| Idle or one withdrawal | 1,359,227 | 26,471 | 0 |
| All withdrawal descendants | 662,256 | 77,369 | 646,073 |

These are counts of pairs, not probabilities or counts of actual interactions. The larger support is a permissive mathematical control. For example C and A below have two common descendants, A and T.

## A closed, anonymous example

Use the six chart states from [cases 11–13](../kl_internal_capacity/README.md). Digits denote vertices and slashes separate existing rows.

| Chart | Memberships | Stock single withdrawals |
|---|---|---|
| P | 0/013/0124 | T |
| Q | 0/0123/024 | T |
| C | 012/013/024 | A or B |
| A | 01/013/024 | T |
| B | 02/013/024 | T |
| T | 0/013/024 | None |

Let $S=(P+Q)/\sqrt2$ and $D=(A+B)/\sqrt2$, writing letters for basis vectors. The two inputs S and C are perfectly distinguished by counting the legal withdrawals of the displayed chart, one versus two. Define one occurrence on the three-dimensional input sector by

$$
S\mapsto (D+T)/\sqrt2,\qquad
C\mapsto (D-T)/\sqrt2,\qquad
(P-Q)/\sqrt2\mapsto(A-B)/\sqrt2 .
$$

The output vectors form an orthonormal basis of the other three-dimensional sector. This isometry uses no additional storage. It extends to a unitary by exchanging the two sectors with the adjoint on the return block. The pairing of A with P and B with Q uses the transferred internal vertex. The simultaneous interchange P,Q and A,B changes only the odd signs. The construction extends consistently to all six disjoint renamed blocks. Neither input needs a named holder.

Both outputs display A,B,T with probabilities 1/4, 1/4, 1/2. More strongly, the downstream support sets are {A,T}, {B,T}, {T}. Every pair shares just T. By the theorem, **every** permitted downstream chart test has exactly zero contrast between the two outputs. The distinction remains perfectly accessible to an unrestricted coherent projector onto $(D+T)/\sqrt2$. This projector is invariant under exchanging A and B. Absence of a named reference cannot by itself explain the blindness.

**Which assumption does the work?** The constructed occurrence is a partial physical rule from the P,Q,C sector. Its domain is disjoint from its image. Even the expanded deletion support never returns the image to the input domain. This gives a state-dependent condition for non-reuse with no external clock. The occurrence itself is a supplied reorganization beyond stock withdrawals. The missing permission to run the reverse block is also a model choice. The unitary extension is a consistency witness, not a licensed physical operation on every input. In particular T is not required to be fixed by that extension. The downstream test bounds apply even with unobserved complementary records, although the example itself needs none. Only the declared chart readout is covered. The archive alone does not classify every physically conceivable interaction.

## What access would be sufficient?

For this pair let F be any attainable binary effect on the output space, including any admissible processing. Its probability difference is exactly

$$
2\,\mathrm{Re}\langle D|F|T\rangle .
$$

Thus one nonzero real cross term suffices and is necessary. No original interaction need persist. Any other physical process with that sensitivity would do. The chart tests above all lack it. A direct coherent comparison would recover the distinction without reusing V. The same isometry admits both access models, so preserving global information cannot decide between them. If every global unitary or the full return block is always available, the negative example no longer describes that physical contract.

The next source question is whether an inherited operation has that cross term on its own physical domain. A passive grade summary, a reverse matrix written on paper or a software test that reads a whole chart is insufficient evidence.

## Reproduction and scope

Run `python3 -B check.py` in this directory, Python 3.10+ with standard library only. Compare with [results.txt](results.txt). The [script](check.py) replays the archived capacity and stationarity checks, counts all comparable pairs, verifies the six blocks, and compares the intersection test against direct traversal on all 90 within-block pairs. The orthogonality and arbitrary-support arguments are analytic. Parent commit `d52c089e1000a224124a14f20cc1dcfc62f00c05`. No recurrence, positive launch probability, physical access mechanism or independent review is claimed.
