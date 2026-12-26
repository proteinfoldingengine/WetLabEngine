# The response-radius bound for a selective two-basis benchmark

**F16/Q02-R28-RECEIVER-RESPONSE-RADIUS · Conditional finite-quantum theorem.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/1170517544cca540dba129b2f82e9dc8fb2715db) · [Complementary-output predecessor](https://github.com/proteinfoldingengine/WetLabEngine/commit/240682db6a68d69aa8ced0837300fdbd288e090d).

## Premises and result

Use the two antipodal pairs of orthogonal input axes of a qubit. There is no separate preparation label. Use the same trace-nonincreasing measure-and-prepare success branch for all four preparations, with positive acceptance for each. Fix two binary effects E_i on one finite-dimensional output, with score observable B_i=2E_i−I. A plus probe is scored with E_i and its minus partner with I−E_i. Give every normalized conditional score weight 1/4. Define

    H = { (Tr σ B_1, Tr σ B_2) : σ is a receiver density operator },
    r = min_c max_h∈H ||h−c||_2.

Then the maximum balanced classical score is exactly 1/2+r/4. The axes on the output need not be complementary, sharp, or qubit observables. A common trace-preserving measure-and-prepare channel attains it using at most three prepared output states. Equality of acceptance probabilities is unnecessary for the upper bound.

## Bound

Take input axes real and use the input-marginal filter of the pinned predecessor. Write the normalized filtered Choi state as a separable mixture with weights p_k, input Bloch vectors u_k and output states σ_k. The filter gives maximally mixed input marginal, so Σ p_k u_k=0. Let V be the real three-by-two contraction with columns half the difference of the filtered plus/minus input Bloch vectors. The predecessor proves VᵀV≤I using only orthogonality of the two input axes and the input marginal; it places no condition on the output observables. If the Choi input marginal has rank one then the conditional output is fixed and the mean is 1/2. Otherwise let h_k be the point of H associated with σ_k. Expanding each binary probability, the constant terms sum to 2 and the pair differences give

    4 F = 2 + Σ p_k u_k·V h_k
        = 2 + Σ p_k u_k·V(h_k−c)
        ≤ 2 + max_h∈H ||h−c||_2.

This holds for every center c, including shifts of both calibrated offsets by constants.

## Attainment and a strict three-response example

The compact set H has a minimal enclosing disk. Its center lies in the convex hull of its boundary contact points: otherwise a strict separating direction allows a small shift of the center toward the contact set, shrinking the radius by compactness. By the planar convex-hull theorem there are at most three contact points h_k and convex weights p_k with Σ p_k h_k=c. If r>0 choose the input Bloch vectors u_k along (h_k−c)/r in the input plane. The qubit POVM M_k=p_k(I+u_k·σ) is positive and sums to I. Preparing any output state that realizes h_k yields the stated equality with unit acceptance. If r=0, a fixed output suffices. This is a constructed attaining device.

For a commuting three-level example take diagonal B_1=(-3/5,3/5,0) and B_2=(0,0,4/5). H is the triangle of the three diagonal tuples. Its enclosing center is (0,7/40), radius 5/8, and contact weights (25/64,25/64,7/32). The optimal score is 21/32. Any branch preparing only two distinct states uses a segment in H whose disk radius is at most half the triangle diameter, 3/5. This confines even unequal-acceptance two-preparation branches to 13/20, giving a strict gap of 1/160. The bound on diameter follows from convexity over pairs of triangle points and the three edge lengths 1,1,6/5. The two-state ceiling is attained by the two base vertices at equal weight.

## Controls and boundaries

The complementary qubit analyzers of the previous result give a unit disk, radius one and 3/4. Identical sharp qubit readouts give a diagonal line segment, radius √2 and (1+1/√2)/2. Identical constant response effects give radius zero. Shifting responses by valid calibration offsets changes the disk center and leaves radius invariant. Supplying a classical label allows state replacement to score one with complementary qubit analyzers. The controls use finite algebra and exact fractions only. The independent verifier constructs the triangle channel at unit success and computes every correct probability directly from its POVM weights and detector responses.

A calibrated set that contains H gives a conservative upper bound via its enclosing radius. A bound on the difference between just two output states does not replace calibration of the entire response set, as the acute triangle demonstrates. This result does not establish that either readout is physically available without calibration, that a historical optical device satisfied the input-sector assumptions, that its transformation occurred intrinsically, or that its global information was preserved. Identity remains a null for onset. Strongest falsifier: one matched selective measure-and-prepare branch exceeding the enclosing-radius bound for its actual fixed receiver effects under the supplied input premises.

The trace-preserving two-basis comparison was studied by [Namiki and Tokunaga](https://doi.org/10.1103/PhysRevA.85.010305); [Namiki's later work](https://arxiv.org/abs/1503.07109) treats more general trace-nonincreasing entanglement-breaking conditions. The minimal-ball contact property is standard [convex geometry](https://people.inf.ethz.ch/gaertner/subdir/texts/own_work/mb.pdf). The present claim uses the per-preparation normalized score and the specified two-input-axis domain, with no priority claim.
