# Exact threshold for a family of overlapping constraints

Let d ≥ 3. Use d basis states numbered 0 through d−1. Test all basis pairs. Also test, for each consecutive triple j−1,j,j+1, the two normalized vectors proportional to (1,1,1) and (1,−2,1) supported on that triple. Require the primary output to retain all these trace distances exactly. The tested pairs are all orthogonal. No condition is imposed on the other pairs. Allow a common finite-dimensional channel into a primary and an auxiliary record.

**The least primary dimension allowing any input dependence in the auxiliary is 2d−2. At this same dimension the auxiliary can distinguish the endpoints perfectly.** The maximum auxiliary endpoint distance therefore jumps from zero to one. Below dimension d the primary tests are infeasible.

## Lower bound

Dilate to an isometry V, grouping discarded degrees of freedom with the auxiliary. Write σⱼ for the enlarged auxiliary marginal of V|j⟩. The primary supports for different basis states are mutually orthogonal, so their auxiliary cross terms vanish on tracing out the primary. The entire enlarged auxiliary channel therefore outputs mixtures of σⱼ with the input diagonal probabilities as weights.

For each additional pair the primary supports are again orthogonal. Tracing out the primary in the outer product of its two joint images gives zero. The off-diagonal terms already vanish. What remains is σⱼ₋₁ − 2σⱼ + σⱼ₊₁ = 0. Each σⱼ interpolates linearly between the endpoints.

A varying record requires distinct endpoints. Every interior marginal is then a strict mixture of two distinct density matrices, with rank at least two. Each endpoint has rank at least one. For each pure joint image its primary rank equals its enlarged auxiliary rank by Schmidt decomposition. The primary supports are disjoint, so adding these ranks gives at least 2 + 2(d−2) dimensions. The argument includes arbitrarily small nonzero record dependence.

## Attainment and control

Set tⱼ = j/(d−1). Send basis j to

    √(1−tⱼ) |aⱼ⟩|0⟩ + √tⱼ |bⱼ⟩|1⟩

with mutually orthonormal primary labels for every nonzero term. This uses exactly 2d−2 dimensions. The two record branches give zero conditional inner products for each tested triple because both weight sequences are affine. Different branches use orthogonal primary labels. All required distances survive and the record reads the endpoint perfectly.

At the same dimension an unchanged embedding with a fixed record also succeeds. Capacity is optional. This is an exact family-specific bound, with no claim of robustness to error, no assigned dynamics and no autonomous writing of the record.

Run `python3 family.py` for the rational weights, cross terms and non-affine controls.
