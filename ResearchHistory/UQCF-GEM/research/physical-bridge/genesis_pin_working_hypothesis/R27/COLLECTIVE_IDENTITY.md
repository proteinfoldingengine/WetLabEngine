# Which collective identity prevents simultaneous volume expansion?

F16 · proposed Q01-R27-COLLECTIVE-IDENTITY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics, author replay. Independent scientific review pending.

**Exact identities among the seven R27 rays and projectors permit simultaneous expansion. Preserving the one density operator common to their two disjoint descriptions prevents it.** The first condition does not imply the second. The two cases differ even when all mixture equalities, ranks and participation coefficients are kept.

Here volume means the squared three-dimensional volume det Gram of an independent triple of unit representatives. There are 29 such triples, including all four triples of the original quartet. This is the full-dimensional question from [cycle weakening](CYCLE_WEAKENING.md). Lower-dimensional areas are different. The archive already contains orthogonal pairs, whose unit-vector areas cannot strictly increase.

## A collective state determined without choosing ensemble weights

Let P₀,…,P₃ be the original projectors and P₄,P₅,P₆ their three pair-plane intersection projectors in archived order. Retain the exact normalized vector dependencies in the real coefficient representatives of the previous study. The seven projectors have rank six as an operator family. The [existing relation](DEPENDENCY_FEEDBACK.md) spans their entire coefficient kernel. Separating its positive and negative parts and using unit trace yields

    ρ = (P₀+P₁+P₂+P₃)/4 = (10P₄+3P₅+131P₆)/144.

These weights follow from the unique relation. Neither an averaging rule nor a preparation is assumed. Every equality between convex mixtures of these projectors reduces to this relation after cancelling common terms and normalizing. In particular the two disjoint convex hulls intersect at exactly one full-rank state in the occupied span.

## Case 1. Preserve all internal identities

The previous family scales only the imaginary part of the Gram matrix by t in the dependence gauge. At t=1 it gives the archive. At t=0 it is real. All seven normalized vectors are identified across descriptions by one invertible linear map T on the span. This is an algebraic comparison, with no physical operation assumed.

Every signed Hermitian combination X of the projectors corresponds to TXT†. Congruence preserves rank, positivity, and the numbers of positive, zero and negative eigenvalues because it is an invertible change of variables in the quadratic form. Consequently the same mixtures coincide, the same mixtures differ, and all positive-order comparisons between weighted combinations have the same truth values. The entire labelled convex hull, including its common point, has the same affine relations. Even adjoining all normalized real combinations in this coefficient system preserves these identities, since all their lengths are unchanged.

Nevertheless each independent triple J has

    det Gram_J(t) / det Gram_J(1) = (131−3t²)/128.

Thus every one expands for 0 ≤ t < 1. At t=0 the common increase is 3/128 = 2.34375 percent in squared volume. For 0 < t < 1 all original active cycle signs remain intact. The endpoint is unnecessary to establish strict expansion.

In the same family the eigenvalues of 144ρ are 10 and 67 ± √(4096+9t²). They stay distinct, and the middle eigenvalue remains fixed. Even the eigenvector directions can be aligned by choosing one common basis for each description. The eigenvalues still show that the common state changes. Its two decompositions continue to agree with each other at every t.

## Case 2. Preserve the common quantum state itself

Use the three normalized intersection vectors as columns of F. In these coordinates their Gram matrix is

    U = F†F = I + iK,      K real skew,      δ = K₁₂² + K₁₃² + K₂₃² < 1.

This form follows from the seven fixed length equations in [the previous proof](CYCLE_WEAKENING.md). For D = diag(10,3,131), the common state is F D F† /144. Therefore

    det ρ = (10·3·131 / 144³)(1−δ).

All determinants of density operators here are restricted to the occupied three-dimensional span. Each independent triple has columns F C_J for a fixed invertible real matrix C_J, so its squared volume is det(C_J)²(1−δ). For ANY two admissible descriptions,

    V²_J(new) / V²_J(old) = det ρ(new) / det ρ(old).

The same formula applies to all independent triples of fixed real combinations. It proves that preserving the common state, even just up to a common unitary identification, fixes every full-dimensional volume. No individual pairwise distance or phase was prescribed. The determinant equality is a consequence of that stronger identity requirement. It is not derived from the existence of the common point.

More generally, if only the seven projector coefficients are retained, the common-state obstruction to simultaneous expansion still follows without the common volume ratio. The intersection triple alone has squared volume exactly proportional to det ρ by the same factorization. Alternatively Cauchy–Binet gives det ρ as 1/64 times the sum of the four original squared triple volumes. This last argument follows the [earlier global-information analysis](GLOBAL_INFO.md). Here uniqueness of the disjoint decompositions supplies the weights.

## How restrictive is state preservation?

Let x,y,z be the squared overlaps of the intersection rays in order 45,46,56. Any nonnegative x,y,z with δ = x+y+z < 1 is feasible by choosing the three entries of K to be their signed square roots. The eigenvalues of U are 1, 1±√δ. The real coefficient columns therefore still realize the exact normalized dependencies. In this family,

    144² tr(ρ²) = tr(D²) + 2(30x + 1310y + 393z).

The archive has (x,y,z)=(0,0,d), d=3/131. For every 0 ≤ u ≤ d/1280, the alternatives

    (x,y,z) = (917u, 363u, d−1280u)

preserve both δ and the weighted sum. Trace, purity and determinant fix the three eigenvalues. A common unitary alignment therefore makes ρ exactly identical across descriptions. The endpoint removes the original 56 overlap entirely. Hence state preservation has room for genuine changes in pairwise geometry.

Purity alone allows simultaneous expansion. At archive purity the weighted sum equals 393d and is at most 1310δ. Thus δ ≥ 393d/1310, attained with (0,393d/1310,0). The sharp largest squared-volume ratio at this purity is 1301/1280, an increase of 1.640625 percent. Purity excludes complete phase collapse in this family while allowing that expansion. Neither purity nor spectral conservation was supplied in Case 1.

## Boundary

The geometry specifies a unique state in each realization. It does not require those states to be physically identical across realizations. No physical implementation of T, availability of the state, or onset is inferred. The next open issue is whether actual R27 constraints single out that common density operator as an unchanged physical state, beyond keeping its two descriptions equivalent.

Run python collective_identity.py alongside cycle_weakening.py with SymPy and assertions enabled. [Verifier](collective_identity.py) · [exact replay](COLLECTIVE_IDENTITY_REPLAY.txt). Both the new and inherited checks reproduced. The congruence and determinant arguments are analytic.
