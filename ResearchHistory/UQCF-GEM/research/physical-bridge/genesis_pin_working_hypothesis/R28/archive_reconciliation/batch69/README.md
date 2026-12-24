# Recovery Batch 69 · Finite precision

## Do near matches diverge because of retained history?

At a 20-step horizon, all 35 close radius pairs and 200 of 2,110 close position-and-velocity pairs separated beyond their respective tolerances. Every separation persisted under both choices of shared starting traces. All matches were adjacent steps in the same run. Differences in the starting traces were unnecessary for these threshold crossings. The programmed memory update remained active throughout.

**What counts as close?** We screened all 1,131,760 pairs per coupling from Batch 68. The first test accepts per-particle RMS differences in labeled radii up to 0.01. The second requires RMS Euclidean position differences up to 0.025 and velocity differences up to 0.25. The same limits apply 20 steps later. These exploratory simulation-unit thresholds were selected after inspecting distance counts. They have no telescope calibration. Closeness under a tolerance does not imply identical rounded measurements.

| Readout | Coupling | Close pairs | Separated later | Still separated with either common history |
|---|---:|---:|---:|---:|
| Radii | 3.2 | 25 | 25 | 25 |
| Radii | 3.4 | 10 | 10 | 10 |
| Positions and velocities | 3.2 | 1,106 | 100 | 100 |
| Positions and velocities | 3.4 | 1,004 | 100 | 100 |

**Control.** For each pair A and B, retain both exact visible states. Run both with A’s initial slow and fast traces, then both with B’s. Recompute the forces and let the traces evolve normally. Every unmodified continuation reproduced the archived replay positions and velocities exactly. All close pairs had 20 steps remaining. The two readouts can overlap and neighboring pairs share data.

**Can the traces still matter?** Hold B’s exact positions and velocities fixed and replace its traces with A’s. The resulting radius prediction differed from B’s original prediction by more than 0.01 in eight of the 35 radius comparisons, four per coupling. All eight crossings came from putting the empty step-zero traces into step one for seeds 11, 22, 33 and 55 at both couplings. The reverse intervention exceeded that tolerance zero times. Neither direction exceeded the joint tolerance in the joint sample. The eight changes are interventions. They do not show that the two original histories naturally met at one visible state.

**Follow-up control.** Giving both states the average of their starting traces left all 35 radius pairs separated. Neither member shifted by more than 0.01 from its own natural prediction. At β = 3.2 the number of close pairs rose from 10 to 25 to 167 as the radius tolerance rose from 0.0095 to 0.0100 to 0.0105. These additional checks followed the frozen replay.

**Sensitivity and scope.** Tightening the joint limits to 0.02 and 0.20 leaves zero matches. Tightening the radius limit to 0.005 leaves ten. No qualifying pair came from separate runs or nonadjacent times. This is a test of starting trace differences at selected tolerances and horizon. Dependence on the ongoing update, other precisions and physical coherence remain separate questions.

[Sources](sources.json) · [Replay](audit69.py) · [Results](output.txt)

Run `python audit69.py` from WetLabEngine be1ab2865e82cd16857f0a189c75f201cde45577 with NumPy, SciPy and pandas. Output distances are normalized by the relevant limits in the continuation tests. The joint score takes the maximum of both ratios. Switch A and B name the receiving state.

[Mean traces and sensitivity](avg69.py) · [Radius intervention detail](check69.py) · [Independent review](GROK_REVIEW.md)
