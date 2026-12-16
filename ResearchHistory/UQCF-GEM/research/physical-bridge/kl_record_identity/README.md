# Can a distinct quantum record require its own physical access?

Genesis Pin · 15 December 2026 · Draft for independent review · Physical bridge NOT_DERIVED

**Global orthogonality alone does not imply that an internal physical process has access to the distinguishing relationship.** It guarantees a mathematical separator. Under the inherited withdrawal rules we can identify exactly which holder rows must remain available for one kind of distinction to become accessible. The rules even define a joint matrix that separates a specific pair perfectly. They do not establish a physical implementation of that matrix.

## Three meanings of distinguishable

For a pair of density operators write $D=\rho_+-\rho_-$. Orthogonal supports supply a separating projector in the full operator space. For a proposed set of existing physical responses $F$, even partial sensitivity requires some response effect $E$ with $\mathrm{Tr}(ED)\ne0$. This is a diagnostic for a possible probability difference. No measurement has been applied. If operational distinguishability by that set is a premise, sensitivity is already assumed. Even that assumption cannot force a response to occur.

The full space and the chart-diagonal effects give different answers on the same states below. Each is consistent with global orthogonality. The latter give every classical predicate, even the complete chart. Allowing only those predicates is a countermodel to necessity, not a derivation that nature enforces this restriction. The stronger missing-row result below applies to arbitrary coherent responses on the retained systems. For background on dependence on available effects see [Matthews, Wehner and Winter](https://arxiv.org/abs/0810.2327).

## One active example with no selected participant

Use [the previous tree](https://github.com/proteinfoldingengine/WetLabEngine/tree/3811dae927977f21f726e46b0a9f12bd5521acd2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_stationary_dependencies) with parent vector (−1,0,0,1,2). Each row contains the root and the ancestors of its entries. Use the ordered full-union two-row chart space, including possible equal rows. Keep vertices 1 and 2 in both rows initially. Each global leaf 3,4 belongs to one row. The following two normalized states each sum the two row orders of the chart shown with amplitude $1/\sqrt{2}$.

| Sector | Representative rows | Initial cover | Legal first withdrawals | Cover at completion |
|---|---|---:|---|---:|
| S, leaves split | 0123 / 0124 | 1 | Two, both quiet | 2 |
| T, leaves together | 01234 / 012 | 1 | Two, both quiet | 1 |

Consider the two record identities

$$
|R_\pm\rangle=(|S\rangle\pm|T\rangle)/\sqrt{2}.
$$

They are orthogonal and invariant under row exchange and exchange of the two tree branches. They agree on all four basis probabilities. The **sign** is the distinction. A single row can tell split from together by counting leaves, but it cannot tell plus from minus. Dephasing makes the two density operators identical. This differs from the previous cover example whose contrast survived dephasing. These are hypothetical coherent preparations. The stock program accepts chart rows and supplies no preparation of these signs.

### What survives every allowed forward implementation?

Let any isometry send each basis chart to a superposition of itself and its [legal withdrawal descendants](https://github.com/proteinfoldingengine/WetLabEngine/blob/3811dae927977f21f726e46b0a9f12bd5521acd2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L24-L38), with arbitrary complex amplitudes and auxiliary records. This is a constraint on support, with no ordering, departure probability or terminal choice required. The unchanged chart is allowed throughout.

A uniquely held global leaf cannot be removed because that would violate union preservation. Thus every S descendant has one global leaf per row and every T descendant has zero or two per row. Tracing out **either one row** kills every cross term between S and T because the discarded row values are orthogonal. All remaining systems together, even including every auxiliary record, have identical states for the two signs. Equivalently, eliminating coherence in just one row in the chart basis suffices to erase this difference. This includes any chart-diagonal read with arbitrary conditional processing of auxiliary records.

The sign still survives in the whole system by isometry. Hence an interface needs coherent access spanning both holders to have a chance of using it under this support rule. It need not read every detail of both. For the untransformed input pair, a coherent test on one branch spanning both holders already suffices, as shown in the proof. Equality after losing one row does not exclude joint correlations of local responses. The [Walgate et al. theorem](https://arxiv.org/abs/quant-ph/0007098) grants local quantum operations and classical communication for discriminating two orthogonal pure states. No such capabilities follow from a chart predicate here.

The same proof covers the full four-element orbit containing IDs 09 and 10 compared with the orbit of (01234,01). Here each component has exactly one legal withdrawal, triggering in the first orbit and quiet in the second. The equal normalized orbit sums again define two orthogonal signs. This uses the same tree and an expanded choice of inputs, not just the earlier four fixed-ownership charts.

## A positive result and a decisive control

There are 25 charts and 40 legal withdrawals. Encode **every** edge with entry one in the matrix $C_{ts}$ for source s and target t. The integer matrix

$$
K=CC^\dagger-C^\dagger C
$$

counts common predecessors minus common successors, including diagonal counts. On the records above,

$$
K|R_+\rangle=2|R_+\rangle,\qquad K|R_-\rangle=-2|R_-\rangle.
$$

The graph therefore specifies a perfect mathematical discriminator without designating a receiver or endpoint. This is a static identity. The adjacency matrix is not a unitary evolution. Computing a count in software does not give the chart coherent access to that count as a quantum observable.

There is a precise missing quantity for this candidate. The four relevant shared predecessors each admit one route to a split configuration and one to a together configuration. If the respective amplitudes are $\alpha$ and $\beta$ by symmetry, the difference in the two expectations of K is $4\,\mathrm{Re}(\alpha\overline\beta)$. Thus the existence of both routes alone cannot guarantee sensitivity.

For a control, give the two together charts phase i and all other charts phase one in a diagonal matrix U. Use $UCU^\dagger$ with the input records held fixed. All edge magnitudes, row and branch symmetries are preserved. The corresponding K now gives the same distribution on both signs. Keeping separate edge labels and summing the individual edge commutators also gives the same value on both. [Derivation and limits](PROOF.md)

## Which output rows must remain available?

For any two distinct basis charts, consider the sign between them. For each global leaf compare its two sets of holders. If the sets are disjoint, the retained rows must include at least one holder from each set. **Failing even one of these conditions rules out all sign sensitivity on the retained rows plus arbitrary auxiliary records for every allowed isometry.** If all conditions hold, there exists a permitted implementation with sufficient extra records that makes the sign perfectly distinguishable there. This existence result grants coherent auxiliary access. It does not guarantee that a particular implementation, participant or native read exists. [General theorem](PROOF.md)

| Ordered rows on this tree | Chart pairs | Pairs requiring zero rows with unrestricted tags | Requiring two | Requiring three |
|---|---:|---:|---:|---:|
| 2 | 300 | 132 | 168 | — |
| 3 | 64,980 | 23,364 | 37,008 | 4,608 |

Zero rows means the auxiliary alone **could** carry the sign under an appropriate isometry. One row is never the minimum under this particular resource convention. We tested all 521,040 pair and retained-subset combinations against reachable sets, once permitting all descendants and again restricting to terminals. Both scans matched exactly. The enumeration uses all ordered rows, unlike the earlier distinct unordered source enumeration. These are combinatorial counts.

## Physical boundary and next test

The [receiver review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7757864946) and [P1 grade check](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7758180965) distinguish carrying a difference from making it physically available. The [P1 map](https://github.com/proteinfoldingengine/WetLabEngine/blob/bed0f2b69fb5c271475aebb94242d6a631bbd1ad/ResearchHistory/UQCF-GEM/research/physical-bridge/P1_CANONICAL_RECEIVER_ACQUISITION.md#2-inherited-setting) sums classical grades. Its direct evaluation on basis probabilities cannot separate these signs. We have no provenance-bound P1 identification of this coherent pair or an unchanged consumer of its phase. The [reviewed separation of event typing, access and preparability](https://github.com/proteinfoldingengine/WetLabEngine/blob/bed0f2b69fb5c271475aebb94242d6a631bbd1ad/ResearchHistory/UQCF-GEM/research/physical-bridge/p1_receiver_access_review/ACCEPTANCE.md) remains in force.

For a proposed inherited response with input effect E, the decisive number is $2\,\mathrm{Re}\langle S|E|T\rangle$. Find a physical reason for a nonzero cross term on the same record, including the actual receipt handling and relative phase. A nonzero result would demonstrate sensitivity. It would still leave the occurrence of that response open.

## Reproduction

Use the sibling pinned stock file. Both scripts verify its Git blob ID. Tested with Python 3.12 and NumPy 2.3.5. Assertions must be enabled.

~~~bash
set -eo pipefail
for name in access identity
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

[Enumeration](access.py) · [Counts](access.txt) · [Matrix and erasure tests](identity.py) · [Outputs](identity.txt)
