# Does the residual prevent a participant's return?

Revision 27 · 17 December 2026 · Conditional mathematical result pending independent review

**No.** Under the unchanged balanced generator, a residual of 9440/42849 in local trace distance is followed by an exact return. For almost the entire two-coefficient family, a complete loss of local sign sensitivity actually implies that the system returns by twice that parameter. There is one exceptional coefficient ratio.

## Three questions

Use the [signed restoration model](RESTORATION.md). The token is the existing nine-level record. The pointer remains I/3 throughout. A token reset means the two signs give identical token densities. A token return means a given preparation has its original token density. Full recurrence restores both complete preparations. The pointer alone is always home and cannot tell when the others return.

The parameter s indexes solutions of one fixed generator H = aP − bA. No operation at s is part of the test. The identity U(2s) = U(s)² follows from that generator. It does not require a clock, restart or controller in the model. The supplied evolution parameter and the fixed generator remain assumptions.

## Balanced token

For a = b = 1 set r = √(23/24), θ = rs. At θ = π the two token states coincide but both differ from the start by 9440/42849 ≈ 0.22031 in trace distance. At 2π both preparations return exactly. The residual does not prevent the return.

For either sign separately the token density equals its starting density only at θ = 2πk. The [exact check](recurrence.py) writes the changes in the S and A probabilities as rational functions of t = tan(θ/2). Their numerator polynomials have greatest common divisor t. Their denominators have no real zeros. At the omitted half-turn the S shift is nonzero. Thus the token's state can identify the return within this family given its initial description. It cannot distinguish a first visit from a later visit. No internal comparison or single-shot recognition is claimed.

Write ε for the trace distance between the two token states at s. Their signed S probability gap is

    20 sin θ (24 − cos θ)/(81 r · 23).

Thus ε ≥ 20 |sin θ|/(81 r). At 2s the distance of either complete state from its start is at most the operator norm of U(2s)−I on the occupied span, namely 2|sin θ|. It is bounded above by min(1, 8.1 r ε). This stability bound is for the balanced case only.

## Complete classification of sign resets for nonzero a,b

On the three-sector coefficient space let K = a p − b A, where p is P in those coordinates. Let E = (p−A)²/(23/24) project onto the span of the intact direction and the A direction. Put J = 2K − (a−b)E and Ω² = (a−b)² + 4ab(23/24). Then J² = Ω²E. The propagator is

    U(s) = I−E + exp(−i(a−b)s/2)[cos(Ωs/2)E − i sin(Ωs/2) J/Ω].

Use u = 8/9, v = 1/24, w = 5/72. The token is scalar within each sector, so vanishing A and S gaps is necessary and sufficient. The A gap is 4avw sin(Ωs)/Ω. Every reset therefore has Ωs = kπ. Write q = (−i)^k exp(−i(a−b)s/2).

- Even k gives U = I−E + qE. The S gap is −4uw Im(q)/(u+w).
- Odd k gives U = I−E + qJ/Ω. The S gap is −4uw(a+b) Im(q)/[(u+w)Ω].

Unless a+b = 0, a full token reset forces q = ±1 in either branch. Then U² = I on the entire occupied space. A reset of A alone does not suffice. At a = 1, b = 2 and s = 2π/Ω, the A gap vanishes while the token distance is 0.22566 and the doubled full-state distance from the start is 0.58681.

## Exception and origin of inaccessibility

At a = 1, b = −1 the generator is P + A. Every odd k resets the sign locally. At the first such point s = π√6 the A population of both signs has risen by 2149/2592 and the token distance from its own start is about 0.88293. At 2s the complete preparation still has distance 0.10587 from its start.

The nonzero frequencies are 1 ± 1/√24, with irrational ratio. The [signed restoration theorem](RESTORATION.md) therefore excludes any positive exact full recurrence. The two token states cannot both return to their initial density simultaneously either. Odd k changes the A population and a nonzero even-k reset would require an impossible commensurability. The frequency ratio was fixed at preparation. It was not altered by the residual. Arbitrarily close returns remain possible by simultaneous phase approximation. This exception is not evidence of irreversible loss.

More generally U(s+τ) = U(s)U(τ). For a full state, unitary invariance makes the distance between visits separated by τ independent of s. Partial trace bounds every participant's distance by that full distance. A residual cannot remove pre-existing global periods or near-periods in this fixed, finite model. Whether an actual participant can recognize or exploit a return is a separate interaction question.

## Verification

Run from the hypothesis folder with SymPy, NumPy and SciPy.

    python -B R27/recurrence.py
    OPENBLAS_NUM_THREADS=1 python -B R27/recurrence_numeric.py

The first exploratory calculation omitted the odd branch. A failed population check at (16,−21) exposed that omission. The replay retains this case as a nontrivial odd reset. The [direct 27-dimensional replay](recurrence_numeric.py) covered 2,056 points across eight coefficient pairs plus targeted controls. Maximum absolute error was below 3.6 × 10⁻¹⁴. Neither the input family nor its dynamics was derived from information alone.
