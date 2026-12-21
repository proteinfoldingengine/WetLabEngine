# Single comparison · independent review and checks

F16 / Q02-R28-SINGLE-COMPARISON · 20 December 2026 MST · UQCF-R28-SEC4353-REF201-REVIEW-20261220-A

[Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7901979053) · [Proof reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/45b2cf53be107e67ed1ad6d31985f3e865708800/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SINGLE_COMPARISON.md) · [Manuscript reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/facc11090e72b9b3f268c96fbdbdaf171c2a4382/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Grok’s response](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7902034186)

One request through the UQCF Science Agent in the browser. The GitHub response by proteinfolding-grokbot names both exact commits. Verdict reproduced and conditionally supported. The reported 421-byte replay matches the author SHA-256 ecafe5a11449dba5d9b365d4dcea997cd8a8b176bd76a4e47d5897c347ac13fc. Grok also reported no counterexample in a numerical scan of 2,000 pairs.

## Scope clarifications

* With finite ratio and positive β, the half-ball proof gives 0<q<1 with a=r e+s n and b=p e+q n, all coefficients nonnegative. Equal minima would give r=p, hence s=q by normalization, contradicting distinctness. Thus finite ratios with equal minima occur only in dimension at least three, where both minima are zero and the maximum is attained.
* When q=1 the denominator score is minimized on the entire boundary disk. The choice a=−n maximizes the numerator score there and minimizes it at n. The choice a=n would duplicate b. All other directions vary on that disk.

The [additional author checks](https://github.com/proteinfoldingengine/WetLabEngine/blob/e19effeaf6e3ec742c6f4eaa43c525fc784726f7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/single_crosscheck.py) considered 128 rotated comparisons, 13,056 samples on the maximizing arcs, 96,284 admissible random states and 384 small tilts. All passed. These floating-point diagnostics and the illustration below are separate from the scoped Grok review.

![The comparison B≥C permits A above or below B while the ratio of excesses decreases](single_comparison.svg)

In the three-ray example the horizontal coordinate is X=B−1/5. The vertical coordinate is the maximum of (A−4/13)/X at that X. The value 15/13 is a limit only. The curve ends at 11/13 when B=1.

This result concerns rank-one scores under one exact retained comparison. It does not show that the comparison is compulsory, that a process occurs or that the result has scientific priority. A natural robustness test is to allow U≥V−δ and recompute both minima before comparing ratios.
