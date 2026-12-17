# Can the forced overlap supply the next condition?

UQCF-GEM · December 16, 2026 · Unnumbered exploratory analysis

The scientific parent is [a4e8de8](https://github.com/proteinfoldingengine/WetLabEngine/commit/a4e8de898b9ce68c0c3d83dc9748f47848f58394). Keep the three original marginal densities, Bell convention, and AC odd weight from [the parent](RELATIONAL_CONSTRAINT.md). Count a further restriction as forced only if it holds for every compatible joint density. Distinguish passing on the inferred BC data alone from retaining the entire earlier premise set. No repeated channel, new carrier, minimization rule, interaction or time is assumed. This is exploratory and initiates no numbered stage or workflow.

## Analytic expectations already known before replay

- The support-only bound places the second score below the 3/8 threshold. With all singles fixed, 2/7 should still be the local BC maximum. A product extension and pure phase controls should show exactly how much freedom survives even with that full pair density.
- Exchanging the names of B levels gives a weighted one-excitation reference with weights 2,3,1. Equality of normalized lowering vectors should make any two extremal edges force the third. The coefficients 2/3 and 1/2 compose to 1/3. No assumption of a physical operation is warranted.
- A bound using angles between lowering vectors should constrain the AC odd weight away from equality. Test also the range of an optional AC Bell score, clearly separating that diagnostic from the inherited AC condition.
- Saturated paths in a larger mathematical control should force closure within a component and admit product completions between components. The original three sites may already exhaust the available unit of excitation expectation. Test extension by an independent factor without changing the original state.

## Prospective checks

Replay both parent scripts. Use Python and NumPy, deterministic seed 16122698, absolute tolerance 1e-10. Check the reference, all three two-edge support intersections, each isolated saturated pair, phase controls, the exact BC-only joint constraint, and complex mixed states. Test the sharp angular bound on a phase grid and against at least 128 mixed states. Check the optional AC Bell diagnostic and both endpoints. Test paths beyond three levels and remove an internal edge. Compare transitive closure to independently constructed compatible densities or their analytic reductions, including disconnected controls. Stop after these tests. Preserve failures and qualify any follow-up diagnostic. Separate mathematical necessity from numerical evidence, and static compatibility from physical initiation.
