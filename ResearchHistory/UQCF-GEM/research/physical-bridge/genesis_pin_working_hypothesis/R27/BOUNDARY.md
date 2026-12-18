# Does preserving identifiable relationships force a boundary?

Revision 27 · 17 December 2026 · Author calculations pending independent review

**No.** The [two-contrast constraint](RATIO.md) permits an open set of strictly interior examples with identifiable relationships and lossless global encodings. The missing condition for equality can be stated exactly.

## What counts as identification?

In the original model the token, pointer and two projectors are supplied. Test whether the four preparations retain their global Gram data, the relationships are individually distinguishable by their signatures, and the two contrasts can vary independently. This does not derive the tensor factors. In a separate control use the [earlier anonymous tree criterion](https://github.com/proteinfoldingengine/WetLabEngine/blob/195fd8b9b1515f92a220c4f8cdd89abf2e25e445/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/PREFERENCES.md). There each constituent must be uniquely identifiable from pair states and their incidence alone. Neither criterion requires a perfect single-shot readout.

## The equality condition in the original model

Use only the restricted three-sector frame of the ratio test. Keep N fixed, and use the same two-dimensional unitary on the L,F labels of all input columns. Let Δ be the signed difference of the two encoded densities at α = 0. Put x = Tr(PΔ), y = Tr(AΔ), c = −11/12, h = √23/12, d = 5/(36√23). Define

    z = Tr(i[P,A] Δ)/h.

On the active plane i[P,A] = hY/2, with Y the Pauli Y matrix. The active contrast has coefficient matrix d(n₁X + n₂Y + n₃Z), where n has unit length and X,Y,Z here are Pauli matrices. The three equalities x = d(c n₃ + h n₁), y = d n₃, z = d n₂ give

    ((x−cy)/h)² + y² + z² = d².

Thus the two-contrast ellipse is saturated exactly when the signed commutator contrast z vanishes. This is a test of the projection onto P,A. It does not require the operators to commute or all coherence to disappear. Conservation fixes the three-component length in this restricted family. It does not require all of that length to be visible in two coordinates. The larger feasible sets in RATIO.md contain this entire ellipse, so a strictly interior point here is interior there too.

## Explicit interior witness

On L,F take the matrix with diagonal entries 3/√10 and both off-diagonal entries −i/√10, with identity elsewhere. This specifies equivalent state vectors, with no physical operation or temporal order presumed. It maps Y to (4Y+3Z)/5. All twelve input columns have their original Gram matrix. Both contrasts are nonzero:

    y = 3d/5,   x = −11y/12,   z = 4d/5.

The normalized squared radius in the two reported coordinates is 9/25. The magnitude of y is only 60% of its restricted maximum. The same ratio −11/12 also occurs at maximal |y|. Observing that ratio cannot certify saturation.

P and A have different ranks (3 and 9), and PAP = P/24. The four P probabilities in order (0,+), (0,−), (π/2,+), (π/2,−) are approximately 0.79057, 0.80650, 0.83219, 0.82062. Each token density has three distinct positive eigenvalues with multiplicities 1, 3 and 5, so its sector projectors are recoverable from the density. The pointer remains maximally mixed. These are exact inequalities checked symbolically, with rounded values for display.

This is robust. In a neighborhood with n₂ positive, n₁ and n₃ are free coordinates and the absolute Jacobian determinant of (x,y) is d²h > 0. Strict spectral and probability separations persist by continuity. In fact at the ellipse boundary the corresponding map from the orientation sphere has differential rank one. If independence means two independent first-order variations in this family, that stronger local condition favors the interior.

## Anonymous constituent control

This second construction holds the actual defining pair data fixed. It does not claim that the original writer contains 33 sites. On the existing example tree with arm lengths 1, 2 and 29 use the normalized state

    τ = 2⁻³³ (I + Σ_edges Zᵢ Zⱼ / 64).

Its smallest eigenvalue is at least 2⁻³⁴. Every edge pair has density (I+ZZ/64)/4 and every other pair I/4. This reconstructs the tree from pair spectra. Its unique branch vertex and unequal arms fix every site. All single sites have density I/2.

Write X*,Y*,Z* for the tensor powers of the three Pauli matrices over all 33 sites. They obey the Pauli relations (33 equals 1 modulo 4), and commute with τ. For any unit vector n set

    ρ±(n) = τ [ I ± D(n₁X* + n₂Y* + n₃Z*) ],   D = √335/36.

Positivity follows from commutation and D < 1. Every sign-dependent Pauli term has support on at least 31 sites. The states have trace one and all reductions on 30 or fewer sites agree with τ, across both signs and all orientations. Yet the global trace distance is D. The root fidelity is √(1−D²) = 31/36 because the pair commutes. Common logical rotations commute with τ and give unitary equivalence across orientations, preserving the entire joint pair of states up to that common rotation. No extra sites, time or interactions enter the compatibility argument.

Take A* = (I+Z*)/2 and P* = (I+hX*+cZ*)/2. Their contrasts have exactly the same ellipse formulas with D in place of d. The direction (0,4/5,3/5) is strictly interior even though all 33 roles and all their pair states are fixed. These are supplied global questions. They need not be accessible to an individual site. The control establishes coexistence, not a derivation of the questions from the tree.

## Boundaries of the conclusion

If the original token marginals are fixed identically across the signs, y is forced to zero. This does not imply maximality. If the complete triple is counted instead, its length is fixed in the restricted model. Neither observation implies an approach to the ellipse boundary. No claim is made about what a particular dynamical trajectory will visit. An explanation of saturation would have to derive a restriction excluding the third component, or impose another premise with that consequence.

## Reproduction

[Exact construction](boundary.py) · [Full-space replay](boundary_numeric.py). From the hypothesis folder with SymPy and NumPy run

    python -B R27/boundary.py
    OPENBLAS_NUM_THREADS=1 python -B R27/boundary_numeric.py

The exact script checks the writer witness, tree refinement, Pauli commutation and support using bit masks. It never allocates a 33-site matrix. The separate 27-dimensional replay tested 441 nearby encodings with maximum residual below 4.1 × 10⁻¹⁵. The open-set result follows analytically from the Jacobian and continuity.
