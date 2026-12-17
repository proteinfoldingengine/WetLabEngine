# Does preservation require a definite global constraint?

UQCF-GEM · December 16, 2026 (Arizona) · Exploratory mathematical follow-up to [CONNECTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/35f0e1f1421499f7c9d800dc0d678744020e68fa/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/CONNECTION.md)

## Question and scope

Keep the binary sites, diagonal singles and the 31 internal equalities on the disconnected 33-site path. Use ordinary quantum composition. No prescribed total sector, purity, interaction, clock, extra record or measurement. Test whether preserving every within-group relationship rules out the product. Then, separately, impose two alternative descriptions with identical complete group states and ask what their joint trace distance can force. A pair of descriptions is an extra condition. No assumption that the physical state has to realize the largest possible distance.

The existing [thread discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7792318008) addresses reversible changes from the product. Here the primary question concerns static compatibility.

## Prior knowledge and proposed checks

The parent scripts reproduced before this note. The following calculations were worked out analytically before the new numerical controls. These are exploratory checks on a research branch, outside the numbered stages. No claim of prospective discovery, external review or certification.

- The product has full rank on the allowed two-group support. Any common sharp observable must be constant there. Identity preserves the entire family, including the product.
- Write a and b for the group weights with a+b=1 and 0<a<b. For two alternatives the candidate maximum distance is 2√(ab). Equality should force exact total one and pure states with opposite relative phases. For every smaller distance both states can have full rank on the allowed support. Test the equal-weight exception.
- The largest distance for which one alternative can be the product is predicted to be ab+√(ab). The largest with two separable alternatives is predicted to be 4ab. Check their attaining examples and compare general complex completions. These thresholds test different properties.
- Reduction to any cross pair should retain a positive fraction of each nonzero joint difference. Check all 272 pairs, including a diagonal case attaining the proposed bound. Compare the reduced formula with direct traces on a smaller path.

Use Python 3.12.16, NumPy 2.3.5, seed 16122700 and absolute tolerance 1e-10. Test 256 pairs at each a in {1/50, 8/67, 2/7, 9/20, 1/2} using randomized full correlation tensors within the positive cone. Test a grid of mixtures including both endpoints, exact product and diagonal controls, and the balanced Bell-state exception. Stop on an unexpected failure and report any correction. Supporting calculations are finite arithmetic checks. The proofs must handle arbitrary admissible states.
