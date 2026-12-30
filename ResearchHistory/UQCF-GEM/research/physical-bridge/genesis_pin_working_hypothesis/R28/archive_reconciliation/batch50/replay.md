# Replaying the local cancellation and three follow-up studies

**The same imbalance admits a correction on one edge or across 85 of 98 edges.** The second answer minimizes the sum of squared edge currents on the supplied periodic grid. The first cancels the original change on the very edge where it occurred. Both restore balance. A distant signal in the second solution therefore cannot establish that balance forces a distant response.

## What the frozen code reproduces

| Source and original template | Local tests | Result |
| --- | ---: | --- |
| [3231 · v15.25](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.25-pretime-gravity-canary/pretime_gravity_canary.py) · [Display](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.25-pretime-gravity-canary/viewer.html) | 28 | The minimum-norm response has a balance residual of 2.51 × 10⁻¹⁵. The one-edge solution has zero residual and zero distant loop signal. |
| [3233 · v15.26](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.26-response-selector-rank/selector_rank.py) · [Display](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.26-response-selector-rank/viewer.html) | 26 | The 50 cycle directions have rank 48 under face circulation and rank 50 after two cut counts are added. A consistent full target specifies one current. |
| [3235 · v15.27](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.27-target-origin/target_origin.py) · [Display](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.27-target-origin/viewer.html) | 27 | Two currents differ in their response by approximately 1.118 at a source discrepancy below 5 × 10⁻¹⁷. The imbalance cannot recover the response of every admissible current. A chosen rule may still supply a response for each imbalance. |
| [3237 · v15.28](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.28-coupling-space/coupling_gate.py) · [Display](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.28-coupling-space/viewer.html) | 35 | For the source quotient, 12 orbit parameters subject to rank-nine constraints give three dimensions. The character calculation agrees. None of the five additional candidates had the required certified link in the frozen inventory. |

**Two different loop diagnostics.** At face (4,4), changing the supplied rotation parameter from 0.01 to 0.02 multiplies the ordinary loop defect by about two and the commutator defect by about four. At 0.2 the ordinary loop defect is about 0.002198 there. The RMS over 44 remote faces is about 0.01403. These are diagnostics of a chosen response and a supplied map to rotations. The finite model establishes no gravitational field law.

**Reading the original controls.** The v15.25 canvas always draws the default minimum-norm current, omitting edges wrapping across the drawing boundary. Its buttons change the explanation and its orientation menu updates the numbers. Even the null control leaves the illustrative grid in place. To compare the actual vectors, use the v15.26 display. Switch from Hodge target to Microscopic target and then Cycle-shift target. The respective counts above magnitude 10⁻¹⁰ are 85, 1 and 86. The v15.27 panel uses the opposite sign convention for the source in a factorization sentence. The computation uses B₁j = −q throughout. Changing the overall sign leaves the kernel argument intact.

## Reproduction

The [runner](replay50.py) verifies the Git blob and SHA-256 of all 41 [input locations](replay-inputs.json) before copying them into a fresh directory and running the historical models, local suites and display generators. Use a checkout of WetLabEngine at commit `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`. The local replay used Python 3.12.16 and NumPy 2.3.5.

```sh
python -B replay50.py /path/to/WetLabEngine rebuilt > observed.json
```

Open the HTML files in `rebuilt/ui25` through `rebuilt/ui28` offline. Compare the [recorded checks and hashes](replay50.json) with the output. Two original runs and a separate run using this runner gave identical bytes for all four HTML displays, four embedded data ledgers and four verification files across runs. All 116 local tests passed each time. Numerical libraries may affect final digits. These are regenerated copies. Historical release bytes, video and CI logs were outside this replay.
