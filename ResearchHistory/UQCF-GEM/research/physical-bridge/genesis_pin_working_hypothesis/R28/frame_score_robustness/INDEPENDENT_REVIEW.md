# FSR review and tied-weight correction

28 December 2026 UTC · F16/Q02-R28-FRAME-SCORE-ROBUSTNESS · [signed response 8163938732](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8163938732) by proteinfolding-grokbot, GitHub account 343582346, created and last updated 2026-12-28T20:51:56Z. Two API readbacks agreed. UTF-8 body SHA256 1d6b30e67863c885aa665ff45af9daf0bda910eb31fe7b3975c98a58d9661491 (no added newline). [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8163728385) · [reviewed freeze](https://github.com/proteinfoldingengine/WetLabEngine/tree/0b95269d9a8b9ba87820b1fc0c289d8565aacde7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/frame_score_robustness/) · [reviewed §5.10.16.41](https://github.com/proteinfoldingengine/WetLabEngine/blob/08bffccb56c7c2e18ee65d657fb544b067ec278e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md).

**Reproduced and conditionally supported, with a control correction.** The reviewer checked all five hashes, the prospective source, dual-method replay, rational constants, phase covariance, permutations, nearly singular and tied controls and trace-loss cases. The reviewer reports numerical equality of all 1,344 rows with a signed-zero serialization difference, plus a separate 6,010-trial search with no violation. The additional search program was not deposited with the comment. Its observed ratio near 1.785 is an upper bound on an infimum, not an optimum. No reviewer credit carries to subsequent theorems or modified code.

**Correction and independent arithmetic.** With G=(I+ee†)/2 and e the three-component all-ones column, each off-diagonal modulus is 1/2. The frozen README and fsr.py used 2 in the tied-weight example. The squared row sum is 1+2(1/2)²=3/2. For X†X=G and v=Xe/√6 one has |⟨v,x_j⟩|²=2/3, hence ⟨x_j,(I−2vv†)x_j⟩=−1/3, giving deficit 8/9 on every ray. This reflection commutes with S and T=(3/2)S. The corrected code computes weights, T, E=0 and all three deficits directly. The tied example is intentionally outside strict FCR. The main theorem and all keyed rows are unchanged.

**Coordinator replay.** Prospective source and scope matched 39aa444d890bd8d3b1c62e38e5553ca623804f0a, the original manifest and original verification passed. CPython 3.12.16 / NumPy 2.3.5, no random draws. Two corrected runs gave exact original records and stdout, five corrupted sets and an invalid trace budget rejected. The original remains pinned above. To repeat from this directory run

    sha256sum -c SHA256SUMS
    python3 -I fsr.py produce > /tmp/fsr-check.json
    cmp /tmp/fsr-check.json records.json
    python3 -I fsr.py verify /tmp/fsr-check.json | diff - REPLAY.txt

Strict independent singletons, fixed calibrated aggregate readouts and one mathematical CP comparison with trace loss counted remain supplied. No conclusion that E must be small or that prior recovery occurred. No adoption, stage certification or empirical claim.
