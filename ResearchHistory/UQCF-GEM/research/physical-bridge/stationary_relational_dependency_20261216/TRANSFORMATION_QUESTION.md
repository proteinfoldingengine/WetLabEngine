# Can forced coherence require a transformation?

December 16, 2026 · UQCF-GEM · Exploratory follow-up on the existing research branch

The parent of this check is [94c24e1](https://github.com/proteinfoldingengine/WetLabEngine/commit/94c24e1b0b25b346eb5f3b869a875eb193dd4608). Its [phase-reference audit](PHASE_REFERENCE_AUDIT.md) and replay are prior evidence. This is an unnumbered mathematical check. No Actions workflow or numbered retained stage is being opened. Independent scientific review remains pending.

## Question and known reasoning before the additional numerical tests

Keep the same two overlapping Bell projectors P and Q, unequal probabilities p and q, and h ≥ 2 initially empty directions at the middle system B. Conservation of global distinguishability is accepted. No process, clock, repetition, setting of a phase, or need to respond is assumed. Does the state have to transform?

The identity is already a counterexample. The prior audit established destructive cancellation in one exchange sector. Analytic work and discussion before these additional tests suggest the following stronger statements. Both exchange sectors have forced cancellation. The two projectors can only change the state by populating the empty middle subspace, within their own operator algebra. Symmetric operations outside that algebra can also act on the endpoints alone. Equalizing p and q by averaging over endpoint exchange should preserve the entire middle response of any fixed exchange-covariant channel. A product completion may fit the earlier qutrit marginals. A four-level example may force a unique entangled state even when only the two scores and the middle marginal are retained. These are pre-existing analytic predictions. The following checks concern reproduction and possible falsification.

## Prospective numerical scope

- Reproduce the pinned prior audit unchanged. Compare explicit basis contractions with spectral projectors reconstructed by diagonalizing P+Q and the exchange symmetry. Test local dimensions 3 through 6, all middle ranks 1 through d−2, complex rotations, positive mixed states, identity, and nontrivial phases. Compare actual projection probabilities with the two-sector formula and bounds. Test a non-symmetric operation and a two-outcome channel from P,Q. Check the same-population support bound with small noise.
- At d=3 compare both signs of (3|001⟩ ± |100⟩)/√10, the equal mixture and the fully product completion. Verify full overlapping marginals. Compare fixed reflection, common arbitrary null phase and independent null phases for an active swap. Check analytic endpoints and a quiet swap. Include h=1, equal-score, and exchange-average controls. An unequal-score-only response must survive comparison with the endpoint average to count as selective.
- At d=4 test (3|000⟩+2|110⟩+|011⟩)/√14, the maximum eigenspace of the compression of 8P+5Q to the stated B support, its marginal inverse, and the reflection response. Test identity as well. Use exact algebra for interval, uniqueness and universal claims.
- Reject invalid input density, inaccurate support, wrong phases and incompatible reported probabilities by explicit controls. Use deterministic fixed inputs or a fixed seed. Compare all residuals to 10^−10 and document failures if any. Stop after those controls, report limits separately and preserve the source and measured output. No native interaction can be inferred from an applied test gate.
