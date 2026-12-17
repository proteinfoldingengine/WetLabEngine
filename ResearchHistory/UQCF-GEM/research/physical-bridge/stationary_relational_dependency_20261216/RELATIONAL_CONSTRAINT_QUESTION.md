# Does a required distinction constrain another relationship?

UQCF-GEM · December 16, 2026 · Unnumbered exploratory check

The previous [distinguishability calculation](COHERENCE_DISTINGUISHABILITY.md) at [97da093](https://github.com/proteinfoldingengine/WetLabEngine/commit/97da093f18812a196a59a5db86ccdf65d2a93e05) is the starting point. No data about BC are to be inserted as a target in the derivation. This work initiates no numbered stage or workflow. Independent scientific review is pending.

## Reasoning before new runs

Do the same data that require a distinction further restrict a relationship we did not prescribe? Compatibility means one common positive density operator. It supplies no process, measurement, physical operation or temporal direction.

Analytic exploration before the new replay produced the following conjectures and proof outlines.

- The three one-body densities alone admit the product and every separately compatible pair. A sharp restriction on the joint possibilities should depend on how much of the required odd-sector coherence the state contains.
- At the minimum odd weight 1/28 attained in the existing example, AC should be supported on the span of 000's endpoint vector and the normalized vector proportional to twice 10 plus 01. The resulting two-dimensional support should fix the entire BC marginal given BA and conversely. Expect factors 1/2 for phase entries and 1/4 for excited populations and a trace distance estimate proportional to the square root of the excess. No global purity assumption is made. A product across B and AC should still be possible.
- With only the AB score and middle plane, the threshold 3/8 for compulsory odd cross coherence should coincide with the threshold for excluding an equally high BC score. When C is also aligned, the same threshold should exclude a zero BC score. A positive score need not imply actual correlation.

## Prospective checks

Rerun the prior script unchanged. Rebuild the projectors and spectra. Verify the support identity, count constraints and check the exact marginal laws using at least 64 complex mixed examples preserving all three one-site densities. Include two sharp correlation ratios, a product, a coherence sign change, missing alignment, small perturbations, and a failed converse away from the endpoint. Test both Bell score boundaries and both sides of the threshold. Test the consequence against alternatives with and without an imposed AB score. Check whether a unique BC state survives if AB is left free. Use seed 16122697 and tolerance 1e-10 with Python and NumPy. Record any failures and distinguish additional diagnostics. Stop after these checks, reporting analytic scope separately. An identity between density matrices supplies no physical mechanism.
