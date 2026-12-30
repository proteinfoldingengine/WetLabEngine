# Five original inspectors, regenerated from the frozen programs

The [source and output manifest](prior-assets.json) pins the original templates, generators, models, requirements and inherited inputs at WetLabEngine commit `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`. All 57 file locations matched their Git blobs. The five HTML exports below retain the templates verbatim around the data slot. Their embedded data matched each generated replay ledger.

| Export | Original files | Cases exercised |
| --- | --- | ---: |
| `retained_motion.html` | [v15.17 generator](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/replay.py) · [Template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/viewer.html) | 96 |
| `algebra_completion.html` | [v15.18 generator](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.18-invariant-completion/replay.py) · [Template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.18-invariant-completion/viewer.html) | 112 |
| `linear_prediction.html` | [v15.19 generator](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.19-linear-prediction/replay.py) · [Template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.19-linear-prediction/viewer.html) | 112 |
| `physical_predictor.html` | [v15.20 generator](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.20-physical-predictor/replay.py) · [Template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.20-physical-predictor/viewer.html) | 441 |
| `record_readout.html` | [v15.21 generator](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/replay.py) · [Template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/viewer.html) | 90 |

## Rebuild and check

Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Node 24.24.0 to match this replay. The archived requirements also list Matplotlib 3.10.8 for optional media. From the directory containing this note, point the [runner](prior-assets.py) to the frozen checkout and a new output folder.

```sh
python -B prior-assets.py /path/to/WetLabEngine/ResearchHistory/UQCF-GEM/demos regenerated
(cd regenerated && node ../prior-view.cjs)
```

Open any listed HTML file in `regenerated` offline. Two clean runs produced byte-identical outputs, including all five displays. The runner enforces the recorded bytes for the HTML exports. Differences in numerical libraries or hardware may change the last digits and cause a mismatch.

The [control check](prior-view.cjs) exercised 851 case selections, 65 rotation positions, 1,456 linear prediction checkpoints and 17 buttons using simulated document and canvas methods. The local Chromium executable was unavailable, so this check covers control behavior only. This replay establishes reproducibility from frozen source. Historical release bytes, movies, original workflow logs and full test suites remain outside this comparison. The [independent mathematical controls](prior.md) are separate.
