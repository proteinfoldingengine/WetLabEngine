# Batch 60 · What did the WALLABY holdout withhold?

- [595 · 13a.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/13a.md)
- [596 · Bridge Challenge Summary.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Bridge%20Challenge%20Summary.md)
- [597 · Round lock.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Round%20lock.md)
- [598 · CHALLENGE13_CONDITIONAL_WIN_MEMO.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Round13Closeout/CHALLENGE13_CONDITIONAL_WIN_MEMO.md)
- [599 · CHALLENGE13_POST_DRAFT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Round13Closeout/CHALLENGE13_POST_DRAFT.md)
- [600 · CHALLENGE13_SUPPORTING_EVIDENCE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Round13Closeout/CHALLENGE13_SUPPORTING_EVIDENCE.md)
- [601 · ROUND13A_LOCK_PACKET.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/round13a_packet/ROUND13A_LOCK_PACKET.md)

The archived 12dModel uses the first observation for amplitude. Stability_Capped uses residuals. ResidualAware, the 13A pilot and the closeout sample cap increases at 65% of the measured positive shortfall. These examples do not date the first use or identify the exact 13Q.10 executable.

On the archived ten-galaxy 13A gas-only pilot, all 232 rows reproduce mean RMSE improvement 6.557220. Score only the 222 points after the first per galaxy, keeping that measured anchor. With the cap the mean of per-galaxy RMSE improvements is +6.090389 (7 better, 3 tied). Replace just the minimum with the proposed increase, retaining the anchor and all other settings. The same later points give −74.062075 (7 worse, 3 tied). This is a sensitivity test. Removing the cap changes the model and leaves a calibrated amplitude. It is neither a fully blind test nor a rerun of the holdout.

The separate 13Q.10 table lists ten different galaxy names, 100 points and ten reported gains averaging 50.251108. Nine flat velocities are below observation. Two of three audited RMSE reductions are 65% to printed precision, consistent with saturation but insufficient to prove implementation. A galaxy-level split alone cannot certify hidden velocities. The reviewed records leave independent prediction, the full scaling-law objective and a physical coherence mechanism unverified.

Run `python check.py CHECKOUT` with NumPy and pandas on a trusted checkout pinned to be1ab2865e82cd16857f0a189c75f201cde45577. The checker executes the archived pilot and one in-memory modification in a separate namespace. No original files are changed.

- [Round13Closeout/sample.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Round13Closeout/sample.py)
- [ResidualAware.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/ResidualAware.py)
- [round13a_packet/run_round13a_gaspilot.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/round13a_packet/run_round13a_gaspilot.py)
- [12dModel.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/12dModel.py)
- [Blueprint.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Blueprint.py)
- [Stability_Capped.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/Stability_Capped.py)
- [round13a_packet/round13_locked_corpus.csv](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round13/round13a_packet/round13_locked_corpus.csv)

## Additional controls and provenance

Run `python controls.py CHECKOUT` and `python catalog.py CHECKOUT` with the same pinned checkout. The first prints the pilot replay followed by each variant's mean gain and counts better, tied and worse. The second compares holdout point counts to [the flat catalog](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/round10b_downloads/rotation_curve_corpus_v7_flat.csv). See [review limits](GROK_REVIEW.md).

The archived 12D implementation scales its output using the first observed velocity. Round 13A also caps each increase at 65% of the observed positive shortfall. On 222 later measurements across ten WALLABY pilot galaxies, mean per-galaxy RMSE improvement was +6.090389 with the cap and −74.062075 without it, keeping the same first-point calibration. Filling 65% of every positive shortfall directly scored +7.024372. This deliberately uses the answer. The separate 13Q.10 report names ten different galaxies. Eight identifiers occur in a Round 10B catalog, which establishes neither tuning nor chronology. The holdout executable and radial inputs were unavailable for replay. Independent prediction and a physical effect of coherence remain unverified.
