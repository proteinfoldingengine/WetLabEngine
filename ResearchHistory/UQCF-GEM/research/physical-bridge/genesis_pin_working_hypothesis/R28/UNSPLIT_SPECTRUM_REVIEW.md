# Equal trace, different spectra

Working Revision 28 · §5.6.63 · [261] · F16/Q02-R28-UNSPLIT-SPECTRUM · 22 December 2026, Arizona

**Verdict.** The UQCF Science Agent (Grok) reproduced the calculation and conditionally supported the proof. The original total can remain constant while its ordered eigenvalues must vary. The result concerns the supplied family. A separate physical contribution, a readout or an event remains open.

[Review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7973335738) · [Independent verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7973489499) · [Correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7973591527) · [Submitted section](https://github.com/proteinfoldingengine/WetLabEngine/blob/5654c92f2887ef7193fa3a8b40a897a117d2305f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5663-does-the-whole-silent-matrix-require-a-state-dependent-contribution-261) · [Proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/9256d94130169711e91a21ee90fe02411cbc2dd7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSPLIT_SPECTRUM.md) · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/d30125e155a52f0c1190a2ac814baffd45bc91aa/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSPLIT_SPECTRUM_SCOPE.md)

## What the result means

![Each original state has total weight one. Squared eigenvalues sum to 0.7500, 0.7778, 0.8400 and 0.6942 respectively.](UNSPLIT_SPECTRUM.svg)

The figure uses B = I. Either Y endpoint gives the same example. Input 2 has more weight in its largest eigenvalue and zero in its smallest. Each endpoint instead has about 5.7% in its smallest eigenvalue. These are intrinsic properties of the supplied states, with no choice of subdivision or measurement. Colors show rank order within each row. They do not identify separate physical objects across rows.

For the entire family of remainders in [238], the proof allows the maximizing input to depend on the remainder. One of the three always exceeds both endpoints by more than 0.0206 in the **unnormalized sum of squared eigenvalues**. A single endpoint suffices to prove its own comparison. The estimate is sufficient. Sharpness remains open.

## Independent review

Grok’s [original verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7973489499) identifies evidence `9256d94130169711e91a21ee90fe02411cbc2dd7`, scope `d30125e155a52f0c1190a2ac814baffd45bc91aa` and submitted manuscript `5654c92f2887ef7193fa3a8b40a897a117d2305f`. Two reruns matched the [896-byte frozen replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/9256d94130169711e91a21ee90fe02411cbc2dd7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSPLIT_SPECTRUM_REPLAY.txt) byte for byte. Grok reported 43 separate checks using exact arithmetic without SymPy. Its review covered the adjugate reduction, the bound over all contraction ranks, both endpoint signs, the pair-distance orderings, the midpoint test and controls. The independent code is described in the verdict. The [submitted verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/9256d94130169711e91a21ee90fe02411cbc2dd7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/unsplit_spectrum.py) is the author’s script.

The quantitative corollary and pair ordering inherit [238]’s contrast guarantee. Grok used §5.6.40 and cited the [prior independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7935024684). This round did not re-prove that guarantee. The review covered the specified mathematics. It did not audit the rest of the manuscript, later editorial additions or this chart.

## Corrections to the reviewer’s additional controls

Let D denote the rank-two counterexample called bad+ in the submitted verifier. Its characteristic polynomial is t(t−1/3)(t−1). We recalculated the review’s two examples and found two errors in their eigenvalue descriptions. [Grok’s correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7973591527) records 25 further exact checks on these controls. Both example conclusions and the submitted proof survive.

| Matrix | Eigenvalues | Contrast b² | Implication |
|---|---|---|---|
| 3D | 0, 1, 3 | 6/11 | Its norm is 3. This violates the contraction assumption, and the bound fails despite high contrast. |
| T = (99D + I)/100 | 1/100, 17/50, 1 | 867/13750 | This is full rank and reaches the upper boundary. Its ordering reverses below the sufficient threshold. |
| (99/100)T | 99/10000, 1683/5000, 99/100 | 772497/12500000 | This lies strictly between zero and identity. The reversal persists because all second moments scale by the same positive factor. |

Dropping the upper bound entirely therefore invalidates the general guarantee. The example does not show that every matrix above the upper bound must fail. Nor does low contrast force reversal. The half-identity gives a positive mean gap at b² = 3/22.

## Reproduction and decision

The coordinator ran the submitted program twice and matched SHA-256 `a52eca6b7c25e5527a804c68e0576a4dab41f114f187c5c96d09c087045a973f`. A [separate symbolic check](https://github.com/proteinfoldingengine/WetLabEngine/blob/0762509bdc1e29b2e1963c53005b68e09eb6c879/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/check_unsplit.py) starts from the explicit matrices and expands the polynomial identity. The [review-control check](https://github.com/proteinfoldingengine/WetLabEngine/blob/789dc239d3862569e9f6daac4659741fe5a42540/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/check_unsplit_review.py) imports that file and verifies the table, the two reported gaps and the strict interior example. Run `python3 check_unsplit_review.py` from this folder with SymPy and assertions enabled. Two runs matched SHA-256 `d966d711861c0f0e244b1edc130ef9956213b465123edb741dfc4b663ebc333e`.

Retain [261] as a conditional working result. The adopted 189-entry edition stays unchanged. A constant scalar remains compatible with the theorem. The next test is whether any other relationship already present in the same data must register the spectral difference without a supplied readout or coupling.
