# Every proper subfamily permits balance, yet the whole family excludes it

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical result and exact controls · Independent review pending

## What is supplied

A static set of operator differences on its four-dimensional support fixes the strengths and which differences share endpoints. No increase from an initial scale, marginal imbalance, optimization law, interaction or clock is assumed. The two older examples in [Section 4.18](../shared-direction/shared_direction.md) still admit zero. This is a different family. It tests existence, not a universal requirement.

For vectors xᵢ,yᵢ in real three-space let σ(x) be the Pauli matrix in direction x with eigenvalues ±‖x‖. Define Dᵢ=diag(σ(xᵢ),σ(yᵢ))/4 and use only the differences Dᵢ−Dⱼ as data. The displayed Dᵢ are traceless representatives, not input density matrices. In units of 1/1000 take

| i | xᵢ | yᵢ |
|---|---|---|
|1|(601,600,600)|(110,170,260)|
|2|(600,−602,−600)|(120,−180,−270)|
|3|(−600,600,−603)|(−130,190,−280)|
|4|(−604,−600,600)|(−140,−200,290)|

For each pair, squaring its contrast and subtracting one quarter of the trace of that square times identity gives Z=diag(I₂,−I₂) times (‖xᵢ−xⱼ‖²−‖yᵢ−yⱼ‖²)/32, strictly positive as a coefficient. Thus the same oriented operator is recoverable from every contrast. The replay also certifies that the difference of the two Gram matrices of three anchored edges is positive definite. Consequently every nonzero real linear combination of the contrasts has the same property. No choice of a particular pair or external orientation is needed.

## Exact compatibility criterion

All density matrices realizing the differences have form ρᵢ=Dᵢ+H for one Hermitian H with trace one. Let t=Tr(Zρᵢ), independent of i. The principal blocks of 4H have the general form (1+t)I₂−σ(a) and (1−t)I₂−σ(b). Positivity implies

‖xᵢ−a‖ ≤ 1+t and ‖yᵢ−b‖ ≤ 1−t for every i.

Whenever such centers exist, setting the off-diagonal block to zero suffices. Allowing arbitrary off-diagonal coherence cannot enlarge the feasible set. If Rₓ,Rᵧ are the radii of the smallest enclosing balls of the two point sets, the exact condition is

Rₓ−1 ≤ t ≤ 1−Rᵧ.

This is a feasibility calculation. It does not ask the states to maximize or minimize a quantity. The first block must be large enough to fit all its points around the same center. Separate centers for different subsets can be incompatible even though all their individual t intervals contain zero.

## Verification in two ways

The rational replay solves for circumcenters in each subset's affine hull and checks strictly positive barycentric weights. These certify smallest radii, since the weighted mean squared distance to any other center increases by the squared displacement. Every pair and triple has both radii below one. The largest first-block triple radius is 0.981431041. The full radii are 1.040676103 and 0.356651829, so the feasible interval is approximately [0.040676103, 0.643348171]. The replay checks strictly positive density matrices at t=1/10. That number is just a witness after the deduction.

A separate proof avoids radius optimization entirely. The average of the four squared first-block distances to any center a is

‖a−mean(x)‖² + 8664049/8000000 > 1.

Thus no single center works at balance. For each triple, the two ordinary centroids give strict feasible inequalities at zero. In particular any two of the three contrasts from state 1 to states 2,3,4 allow zero with a common anchor. All three together exclude it. All proper subsets here refer to state subsets or subsets of those three generating contrasts. Removing one redundant edge of the complete graph does not remove its implied difference.

No exact tetrahedral symmetry is needed. All six first-block distances differ. The strict inequalities survive sufficiently small perturbations within this block family. Four states are sufficient to witness any such one-sided obstruction in this model. A smallest enclosing ball in three dimensions is supported by at most four points, as in the [minimum sphere reference](https://doc.cgal.org/latest/Bounding_volumes/classCGAL_1_1Min__sphere__d.html). The example attains that bound. No general bound for arbitrary quantum families is asserted.

## Limits

The forced t is identical for all four states. It is an imbalance of sector weights, not a record of which state is present. The first sector carries at least (1+t)/2 ≈ 0.520338 at the lower endpoint. The family is already consistent at that imbalance. No motion from a balanced state is inferred.

If only relative shape is fixed, I₄/4+Dᵢ/2 realizes the same pattern at half strength with t=0, checked exactly. More generally, any finite set of traceless Dᵢ with Tr(ZDᵢ)=0 for traceless Z permits balanced I/d+εDᵢ at sufficiently small positive ε. Thus full strength data matter. The construction neither forces expansion nor establishes a physical cause of participation.

Run python forced_imbalance.py with Python 3, SymPy and assertions enabled. Compare stdout with forced_imbalance.txt. Numerical values in the text are rounded. No priority claim.
