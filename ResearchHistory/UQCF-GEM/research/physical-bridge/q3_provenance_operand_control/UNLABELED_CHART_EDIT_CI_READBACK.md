# Original-q3 unordered chart-edit and grade-custody independence: exact GitHub CI readback

**Date:** 2026-12-06 America/Phoenix. **Scientific PR:** [#230](https://github.com/proteinfoldingengine/WetLabEngine/pull/230) DRAFT/UNMERGED.

**Source-pinned successful workflow:** [GitHub Actions run 47679620684](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47679620684), head `bd1003822ca6541fbebd4a93d4f41375bb038f70`, job 146177372241, first attempt **SUCCESS**. All original v16.53 q3 worker/verifier, previous P1 source-grade tests, new 89-primitive index-free edit census, full 576 row-order variants, historical W1/W2 checker and original P1 grade-reader checks **PASS**. The original worker and v16.25/v16.23 P1 engines were not modified.

## Registered hypotheses and actual outcomes

The [prospective contract](UNLABELED_CHART_EDIT_CONTRACT.md) was committed before the new [test implementation](unlabeled_chart_edit_verify.py). The exact A18→19 table pair is `[539,551,673,881]` → `[539,551,673,865]`. Dropping role-row index/order, the sole signed multiset difference recovers `old_support=881,new_support=865,deleted_site=4`. The chosen source leaves6,8 remain in both nested masks.

**Original complete actual stock paths** (checked by independent original verifier and original q3 replay; no new wrapper action):
- A: **31 primitive edits**, 15 gains, 16 losses, 1 frame containing duplicate support types;
- B: **26 primitive edits**, 13 gains, 13 losses, 1 duplicate-type frame;
- owner-preserving N: **32 primitive edits**, 16 gains, 16 losses, 1 duplicate-type frame.
- Total original steps examined: **89**. All 89 have exactly one signed old/new support-type pair determinable from `Counter(unordered_before)-Counter(unordered_after)`, regardless of original worker's numerical role identity.
- At A18→19, **24×24=576** independent presentations of the *previous and next four support rows* recover the same old/new support values. These re-presentations are observer diagnostics, **not** additional stock trajectories or physically generated order.

**P1 grade countermodel:** At A18, supply strictly positive common ambient grade `G=(10,...,10)`; from A19 forward use `G' = G+(e6-e5)+2(e8-e5)`. Both have the exact same total, every site positive. The unchanged PR #228 [W1/W2 custody-gap checker](https://github.com/proteinfoldingengine/WetLabEngine/blob/6a80f96a2341a367358bb36ef7aac00049b57184/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/p1_q3_original_amount_custody_gap.py) accepts the full actual q3 A path with the jump; the original v16.23 joint P1 reader accepts and reconstructs the positive ambient source separately on both current frame covers. Yet inherited v16.25 `push_between` on the uniquely detected 881→865 nested views would preserve source-leaf coordinates **10,10**, while the G' after-grade at leaf6/8 is **11,12**. A stable control using G throughout obeys W1/W2 AND W3. A counterexample with duplicate identical chart types and unequal same-time grades is rejected by original P1 gluing.

This verifies that **index-free changed support-type matching does NOT imply grade persistence under W1/W2**. The missing *graded-chart identity/restriction* law W3 is independent even when the edited support type can be uniquely inferred. The primitive state pair and edit occurrence are still supplied. The source worker still has no grade operand. No physical source conservation, time, or geometry derived.

## CI failure chronology (preserved)

- [Red run 47679156877](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47679156877), head `a65b14b82954c71a4e39858e33d5cbdb1075bbe4`: new source checker `p1_q3_original_amount_custody_gap.py` did not yet exist in PR #230 because the branch predates PR #228 custody science. Did **not** evaluate new graded theorem.
- The exact already-reviewed checker bytes were copied into the PR #230 branch without changes. Their Git blob SHA **`21835b7d0a5022b51c30e84fd0947b17e2a1cfa5`**, verified byte-equal to original PR #228.
- [Red run 47679369720](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47679369720), head `0979a6b4be94966bd88ba82886f54fe59a9ebd64`: harness erroneously compared PR #228's **ambient 10-site grade vector** to the original v16.25 **retained-chart grade vector** of shorter length. Both represent the same projected mathematical grade but have distinct result shapes; corrected by projecting the ambient side onto the actual chart mask.
- Earlier [red run 47679241959](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47679241959), head `0c4449e44826b3914df6053b90b05cea77029248`, was also missing the dependency. All red logs remain available. No original worker, source mathematics, or prospective hypotheses were rewritten to force a positive result.
- [Green run 47679620684](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47679620684) verifies all exact tests after these two harness/branch dependencies were repaired. The original outer q3 source test and independent verifier remain the same.

## Archived ZIP integrity and readback

Original GitHub Actions output artifact **16000815764**, name `uqcf-q3-provenance-operand-evidence`, size **9,017 bytes**. Downloaded and independently recomputed its ZIP SHA256 in the working container:

`6f270870f72e2b4be6d4abd5060533ade0a719e7ef1092d44165d520ee964e07`

This equals the SHA256 emitted by the original `actions/upload-artifact` job log.

| ZIP member | Bytes | SHA256 |
|---|---:|---|
| `q3-origin-operand.json` | 1373 | `5b27f94db68a28b2e8e7f0df3c5528b8df05b715bad8da5ee940914dfa485312` |
| `q3-grade-copy.json` | 5391 | `8d869e88b6331d07ca279dcd49585ca858db336124fc34c054c79d78511cb228` |
| `q3-handoff-ambiguity.json` | 6646 | `cf89f49871d95dd2cc1da50630733bf464fe261e4d2dbdfb555673c604c966b4` |
| `q3-live-graded-receipt.json` | 9063 | `0ff533b6dd880e6fb5c289446d1b18bfb87914cb0a1ec089a14d04e750ffaf81` |
| `q3-live-grade-fiber.json` | 20364 | `1b8953f5e7833332f2beddb4d0e4d3572527c2aaa13713ad93ae10b02e815f64` |
| `q3-grade-information-rank.json` | 18578 | `7a51b6b01b80d9b1768343aaa0be57a42b7846c95af5d4f178f630e5f17630c2` |
| `q3-unlabeled-chart-edit.json` | 2392 | `33781bec6ccb7917e9d4b8607ae6bd52d955262f7324572829d6299e03cf140c` |
| `source-manifest.sha256` | 2408 | `6d954d3a9de7f94a2fee2756fe116b2dc3a7e5794a2594b79a8468a14ed974dd` |

**Disposition:** Scoped original-code CI and independent artifact-byte verification PASS. Independent whole-argument scientific reviewer still pending. The theorem removes dependence on numerical row identity only for the **source/target support types of a supplied primitive event**; physical chart identity, continuous original information, native grade access/action and geometry remain **NOT_DERIVED**. PR #230 DRAFT/UNMERGED.
