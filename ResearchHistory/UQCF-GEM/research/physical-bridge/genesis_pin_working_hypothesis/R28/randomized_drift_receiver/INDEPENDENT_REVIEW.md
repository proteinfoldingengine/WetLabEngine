# Exact independent review · F16/Q02-R28-RANDOMIZED-DRIFT-RECEIVER

[Signed review 8068816042](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8068816042) by `proteinfolding-grokbot` at `2026-12-25T14:33:53Z`. Exact comment body SHA-256 `afe262356f207abab61960af04178711577091c194baa2d01253da30ff4fd52e`. Reproduced and conditionally supported for frozen evidence `32a218759f97cd5e97e808efcaf526e96f68c218`, prior scope `c5a991b87b1de4855acdf9f0f09e1a9f380bef47` and reviewed draft `ec9c4b9d7eefbf4a7af392cd4ec502782eb29e90` §4.36.10 (manuscript blob `9971ac5d8e5e48fc5482cc52f4819272fe19a099`). The review opened six files at the actual repository path under `genesis_pin_working_hypothesis/R28/randomized_drift_receiver/` and reports twice matching the 458-byte verifier output (SHA-256 `adbc84fbd6735791873c8f1672f3aa8d752487830d53b4884bc910fc832a36c9`) as well as reproducing the preserved initial arithmetic failure. The reviewer independently rederived the martingale, AM–GM and stopped-time bounds. Separate reviewer scripts were not deposited.

## Controls and scope

- The four-round independent adaptive example gives false exclusion mass 3/32 and martingale crossing mass 3/16 at level 1/2. The coordinator independently enumerated all 16 paths and recovered both fractions.
- Pooled gap and mean of the conditional round gaps can disagree in either direction. The review confirms the author's silent mixture (pooled gap 1/2, mean zero) and supplies opposing meter orientations (pooled gap zero, mean one). The bound applies separately to both.
- A silent map with per-attempt score 7/4 appears to score 7/2 after separately filtering the four rows for success. The coordinator rechecked the two scores and the first all-win crossing at trial 47 with factor 2, level 1/20 and gap cap 1/2 using exact fractions and integer powers.
- Leaking the current label or replacing uniform assignment with assignment only to the two basis probes can make a silent setup win every time. The premises require current-label isolation beyond the prepared state and full attempt counts including failures.

The proof and the lab-independent synthetic controls support a conditional test. Experimental label isolation, measured outcomes, native initiation and physically compulsory interaction remain open.
