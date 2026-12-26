# Complete pairwise fidelity ambiguity for two anchor planes

F16/Q02-R28-COMPLETE-FIDELITY-ALIGNMENT-AMBIGUITY · conditional finite pure-ray theorem. [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/e9a1788e4c89c5c12f1aed685c0883ba835b95b6) · [reviewed hinge and one-bridge geometry](https://github.com/proteinfoldingengine/WetLabEngine/commit/54ce1ca98bdd40603f70403a5ab44cfce2387a6b) · [signed predecessor review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8087747798). Observer 33's finite Born-probability and joint-record problem is separate.

## Claim

Use standard pure-ray quantum mechanics in occupied complex dimension three with distinct rays (a,h,y) and (h,b,z). The two anchor fidelities to h equal 1/9. Supplied site fidelities of (a,y),(h,z) equal q² = 1/16, and (h,y),(b,z) equal p², where p=1/12+2√2/9. These are the six BDRH tile values. The two anchor planes are span(h,a) and span(h,b), selected by the inherited middle-value rule in each triangle. The triangle roles refer to the given six-edge incidence, and no geometric orientation, reference vector, receiver or dynamics is supplied.

There is a nonempty open set of the four added cross fidelities (a,b), (a,z), (y,b), (y,z), with the six inherited values fixed, for which every complete table admits both an aligned realization and arbitrarily nearby tilted rank-three realizations. Hence no rule given only these ten magnitudes can decide whether the two inherited anchor planes coincide throughout this domain. This is an open-set counterexample, without a claim about every exceptional pair of cross targets.

## Four independent compensating phases

Use an orthonormal coordinate basis (h,w,n) as a proof chart with h=(1,0,0) and k=2√2/3. Put a=(1/3,k,0) and define the aligned chart by

    b(β) = (1/3, k exp(iβ), 0)
    y(φ) = (p, Y(φ), A(φ))
    z(β,ψ,γ) = (q, exp(iβ) Z(ψ), exp(iγ) B(ψ))
    Y(φ) = (q exp(iφ) − p/3)/k
    Z(ψ) = (p exp(iψ) − q/3)/k
    A(φ) = sqrt(1 − p² − |Y(φ)|²)
    B(ψ) = sqrt(1 − q² − |Z(ψ)|²).

All six tile fidelities hold exactly by substitution. At (β,ψ,φ,γ)=(π/2,0,0,0), Y=Y(0), Z=Z(0), A=A(0), B=B(0) are strictly positive. To see this directly, 3/8<p<5/12 and q=1/4 give 0<q−p/3<1/4 and 0<p−q/3<1/3. Thus p²+Y² < (5/12)²+(1/4)²/k² <1 and q²+Z² < (1/4)²+(1/3)²/k²<1. Each tile spans C³. Hinge fidelities distinguish h, the sites and the outers, except that a and b share the same hinge fidelity, while F(a,b)=65/81<1 distinguishes their rays. These rank and distinctness statements persist in a neighborhood.

Rotate the entire right pair b,z, leaving h fixed, by a real rotation R_t on the span of (w,n) that takes w to cos(t)w+sin(t)n. This is a parameterization of alternative static tables and not a proposed physical transformation. Define C(t,β,ψ,φ,γ) as the vector of the four cross fidelities after this rotation. The six old comparisons stay fixed for every parameter. At t=0, cross fidelity F(a,b) depends only on β, F(a,z) only on β,ψ, F(y,b) only on β,φ, and F(y,z) can depend on all four. Hence the phase Jacobian in the given order is lower triangular. At the reference point its diagonal entries are

    −16/81,   −2pq/3,   2pq/3,   2 Y Z A B.

For example, a†z = (q/3)(1−exp(iβ))+p exp(i(β+ψ)), while y†b=(p/3)(1−exp(iβ))+q exp(i(β−φ)). At the reference y†z=pq+iYZ+AB and its γ derivative is iAB. These give the displayed nonzero derivatives of the squared moduli. The first derivative follows from |1/9+(8/9)exp(iβ)|². The determinant is positive, and the exact verifier cross-checks every zero above the diagonal by Cartesian Gram derivatives.

The map (t,phases) ↦ (t,C) is continuously differentiable on this neighborhood with invertible derivative. The local inverse function theorem supplies a product neighborhood (−δ,δ)×U in its image around (0,C₀). For each fixed cross-value vector c in U and each |t|<δ it yields phases that realize c. For t=0 the planes coincide. For sufficiently small nonzero t they differ because the right anchor plane contains the line through cos(t)w+sin(t)n in h-perp and the left line is w. Distinctness and rank three persist as above; the squared overlap of the two complementary lines is cos²(t). This proves coexistence at exactly equal complete pairwise tables without any finite sampling or tolerance argument. The proof does not claim constructive algebraic closed-form phases for each t.

## One permutation-invariant scalar beyond fidelities

For unit rays define P_x=|x><x| and T(a,h,b)=Re Tr(P_a P_h P_b). Rephasing leaves T unchanged, cyclic permutations leave the trace unchanged, and reversal conjugates the trace. Thus T is invariant under every permutation of the triangle as well as common unitary coordinate change. The three-anchor Gram determinant is

    D = 1 − F(a,h) − F(h,b) − F(a,b) + 2T.

Because h,a are independent, the two planes coincide iff D=0, in any finite dimension. At fixed pairwise data this one real third-order scalar therefore decides the alignment predicate. In the chart along the implicit branch D=k⁴ sin²(t)=64 sin²(t)/81, so T increases exactly by 32 sin²(t)/81 relative to the aligned realization of the same table. The determinant identity is standard Gram algebra; the new result is an open family in the reviewed hinge admitting identical complete pairwise data and differing alignment, plus its exact invariant witness. Availability of the third-order scalar as an empirical readout is not supplied or derived.

## Controls, limits and next test

The exact Python/SymPy replay checks distinctness and both spanning tiles at the aligned point, all phase-Jacobian entries above its diagonal, the determinant sign, and the six label permutations of T. The fixed-phase tilt with cosine 3/5 changes F(a,b) from 65/81 to 601/2025, rejecting an uncompensated preservation claim. An exact separate anchor-only control with sine 1/4 and adjusted β demonstrates T increasing from 1/81 to 1/27 while the three anchor fidelities are fixed. That finite control checks the scalar formula; the local inverse theorem proves full-table coexistence. Identity on either full completion preserves all encoded information and every invariant. A supplied nonzero T contrast between two realizations records a geometrical difference, without implying a change ever occurs or a receiver uses it.

The compatible value set U is local with six tile weights fixed. Exceptional full or partial tables may still force alignment. A falsifier would be a dependent phase Jacobian at the stated point, a ray collision or altered comparison along the inverse branch, or a counterexample to the triad/Gram identity. Next determine which exceptional two-edge targets compel alignment and whether any independently justified physical occurrence can supply the third-order scalar.
