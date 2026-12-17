# Does a distinct coherent relationship require a minimum difference?

UQCF-GEM · December 16, 2026 (Arizona) · Unnumbered exploratory follow-up to [PRESERVATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/17160b03033a338d2514d3830bb7d3c29e50a033/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/PRESERVATION.md)

## Scope and prior reasoning

Keep the 33-site cut, both group states and all internal equalities. No prescribed global purity, precise total number, dynamics, trigger, participant or readout. The primary question concerns the trace distance between two possible joint descriptions that agree in each group. Separate this from distance to the independent state. Distinguish three meanings of a difference. The density matrices may differ, their sets of possible joint directions may differ, or their sets of possible directions on some original pair of sites may differ. Only the first follows from being distinct density matrices.

These predictions are analytical and were known before the new numerical checks. This work builds on the [agent thread's excluded-line construction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7792889910). It is outside the numbered stages. No prospective discovery, independent certification or experimental test is claimed.

- Perturb just the exchange element at the product diagonal. Arbitrarily close, full-rank states with different coherence magnitudes and spectra should be possible. Also check entangled pairs, including a separable-to-entangled boundary.
- Singularity of the joint state should require a trace distance from the fixed product of at least 2(ab)²/(a²+b²). This is also expected to be the unrestricted infimum for entanglement. With number symmetry the entanglement infimum should be ab. These constraints are optional.
- Rank-three states can have different forbidden directions in both directions while remaining arbitrarily close. Check that all physical cross pairs can then retain full support.
- If each alternative forbids a two-site direction possible in the other, possibly on different pairs, both should have sharp total one, pure joint states and distinct relative phases in a common convention. The distance between them should still have infimum zero. Check common and independent rephasings, one-way exclusion, a change of the inherited mean and admixture of the product.

## Planned controls

Replay the parent. Use Python 3.12.16, NumPy 2.3.5, seed 16122701 and absolute tolerance 1e-10 for numerical identities. Use rational arithmetic for small-separation limits and exact support identities. Check every cross pair of the 16 by 17 cut, including full-rank reductions of singular global states, the local forbidden direction and the one-way control. Compare the reduced representation with direct partial traces on five sites. Include general complex perturbations with both partial traces zero. Use proofs for zero versus nonzero claims and keep numerical tolerances separate from physical conditions. Record any failed check and correction. No large-site density matrix is needed.
