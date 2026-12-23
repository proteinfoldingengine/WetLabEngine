# Batch 59 · Did the rotation curves predict unseen velocities?

- [348 · CHALLENGE14_MEMO.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/CHALLENGE14_MEMO.md)
- [349 · CHALLENGE14_POST_DRAFT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/CHALLENGE14_POST_DRAFT.md)
- [350 · CHALLENGE14_SUPPORTING_EVIDENCE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/CHALLENGE14_SUPPORTING_EVIDENCE.md)
- [351 · README.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/README.md)

The archive calls Challenge 14 a strong external pass. Its 171 summaries yield 161 positive scores, ten ties and mean improvement 15.3327. The sample uses the first observed velocity for amplitude and each target for its residual cap. At baseline b and observation o the increment lies between zero and 0.65 max(o−b,0). This guarantees non-increasing absolute error for finite inputs on the same rows. Changing only the second target from 20 to 40 moves its sample output from 16.5 to 29.5. The [Round 13 pilot](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/round13a_packet/run_round13a_gaspilot.py) also uses this cap. The sample alone does not identify the exact production code.

On 3,373 common radial rows, reconstruct velocity as sqrt(radius × 10^log_acceleration) in the recorded units. All corrections obey the interval within 1e−7. Of 2,222 increases, 2,177 reach the cap within that tolerance. The two missing baryonic values are in UGC01281. The other 170 galaxy improvements reproduce. The reported radial log RMSE compares 3,373 with 3,375 rows. On matched rows baseline and bridge give 0.390183 and 0.180934. A diagnostic using only the baseline and observed residual cap gets 0.165830 without any proposed gas shape. It deliberately uses the answer. This control tests the metric, not a competing physical model.

The archived scores support retrospective improvement. They cannot establish independent prediction of withheld velocities or a physical consequence of coherence. The sampled behavior and outcome pattern do not uniquely prove the historical implementation. Hold out all target velocities from construction, scaling and selection before scoring an independent test.

Run `python check.py DIRECTORY` with NumPy and pandas. Place the sample and both results CSVs together in DIRECTORY. The two log-velocity fits use separately estimated slopes and intercepts. Their scatter is descriptive.

- [challenge14_aggregate_summary.json](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_aggregate_summary.json)
- [challenge14_top20_summary.csv](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_top20_summary.csv)
- [challenge14_worst10_audit.csv](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_worst10_audit.csv)
- [challenge14_reproduction_sample.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_reproduction_sample.py)
- [per_galaxy_summary.csv](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_sparc_results/per_galaxy_summary.csv)
- [rar_points.csv](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_sparc_results/rar_points.csv)
- [aggregate_summary.json](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/challenge14_packet/challenge14_sparc_results/aggregate_summary.json)

## Independent review follow-up

Run `python controls.py DIRECTORY` with the same inputs. [Review and limits](GROK_REVIEW.md) · [Recorded output](controls.txt). All ten radial ties have flat velocities above observation. The 23 complete rows of UGC01281 give zero improvement. Its full score remains unresolved. The source record does not establish whether SPARC influenced tuning.
