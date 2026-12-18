# Can conservation select ΔP/ΔA?

Revision 27 · 17 December 2026 · Author derivation pending independent review

**Every real ratio is compatible.** Consistency imposes joint size limits. The ratio is undefined if the two token marginals must remain identical, since A acts on the token alone. In particular, the initial pair has ΔA = ΔP = 0. Extending those initial equalities to all candidates would prevent the proposed inference.

## Static question

Keep the [four-arm writer](../R25/four_arm.py), P and A fixed. Let x = ΔP and y = ΔA be plus-minus expectation differences for the α = 0 pair. Consider possible encodings of all four preparations with the same full Gram matrix, including the three input columns of each writer. Each example below is a common isometry on their span extended unitarily in the existing space. This preserves superpositions as well as the pair overlap 31/36. The maps certify compatibility. No map is asserted to occur, and no Hamiltonian, duration, order or selection rule enters the construction. The tests allow relationships to P and A to vary. Transforming the observables as well would only rename coordinates.

## A restrictive test with an exact answer

Use sector weights u = 8/9, v = 1/24, w = 5/72, r = √(1−v). The following orthogonal three-column isometries span the existing writer sectors.

    L = AV/√v
    F = (S+B)V/r
    N = [√(w/u)S − √(u/w)B]V/r

P is the projection onto √v L + rF. A selects L within the span. N is invisible to both. To make the counterexample stronger, leave N and the entire exterior unchanged. Allow only the same two-dimensional unitary on the L,F labels of each input column. This restricted test is sufficient to refute selection. Fixing N is an extra condition for the quantitative bound below.

In this frame the two starting vectors are

    z± = (√v, (u ± iw)/r, √(uw)(1 ∓ i)/r).

The active two-by-two block of z+ z+† − z− z−† is d times the Pauli Y matrix, with d = 2w√v/r = 5/(36√23). A unitary can orient it along any unit vector n. Neither projector sees its imaginary off-diagonal component. Hence

    y = d n_z
    x = d(c n_z + h n_x),     c = −11/12, h = √23/12.

The remaining n_y fills out the unit norm. Thus the following ellipse including its interior is necessary and sufficient in this restricted test.

    (x − c y)² + h² y² ≤ d² h².

For any finite k = x/y the sharp maximum is

    |y| ≤ d h / √[(k−c)²+h²].

It is strictly positive for every real k. At fixed y = 1/200 the exact script exhibits x = −1/200, 0 and +1/200 with precisely the same initial data. Even the denominator need not change to reverse the sign. A small rotation from the initial orientation suffices for any fixed ratio if both contrasts may be small. If |y| is independently required to be maximal within this test, x/y = −11/12. That extremality assumption is absent from the source. The ellipse centerline is not a preferred dynamical coefficient.

## Bounds when the restrictions are relaxed

Let D = √335/36 be the conserved trace distance of the pair. For real α,β, set M = αP+βA. For any common unitary encoding,

    |αx + βy| ≤ D [λmax(M) − λmin(M)].

Indeed the positive and negative parts of the state difference each have trace D. Each extreme can be attained simultaneously for the respective parts because each has rank three and the extremal eigenspaces have dimension at least three. This is a sharp bound in each direction. The candidate eigenvalues in the full 27-dimensional model are 0, β and

    (α+β ± √[(α−β)² + 4vαβ])/2.

Within the nine-dimensional writer span the standalone β is absent. For example, the maximum |x−y| is D(1+√(1−v)) in the full space and 2D√(1−v) in the writer span. The first numerical comparison exposed this distinction. The six additional A directions outside the writer span matter. Neither of these larger regions imposes the restricted ellipse.

For completeness, within the writer span with the same three-dimensional unitary on each copy, the directional bounds characterize the entire region. Compress a Hermitian difference with eigenvalues D,0,−D to L,F. The two expectation values can be computed using the convex set of two-dimensional Hermitian K satisfying −DI ≤ K ≤ DI and |Tr K| ≤ D. These conditions are necessary by compression and the remaining diagonal entry. For sufficiency, if K is definite, increase the absolute imaginary off-diagonal entry until one eigenvalue reaches zero. Both expectations are unchanged since the projectors are real. The trace constraint keeps the other eigenvalue within bounds. The resulting eigenvalues are m,−n with 0 ≤ m,n ≤ D. In its eigenbasis append the diagonal entry n−m and couple it to the first and second entries with squared magnitudes m(D²−m²)/(m+n) and n(D²−n²)/(m+n). The characteristic polynomial is λ(λ²−D²). For m=n=0 take one coupling D and the other zero. This gives a unitary copy of the initial difference, proving feasibility. Convexity and the sharp directional bounds then give the claimed characterization.

## What this settles

Within the [two-projector dynamical family](SELECTION.md), ΔP/ΔA can reveal b/a for a compatible evolved pair with nonzero denominator. Static consistency and global information preservation alone leave that ratio undetermined. The additional equation that made it constant was conservation of the chosen generator's expectation. The present result cannot establish a recurrence class or a physical selection law.

## Verification

[Exact witnesses and compression check](ratio.py) · [Full-space replay](ratio_numeric.py). Run from the hypothesis directory with SymPy and NumPy.

    python -B R27/ratio.py
    OPENBLAS_NUM_THREADS=1 python -B R27/ratio_numeric.py

The numerical replay checked 360 directions under each of three sets of restrictions, including the full Gram matrix of twelve input columns. Maximum residual across these checks was below 1.1 × 10⁻¹⁴. These are mathematical controls, with no claim of experimental confirmation.
