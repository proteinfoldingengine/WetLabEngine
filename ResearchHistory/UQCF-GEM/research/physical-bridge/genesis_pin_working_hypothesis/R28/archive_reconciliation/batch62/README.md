# Batch 62 · SPARC parameter selection

## Did the early SPARC model need a velocity anchor?

The shared SPARC model reproduced all 147 archived rows for NGC 2403, 3198 and 6503. Changing each measured velocity separately left predictions unchanged in four related runners, given fixed radii, components and parameters. Mean RMSE fell by 5.610 km/s relative to the archived baryonic baseline. The iteration 7 grid evaluated the same galaxies against observations. A reconstructed two-galaxy selection disagrees with the archived parameter choice for NGC 2403 under the reconstructed score. Historical blindness and the first date of calibration remain unresolved. Across the archived 175-galaxy summary the mean gain was 2.694 km/s, with 36 regressions. The model used the full radial profile.

| Galaxy | Radii | Baseline RMSE | Bridge RMSE | Improvement |
|---|---:|---:|---:|---:|
| NGC 2403 | 73 | 37.896 | 33.024 | 4.872 |
| NGC 3198 | 43 | 37.606 | 31.970 | 5.636 |
| NGC 6503 | 31 | 41.673 | 35.352 | 6.321 |

Errors are in km/s. Each runner passed 147 individual changes of +100 km/s. Removing the outer half of the profile changed inner predictions by up to 16.267 km/s. The model uses the radial profile as a whole.

**Selection matters.** All six published scores agree with mean RMSE improvement plus 3.5 times mean correlation plus half the mean sign agreement. This is a compatible reconstruction. Sign agreement is constant across the six rows, so the historical formula is not identified. Iteration 8 reports grid row 1 for every holdout. Maximizing this reconstructed score on the other two galaxies selects rows 2, 1, 1 in table order. Maximizing improvement alone selects 2, 2, 1. All three gains remain positive in both tests. Neither reconstruction establishes how the original folds were selected.

The earlier component model therefore provides a counterexample to treating first-point calibration as universal across the archive. The three galaxies also appear in the parameter grid. A fresh galaxy sample with parameters fixed in advance would test generalization.

**Wider sample.** In the [175-galaxy table](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Sparc_runner/sparc_full_sample_summary.csv), NGC 3953 had the largest loss at 35.411 km/s. The three displayed examples ranked 78th, 65th and 49th by improvement. These are checks of published errors. The wider sample was not rerun from raw observations.

The [April 22, 2026 deposit](https://github.com/proteinfoldingengine/WetLabEngine/commit/8e2c57a35d3acbdcf8a9659f1db586b2c73e18ed) contains both iteration 7 and iteration 8. Their labels suggest an order, but the deposit cannot establish the sequence of runs. The [April 23 runner](https://github.com/proteinfoldingengine/WetLabEngine/commit/f18adc77623839147507dfee7574bb3ed92e7bec) matches the replayed SPARC implementation.

Original holdout plots · [NGC2403](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2c57a35d3acbdcf8a9659f1db586b2c73e18ed/Tmp/TOE/great_grok_challenge_bridge_sparc_holdout_pack/sparc_bridge_iter8_leave_one_out/NGC2403_holdout_overlay.png) · [NGC3198](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2c57a35d3acbdcf8a9659f1db586b2c73e18ed/Tmp/TOE/great_grok_challenge_bridge_sparc_holdout_pack/sparc_bridge_iter8_leave_one_out/NGC3198_holdout_overlay.png) · [NGC6503](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2c57a35d3acbdcf8a9659f1db586b2c73e18ed/Tmp/TOE/great_grok_challenge_bridge_sparc_holdout_pack/sparc_bridge_iter8_leave_one_out/NGC6503_holdout_overlay.png)

Run `python ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch62/replay.py` from a trusted checkout of be1ab2865e82cd16857f0a189c75f201cde45577 with the replay copied in, using NumPy, pandas and matplotlib. [Sources](sources.json) · [Output](replay.txt). The last column for each runner is the largest inner change after truncation. These code, data and text supplements are outside the numbered document queue. Counts remain unchanged.

[Independent review](GROK_REVIEW.md)
