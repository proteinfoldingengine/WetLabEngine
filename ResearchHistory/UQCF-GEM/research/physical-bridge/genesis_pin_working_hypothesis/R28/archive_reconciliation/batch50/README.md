# Does a local imbalance require a distant response?

[Independent review](GROK_REVIEW.md) · [Four regenerated displays](replay.md) · [Decisions by source](review-status.json) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7980257342)

**Historical recovery 50.** Balance permits a correction on one edge and another on 85 of the 98 edges. The distant response in the original experiment depends on how a solution is selected. A finite grid, a given imbalance and a rule for comparing responses are supplied throughout.

[Eight pinned texts](sources.json) · [Screening](status.json) · [Grouped independent challenge](challenge.md)

## What the archive shows

- [Original calculations and displays](replay.md) · Rows 3231, 3233, 3235 and 3237. All 116 local tests passed in three runs. The one-edge solution is a counterexample to forced spreading. Full rank identifies a current once a consistent target is given. It does not supply the target.
- [Symmetry and source identity](symmetry.md) · Rows 3237–3240. Three independent linear corrections respect every supplied symmetry when the input is the coarse imbalance. Ten are available for differences between microscopic descriptions sharing an imbalance. The domains differ. Neither count determines a physical law.
- [Continuation record, 3229](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/docs/CONTINUATION_SCOPE.md) · The original missing-model and missing-view logs were unavailable. Later failure controls were reconstructions. [Batch 49](../batch49/history49.md) replayed 30 local v15.24 tests. The historical reference to another 406 inherited checks is outside that replay. Keep the chronology as context.

## What was calculated during recovery

**[Three readings and a hidden alternative](rings.md).** On the 7 × 7 grid two linear, symmetry-respecting response rules can agree on all 18 nearby face circulations through radius two. One more step reaches a third independent constraint. Three specified readings then suffice to determine the complete rule, under the stated assumptions. The new comparison identifies information needed to choose a response. It leaves the origin of that information open.

**[Moving the counting cut](cuts.md).** Parallel cuts agree on closed currents. For a source with endpoints, keeping the same numeric zero as the cut moves can change the selected current. Changing the target with the cut restores the original answer. A translation-equivariant additive rule that has zero circulation everywhere must give the gradient solution. Zero circulation is an added restriction.

## Scope and chronology

This reconstruction uses the v15.25–31 definitions. We compared the later v15.32–43 overview texts before separating these calculations from the old results. [v15.33](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.33-sector-weight-constraint-audit/README.md) concerns weights on the cycle input. [v15.39](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.39-higher-incidence-source-axioms/README.md) supplies a parent-face source and a response equation. Its conditional long-range result therefore asks a different question. This comparison gives no new screening credit for these later texts, no priority claim and no physical derivation of gravity.

Run `python -B rings.py`, `python -B cuts.py` and `python -B symmetry.py` and compare with their matching JSON outputs. The cut calculation uses SymPy. [Original model instructions](replay.md) are separate. To test the regenerated controls with a simulated DOM, place the four exported HTML files and [controls.cjs](controls.cjs) together and run `node controls.cjs`.
