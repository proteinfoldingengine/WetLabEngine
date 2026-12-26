# Batch 91 · Which constraints make extra dimensions necessary?

Working recovery draft. Independent review pending.

**The original relationships alone require exactly d dimensions in this family.** The d mutually orthogonal basis states require at least d. The original d-dimensional realization already satisfies every additional pair test. No record, dynamics or clock is needed to realize it. Nothing about the static tests requires a new distinguishable consequence. Even at larger dimension a fixed auxiliary is possible.

[Batch 90](https://github.com/proteinfoldingengine/WetLabEngine/tree/9c22e24e7584d27ed58c23ebb79633defcef92c2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch90) found a different threshold when some auxiliary dependence is required. Here we ask how much of that conditional cost survives removal of constraints. No specific pair has to be distinguished on the auxiliary.

## Recovered controls

[2617 · Owner interface](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_record_followup/pair_role_source_trace/followup_action/ACTION_BRIDGE_REENTRY.md) compares different reports on a shared source history. It warns that a function of the common source cannot distinguish those extensions. [2000 · Common population](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/SHARED_EXCURSION.md) bounds the excursion along a required continuous path without deriving physical interpolation. We use those distinctions between a specified task and its occurrence. The graph calculation below is separate.

## Conditional theorem

Take a finite connected undirected graph on d vertices with a supplied boundary B of at least two vertices. At each interior vertex j set positive weights p(j,k) on its neighbors summing to one. Keep all basis pairs perfectly distinguishable on the primary. At every interior vertex also require perfect primary distinguishability of the orthogonal pair

    (|j⟩ + |wⱼ⟩)/√2  and  (|j⟩ − |wⱼ⟩)/√2,
    where |wⱼ⟩ = Σₖ √p(j,k) |k⟩.

Only those pairs are tested. On a uniform path these rays differ from Batch 90's rays, but their products of corresponding amplitudes impose the same linear relation up to scale. The proof below applies to both.

For each vertex j let Rⱼ be the boundary vertices reachable from j without first passing through another boundary vertex. A boundary vertex reaches itself only. For a nonempty proper subset C of B, let c(C) count the vertices whose Rⱼ meets both C and its complement in B. Define κ as the minimum of c(C).

**The smallest primary dimension permitting a nonconstant auxiliary output is d + κ.** This is a count of crossed sets with multiplicity. It concerns a common quantum channel, arbitrary finite auxiliary, exact pair tests, and a supplied demand for variation. Edge weights affect the witness but the threshold depends only on their positive support.

### Necessity

Dilate the channel, grouping any discarded space with the auxiliary. For each basis j its joint pure image has enlarged auxiliary density σⱼ. Orthogonal primary supports make all cross terms vanish on tracing out the primary. Thus even the enlarged auxiliary depends only on the input diagonal probabilities. A varying actual auxiliary requires some σⱼ to differ.

For each tested superposition pair, orthogonal primary supports again force the partial trace of the joint cross term to vanish. Expanding yields σⱼ = Σₖ p(j,k) σₖ. Conversely these equations with disjoint primary basis supports ensure the primary tests, because a vanishing partial trace of a cross term means the conditional primary vectors from the two images are mutually orthogonal.

The unique interior solution is a convex combination of boundary densities with strictly positive coefficients exactly on Rⱼ. To see this, use the weights as an auxiliary absorbing random walk purely to solve the linear equations. Finiteness, connectivity and positivity give a uniform positive probability of reaching B within d steps from any interior vertex. The remaining interior weight decays geometrically. The weight of a boundary vertex is positive exactly when an allowed path reaches it. No physical walk is assumed.

The boundary values must therefore vary. Group all boundary vertices with one identical density into C. A vertex reaching both sides then mixes at least two distinct densities and has rank at least two. Every other vertex has rank at least one. Schmidt ranks match across the joint pure images and primary supports are disjoint, giving the lower bound d + c(C) ≥ d + κ.

### Attainment

For a minimizing C, let tⱼ be its harmonic weight with boundary values one on C and zero elsewhere. Send basis j to

    √(1−tⱼ) |aⱼ⟩|0⟩ + √tⱼ |bⱼ⟩|1⟩.

Use distinct orthonormal primary labels for every nonzero term. The auxiliary diagonals satisfy all equations, and precisely κ vertices require two labels. Boundary inputs on opposite sides give perfectly distinct records. Identity with a constant record remains possible in the very same dimension.

## Removing path tests

Keep endpoints 0 and d−1 as boundary and turn every omitted interior comparison into another boundary point. Each interval between consecutive boundary points contributes its interior count precisely when its endpoint colors differ. A nonconstant coloring must change at least once and can change just at a shortest gap. Thus κ equals the smallest number of interior points in any gap.

For d = 8 the full chain costs 14 primary dimensions. Removing only comparison 3 lowers the threshold to 10. Removing only comparison 1 lowers it to 8. If instead the physical question fixes the original endpoints as the required distinct pair, this path formula still holds because a single color change distinguishes them.

## Checks and limits

Run `python3 check.py` with assertions enabled. The exact replay compares 13,458 binary splits across 4,486 connected graph and boundary instances (3–5 vertices, three boundary vertices including 0, uniform neighbor weights) against rational linear solves. It also checks 2,046 path masks for d from 3 through 12. The arbitrary-weight quantum statement relies on the proof. No claim of priority, autonomous initiation, approximate robustness or physical dimension growth.
