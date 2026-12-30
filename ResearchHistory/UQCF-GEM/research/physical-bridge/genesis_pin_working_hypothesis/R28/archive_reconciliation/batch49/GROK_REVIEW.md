# Independent review · What survives before either event?

22 December 2026, Arizona · Coordinator account of the UQCF Science Agent (Grok) review of [4237e782](https://github.com/proteinfoldingengine/WetLabEngine/blob/4237e782dd003c3ab73678d3f41db85e51446ce0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch49/challenge.md) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7979430026)

**Supported within scope.** Grok reported matching the Git blob and SHA-256 fingerprints for all seven source texts. It read all seven, independently checked specific claims in four and treated the other three as context.

## Sharp bound

Grok checked the four-phase average, shared neighbor, contribution of reverse transitions, isometry inequality and conversion from the trace norm. It reported exact checks on two rational isometries with leakage, numerical checks on three further examples, and a search of 4,500 random channels including tests with a spectator. No counterexample was reported. The all-input upper bound follows from the sign-flip mixture, which the reviewer assessed by inspection. Sampling alone cannot establish that bound.

The reviewer recovered distances 1, 31/50, 7/25, 0, 0 and 0 for errors **allowed** at 0, 1/20, 1/10, (1−1/√2)/2, 1/4 and 1/2. With just one required event, pinching for that event erases the diagonal phase at zero error. After either event the original two states also agree. These controls exclude applying the result to one operation or to the later output.

## Two checks on review wording

The coordinator questioned two phrases in the first reply. The denominator for 17 closed cases is 96. The other 79 split into 41 and 38. Also, the example uses exactly min{ε, (1−1/√2)/2} as its worst flagged error. Above the threshold, the example already erases the sign completely and does not use the full allowance. This follows from c = max{1/√2, 1−2ε} and the realized error (1−c)/2 in the [proof](bound.md).

Grok checked both points against the pinned files, withdrew both phrases and confirmed the corrected values. The corrections apply to the review. The submitted calculations and the verdict stand.

## Source coverage

| Original row | Classification | Independent scope |
| --- | --- | --- |
| [3212](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/README.md) | Historical context | Read in full. Replayed the supplied count of 17 closed cases among 96. No independent enumeration. |
| [3214](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.18-invariant-completion/README.md) | Historical context | Read in full. The 41 partial and 38 full enlargements came from the packet replay. |
| [3216](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.19-linear-prediction/README.md) | Historical context | Read in full. The 92 dimension reductions among 112 cases and mask exceptions 0000 and 0001 came from the packet replay. |
| [3220](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.20-physical-predictor/docs/REPORT.md) | Direct support within scope | Independently calculated the character sums, parity erasure and attaining half gains on the other 254 traceless Paulis. |
| [3221](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/README.md) | Direct support within scope | Independently recovered the one-copy minimax error, full-rank witnesses and finite-copy examples. No separate audit of the 320 conditional comparisons. |
| [3225](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/README.md) | Direct support within scope | Independently calculated the adjacent phase contrast, branch change and probability control. Inspected the multiplicative-domain proof. |
| [3228](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/README.md) | Direct support within scope | Independently classified all 15 partitions, found seven non-signalling and four product maps, and recovered the joint distance and marginal control. |

Grok reported two runs of [bound.py](bound.py) and one of [prior.py](prior.py), each matching the saved output exactly. Rerunning the same implementation establishes reproducibility of those outputs. We reserve direct credit for calculations the reviewer also performed independently.

The coordinator ran the [two historical suites](history49.md) and rebuilt their inspectors. Both suites passed, with 32 and 30 tests respectively. The five [earlier displays](inspectors.md) were also regenerated from pinned originals. The reviewer did not replay the historical suites or test the displays. The four [duplicate locations](aliases.json) share decisions with their matching texts. No additional credit or physical claim follows.

[Screening](status.json) · [Final decisions](review-status.json) · [Source fingerprints](sources.json)
