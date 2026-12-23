# Batch 61 · Which velocities set the curve?

- [268 · ROUND11_WIN_DECLARATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round11/ROUND11_WIN_DECLARATION.md)
- [584 · REPRODUCIBILITY_NOTES.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round10_external_validation_bundle/REPRODUCIBILITY_NOTES.md)
- [585 · ROUND10_EXTERNAL_VALIDATION_WRITEUP.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round10_external_validation_bundle/ROUND10_EXTERNAL_VALIDATION_WRITEUP.md)
- [586 · 12AUpdate.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12AUpdate.md)
- [587 · 12b.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12b.md)
- [588 · 12c.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12c.md)
- [589 · 12d.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12d.md)
- [590 · bridge_operator_spec.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/bridge_operator_spec.md)
- [591 · falsification_conditions.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/falsification_conditions.md)
- [592 · input_contract.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/input_contract.md)
- [593 · replication_target.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/replication_target.md)
- [594 · scoring_protocol.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/scoring_protocol.md)

Round 10 documents geometry refinement. Round 11 reports mixed transfer across a THINGS and SPARC panel. Neither establishes a dated first use of calibration or a fully blinded forecast. Round 12's specified runner uses supplied component curves and the observed velocity for evaluation. In 12B–D the first velocity scales both curves. The scripts exclude that point from scoring. On fixed finite rows the later observed velocities do not enter the shapes. This differs from the later Round 13A per-point cap. It permits a conditional later-point comparison without proving the inputs, selection or tuning were blind.

The four published tables share ten galaxy names and counts totalling 232 points. A improves six of ten, below the required seven. B–D each report ten gains. From C to D every model error falls. Mean model RMSE falls by 15.175477 km/s while baseline RMSE falls by 12.770607. The difference in reported gains is about 2.405. D changes the baseline and correction. These summaries do not isolate one mechanism. A uses a different comparison, so its smaller published errors cannot establish a head-to-head ranking. The component-based scoring contract differs from the anchored proxy runs. Treat threshold clearance as proxy evidence only.

Run `python check.py CHECKOUT` with NumPy and pandas on a trusted checkout at be1ab2865e82cd16857f0a189c75f201cde45577. Output gives total listed points, unweighted means of baseline error, model error and improvement, and positive counts. The replay checks printed arithmetic and exercises archived function definitions on synthetic inputs. No raw historical curve regeneration is claimed.

- [12b.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12b.py)
- [12c.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12c.py)
- [12d.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/12d.py)
- [frozen_runner.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round12/frozen_runner.py)

## Review controls

Run `python cross.py CHECKOUT` for the [baseline swap](cross.txt). Grok proposed swapping the baselines. Recomputing from the published errors, 12C beat its own baseline in 10 of 10 galaxies but beat 12D’s baseline in only 3 of 10, with mean gain −0.612 km/s. In the reverse comparison 12D won all ten with mean gain 27.334 km/s. This checks sensitivity to the comparator. Under the locked failure rule (record 591, item 6), the scoring changes preclude a Round 12 win.

Run `python ngc.py CHECKOUT` on the same checkout to verify the [23 NGC 5055 rows](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round11/things_ngc5055/ngc5055_residual_aware_ablation_by_radius.csv). [Results](ngc.txt) · [Independent review](GROK_REVIEW.md).
