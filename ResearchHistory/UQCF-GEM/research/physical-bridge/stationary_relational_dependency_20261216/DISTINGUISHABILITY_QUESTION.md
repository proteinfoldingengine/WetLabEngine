# Must a coherent relation be distinguishable from incompatible alternatives?

UQCF-GEM · December 16, 2026 · Exploratory mathematical follow-up

The [prior report](COHERENCE_MAINTENANCE.md) at [346b981](https://github.com/proteinfoldingengine/WetLabEngine/commit/346b9813d3d7b9ca3d351c069d8579a490432df1) and the earlier [phase audit](PHASE_REFERENCE_AUDIT.md) supply the example and the odd-sector coherence. This is an unnumbered investigation. No workflow or numbered stage is being opened. Independent scientific review remains pending.

## Scope before numerical replay

The reasoning and proposed analytic values below preceded these new checks. Distinguish any violation of the data from the absence of a required coherence, and both from orthogonality. Consider only alternative states, with no physical exercise of a test, disturbance, trigger, selection, or clock.

For the four-level example the three one-site states may force the odd-sector coherence even if we discard both Bell scores. We expect an exact minimum odd weight 1/28 on the aligned supports. If the middle support is retained we expect an exact minimum maximum endpoint distance 3/28 to configurations missing that coherence. Individual phase changes may violate the data arbitrarily little while keeping all one-site states. Global orthogonality may force a one-site change of at least 2/21. We also have analytic candidates for distances to alternatives without the odd cross term, with unrestricted, exchange-invariant and two-projector-only mathematical access. These are exploratory predictions and delimit the tests below.

## Checks

- Reproduce the pinned maintenance replay. Rebuild the projectors directly, check the compressed odd plane and exact endpoints, and compare at least 64 phase choices and mixtures. Check the three pair distances against the full distance. Include an example of complete dephasing.
- Test the endpoint exclusion bound with the middle support fixed, competitors at equality, missing each single marginal, misaligned supports and small leakage. Test the orthogonal bound on vectors and mixtures, a saturating state and the maximum hidden phase reversal.
- Compare primal distances with analytic witness bounds for the loss of the required odd-sector coherence. Check symmetry and algebraic blindness with matched alternatives. Include the stronger removal of the entire active to inactive cross block as a distinct control. Preserve any corrections, report extra explorations separately and distinguish hypotheses from physical events.
- Use NumPy, seed 16122696 and absolute tolerance 1e-10. Stop after the listed checks and report mathematical conclusions from proofs. Numerical agreement cannot establish native access or a physical consequence.
