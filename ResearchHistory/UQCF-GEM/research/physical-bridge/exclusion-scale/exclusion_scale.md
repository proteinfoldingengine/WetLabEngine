# Collective exclusion sets an upper scale for a given pattern of differences

F16 / Q02–Q03 · Analytical deduction and exact controls · Independent review pending

Use [Section 4.7's score](../exclusion-tree/exclusion_tree.md) C = 1 − max Tr H for Hermitian H ≤ ρᵢ for all i. It uses the [state exclusion SDP](https://doi.org/10.1103/PhysRevA.89.022336). For any nonconstant finite family of finite-dimensional density operators, 0 < C ≤ 1. The maximum exists. Among feasible H with nonnegative trace, eigenvalues are bounded above by 1 and below by 1−d in dimension d, so this closed subset is compact.

## Exact scale interval

Consider all families σ in the same coordinates with σᵢ−σⱼ = λ(ρᵢ−ρⱼ), λ > 0. Equivalently σᵢ = λρᵢ + B for a common Hermitian B with trace 1−λ. Feasible common lower bounds correspond bijectively by H ↦ λH+B, so C(σ)=λC(ρ). Every trace distance scales by λ. Hence λ ≤ 1/C. For any maximizing H*, the states (ρᵢ−H*)/C are positive with trace one and attain λ=1/C. Correction, 20 December 2026. The maximizing matrix is unique in finite dimensions and need not be positive. See the [optimality proof](../shared-direction/shared_direction.md). This construction need not be a physical channel.

Every smaller positive scale is feasible by mixing the endpoint with the arithmetic mean of its distinct states. In particular for contraction alone one can mix the original family with its own mean, remaining in its convex hull. This choice is a witness, not a physical rule. It requires no additional state outside the hull. Positive scaling preserves all affine dependencies, contrast directions, ratios, and order of signed test differences. The normalized differences (ρᵢ−ρⱼ)/C are independent of scale. For identical inputs C=0 and the reciprocal formula does not apply.

Thus even this restrictive comparison has an attained upper endpoint and no positive lower endpoint. Exact proportionality is a control imposed to strengthen the counterexample. Removing correspondence cannot remove admissible examples. For C=1 the existing scale is maximal, but maximality need not persist.

## No mixed background required

For any finite family choose a unit vector v outside all state kernels, possible because a finite union of proper linear subspaces cannot cover a complex vector space. Let P=vv† and A=P+t(I−P) with t>0. Normalize AρᵢA by its trace. This is an existence argument using a freely chosen direction. There is no canonical choice asserted. Invertibility and positive normalization preserve distinctness, rank, all dimensions of support intersections and the subsets with linear dependencies. Individual coefficients can change. The normalized matrices approach P as t tends to zero, so every distance and by Section 4.7 also C tend to zero. This need not be a deterministic physical transformation.

In [the six-state case](../overlap-rigidity/overlap_rigidity.md) choose P the first coordinate projector. The normalizations are identical, so even the exact coefficients of every linear relation among the projectors survive. All original states are pure with C=1. Each new pure state is at trace distance r = sqrt(2t²/(1+2t²)) from P. The difference of two pure states has nonzero eigenvalues ±r when distinct, hence P−rI is a feasible lower bound and C ≤ 3r. At t=1/1000 all 15 distances are below 0.0025 and C is below 0.0043. No common nonzero positive operator lies below distinct pure projectors. This explains why allowing indefinite H matters.

## Exact pure case with constant ratios

Take the projectors onto (1,tωᵏ) for k=0,1,2 with ω a primitive cube root of unity. Set c=2t/(1+t²), t>0. The common bound H=diag(1,t²)/(1+t²)−cI/2 has trace 1−c and each residual has eigenvalues 0,c. Effects equal to two thirds of the projectors onto (1,−ωᵏ) sum to I and attain the same total error 1−c. Thus C=c and each distance is sqrt(3)c/2. The off-diagonal entries of every difference scale by c relative to t=1 and diagonal differences vanish. Even pure noncommuting states with C strictly greater than every pair distance admit arbitrarily weak collective and pairwise scores in the same proportion. The symmetric triple illustrates the result. The general proofs require no such symmetry.

Run python exclusion_scale.py with SymPy and assertions enabled. These are mathematical comparisons. They imply no initiation, evolution or universal statement about other measures of information. No priority claimed.
