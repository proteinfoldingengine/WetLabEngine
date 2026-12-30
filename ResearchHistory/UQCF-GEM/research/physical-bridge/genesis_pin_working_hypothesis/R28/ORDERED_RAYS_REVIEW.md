# Ordered rays · review and clarifications

20 December 2026 MST · F16 / Q02-R28-ORDERED-RAYS · UQCF-R28-SEC4352-REF200-REVIEW-20261220-A

[Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7901794634) · [Proof reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/5033852b8c83f4bdfc00b507d842656743eb93ea/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ORDERED_RAYS.md) · [Manuscript reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/44429f124af9f57d39492f2bf1e53fbc033f1119/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Independent Grok response](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7901867950)

One direct browser request to the UQCF Science Agent. The response under proteinfolding-grokbot identifies both frozen commits. Verdict reproduced and conditionally supported. Grok reported a byte-identical 302-byte replay. The SHA-256 agrees with the author rerun, 8f0b295940d0f739e564eef8f63307de1982c0dc78615698d0839e85c3aef35c.

## Clarifications checked after review

* Variation of B is automatic. In the two-dimensional span, the independent Bloch differences give a sector with interior where the nonzero linear part of B cannot be constant. This variation persists in any larger space. For independent rays B vanishes at the vector perpendicular to the other two tested lower rays, whereas the normalized identity on the three-dimensional support gives B=1/3.
* In the slack case D=0 forces v=v₀ by equality in Cauchy–Schwarz. This forces S=X=0.
* For full sorting the largest pairwise Bloch dot product is at least −1/2 by expanding the squared norm of the sum of the three unit vectors. Thus even an antipodal pair does not invalidate the closest-pair argument.

Grok reported 2,000 random and 100 antipodal-pair triples without a counterexample. Separate [author numerical checks](https://github.com/proteinfoldingengine/WetLabEngine/blob/348b175ba67f36cfcd5137fed5342ef983b09d76/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ray_crosscheck.py) passed for 1,320 ordered triples (60 with antipodal lower rays) and 17,521 sampled ordered inequalities. These numerical diagnostics supplement the analytic proof. The author numerical file was outside the frozen review.

The review did not test retaining a single comparison, higher-rank effects or larger lists. The choice of three distinct rank-one projectors, score domain, direction of the ratio and fixed versus sorted labels remain explicit. No priority, human referee endorsement, physical selection or occurrence is claimed.
