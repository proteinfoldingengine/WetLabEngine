# A forced weight in one sector bounds another distinction

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical result with exact checks

## Unchanged data from Section 4.19

For the [four-state example](../forced-imbalance/forced_imbalance.md), let X and Y be the two sets of Pauli vectors as tabulated there. Z and its two rank-two spectral subspaces are recovered by centering the square of any pair difference. A realization has diagonal principal blocks

((1+t)I + σ(xᵢ−a))/4 and ((1−t)I + σ(yᵢ−b))/4.

The common imbalance t is the expectation of Z. Positivity is possible exactly when Rₓ−1 ≤ t ≤ 1−Rᵧ, where R denotes a smallest enclosing radius. Principal blocks give necessity even with arbitrary coherence between them. Zero off-diagonal blocks suffice for existence. Equivalently Rₓ+Rᵧ ≤ 2. This is a static constraint due to positivity and unit trace.

Normalize the second principal block by its own trace (1−t)/2. Its trace distance for a pair i,j is ‖yᵢ−yⱼ‖/[2(1−t)], because the Pauli contrast has eigenvalues of opposite sign and equal magnitude. This normalization is a mathematical comparison on the derived subspace. No physical projection or access is assumed. The unnormalized contrasts remain fixed.

For the original numbers Rₓ ≈ 1.040676103 and Rᵧ ≈ 0.356651829, so every one of the six normalized distances has the same multiplier relative to the t=0 formula, between 1/(2−Rₓ) ≈ 1.042400802 and 1/Rᵧ ≈ 2.803854962. Zero imbalance is a counterfactual reference. This comparison constrains scale, leaving relative distance ratios unchanged. Since every proper subset of X admits radius below one, leaving out even one state removes the compulsory increase above the balanced reference.

## An exclusion of shape with five lengths fixed

Keep X unchanged. This second test varies the candidate geometry of Y using the same four labels and the same ambient dimension. It does not change any specified operator difference of X. It replaces the earlier Y data. No transition is asserted.

Write h=√(48/25), c=cos θ, 1/3 ≤ c ≤ 3/5. Take

- y₁=(4/5,0,0) and y₂=(−4/5,0,0).
- y₃=(0,h,0) and y₄=(0,hc,h√(1−c²)).

θ is the angle between the two vectors from the midpoint of edge 12 to points 3 and 4. Five edge lengths are 8/5. Edge 34 has squared length 96(1−c)/25. Every Y length stays below every X length, so all centered pair squares recover the same oriented Z throughout the test.

By symmetry the circumcenter lies along the unit bisector of y₃ and y₄, at distance z=(h²−16/25)/(2h cos(θ/2)) from the origin. Since 0<z<h cos(θ/2) it lies between the two edge midpoints, strictly inside the tetrahedron. Positive barycentric weights then certify the smallest ball by the weighted squared-distance identity. Thus

Rᵧ² = 16/25 + (32/75)/(1+c).

Substitution into the joint feasibility condition gives

c ≥ (32/75)/[(2−Rₓ)²−16/25] − 1 ≈ 0.522165914.

Hence the largest permissible angle in this test is 58.522350833 degrees, or equivalently a maximum length 1.354578492 for edge 34. Equality is feasible for positive semidefinite states. The number is specific to the input coordinates.

| c | Angle in degrees | Rᵧ² | Each triple at t=0 | Four together at some t |
|---|---:|---:|---|---|
| 3/5 | 53.130 | 68/75 | Yes | Yes |
| 1/2 | 60 | 208/225 | Yes | No |
| 1/3 | 70.529 | 24/25 | Yes | No |

At 60 degrees, Y permits at most t ≈ 0.03852 while X requires t ≥ 0.0406761. There is no common value. Every Y geometry here fits at its balanced allocation when considered separately. For every triple the centroid suffices in both sectors. Indeed the Y triangle side lengths are all 8/5 or two equal sides 8/5 with a base between √(192/125) and 8/5. The largest centroid distance is at most (2/3)√(64/25−48/125)<1. X passes the direct centroid checks. Thus this exclusion is genuinely collective. The positive witness at c=3/5 uses t=11/250 only after deriving the interval.

## Scope

The implication is reciprocal. Each radius limits the other. The test assumes a common four-state realization and existing contrast magnitudes. It supplies neither a time order, an interaction, a separate receiver, physical feedback, nor an event selecting a new configuration. If the strengths can shrink freely, both radii shrink and the obstruction disappears. The test demonstrates a conditional constraint on a remaining degree of freedom.

Run python cross_geometry.py with Python 3 and SymPy with assertions enabled. The thresholds are derived algebraically and sample cases checked by exact arithmetic. Run python cross_geometry_plot.py with NumPy and Matplotlib for the chart. No literature priority claimed.
