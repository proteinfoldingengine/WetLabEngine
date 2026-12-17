# When is a static dependency a physical restriction?

UQCF-GEM · December 16, 2026 (Arizona) · Unnumbered exploratory analysis

[Local parent](https://github.com/proteinfoldingengine/WetLabEngine/blob/95cfd46182c3578d28f3a440a2dfacb61c27a309/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/MINIMUM.md) · [Joint constraints on the parallel branch](https://github.com/proteinfoldingengine/WetLabEngine/blob/e28ba1cde55cf2fccd1497e54e7d2a3da8b0d585/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/joint/PROOF.md)

## Question

Can two conditions jointly require a physical property, and does retaining that property by itself constrain other relationships? Test this on states of the same 33 sites. Separate three issues.

1. A statement true of every compatible state after specifying the physical factors.
2. What other statements survive if we keep that conclusion but forget some of its premises.
3. Whether any participant must acquire a distinction or a new event must occur.

No evolution, time, apparatus or control operation is assumed. Partial traces describe subsystems of one state. Keep the inherited site weights and group support. The particular values p = 0.238 and Z = 0.050 are the previous example, supplied for the test. They are not derived from the 31 internal equalities.

## Prior reasoning disclosed before the new computational checks

The following deductions are analytical predictions. The group-level entanglement threshold and computational studies on the parallel branch already exist. This is exploratory work outside the numbered stages, without a claim of externally preregistered discovery, independent review or physical certification.

- Logical group entanglement should be equivalent to genuine multipartite entanglement on the two groups' occupied site support. For fractions g and k of the retained group weights the exact criterion for mandatory entanglement should be Z² > (b−gd)(a−kd), d=p/2.
- At the previous example this should hold on precisely the subsets containing all 17 right sites and at least one left site. All 272 individual cross pairs should be separable for every allowed completion. Check the strict positive margins and the simultaneous counterexample for all omitted right sites.
- Forget the values after retaining the conclusion of group entanglement. The full-state result should survive, while an alternative at the same p and a smaller Z should permit separability on every proper subset meeting both groups. Either numerical condition alone should permit a separable group completion.
- Separately, test a conditional extension question. For one left logical factor and hypothetical distinct right partners, simultaneous repetition of those two numbers should be possible with 42 partners and impossible with 43. Use a three-sector symmetric witness for the lower bound, and an upper bound independent of symmetry. These partners are a mathematical test of compatibility, never presumed present on the 33 sites.

## Checks

Replay the two pinned parents. Use Python 3.12.16 and NumPy 2.3.5. Check subsets with exact rational arithmetic by enumerating the two sets of subset sums separately and using monotonicity to count compatible pairs. Use rational bounds for all completions, the numerical example, the weaker controls and the extension witness. Compare explicit small-site partial traces with the formula, vary complex phases and unconstrained entries, and test the sector formulas on small explicit registers. Seed 16122702, absolute tolerance 1e-10 for numerical identities. Publish corrections for unexpected failures. A finite sample does not prove a universal claim.
