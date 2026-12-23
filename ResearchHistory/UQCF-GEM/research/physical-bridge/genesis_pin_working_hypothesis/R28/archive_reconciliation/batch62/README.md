# Batch 62 · SPARC parameter selection

## Did the early SPARC model need a velocity anchor?

The shared SPARC model reproduced all 147 archived rows for NGC 2403, 3198 and 6503. Changing each measured velocity separately left predictions unchanged in four related runners, given fixed radii, components and parameters. Mean RMSE fell by 5.610 km/s relative to the archived baryonic baseline. The earlier iteration 7 grid already evaluated the same galaxies against observations. A reconstructed two-galaxy selection disagrees with the archived parameter choice for at least one fold. Historical blindness and the first date of calibration remain unresolved.

| Galaxy | Radii | Baseline RMSE | Bridge RMSE | Improvement |
|---|---:|---:|---:|---:|
| NGC 2403 | 73 | 37.896 | 33.024 | 4.872 |
| NGC 3198 | 43 | 37.606 | 31.970 | 5.636 |
| NGC 6503 | 31 | 41.673 | 35.352 | 6.321 |

Errors are in km/s. Each runner passed 147 individual changes of +100 km/s. Removing the outer half of the profile changed inner predictions by up to 16.267 km/s. The model uses the radial profile as a whole.

**Selection matters.** All six published scores agree with mean RMSE improvement plus 3.5 times mean correlation plus half the mean sign agreement. This is a compatible reconstruction. Sign agreement is constant across the six rows, so the historical formula is not identified. Iteration 8 reports grid row 1 for every holdout. Maximizing this reconstructed score on the other two galaxies selects rows 2, 1, 1 in table order. Maximizing improvement alone selects 2, 2, 1. All three gains remain positive in both tests. Neither reconstruction establishes how the original folds were selected.

The earlier component model therefore provides a counterexample to treating first-point calibration as universal across the archive. The three galaxies had already appeared in model evaluation. A fresh galaxy sample with parameters fixed in advance would test generalization.

Run `python ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch62/replay.py` from a trusted checkout of be1ab2865e82cd16857f0a189c75f201cde45577 with the replay copied in, using NumPy, pandas and matplotlib. [Sources](sources.json) · [Output](replay.txt). The last column for each runner is the largest inner change after truncation. These code, data and text supplements are outside the numbered document queue. Counts remain unchanged.