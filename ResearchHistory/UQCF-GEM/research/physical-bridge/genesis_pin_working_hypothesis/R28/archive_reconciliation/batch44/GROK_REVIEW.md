# Batch 44 · Independent scientific review

22 December 2026, Arizona. Coordinator’s summary of the UQCF Science Agent (Grok) review of the [frozen argument](https://github.com/proteinfoldingengine/WetLabEngine/blob/2dcb79f5e0521e35192a2289b3484efd754337ce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch44/analysis.md) and [challenge](https://github.com/proteinfoldingengine/WetLabEngine/blob/2dcb79f5e0521e35192a2289b3484efd754337ce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch44/challenge.md) at 2dcb79f5. [PR 506](https://github.com/proteinfoldingengine/WetLabEngine/pull/506) · [Discussion record](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7975589649) · [Source decisions](review-status.json)

**Verdict.** The reviewer found no mathematical error. It supported the fixed-effect calculations and both phase controls. The findings assume the indicated quantum operations, phase orientation and coherent access. They do not explain why an operation occurs.

## What was tested

| Original rows | Scope of independent review |
| --- | --- |
| 1379, 2639 | The ledger and runtime writer claims against the V1172 source |
| 1898 | The criterion for a common fixed response and its controls |
| 1899, 1900 | Three exact uses and the fourth-use bound in the stated cell |
| 3119 | Stopped writer and the different corrections |
| 86, 87, 2154, 3120 | Historical reading only, retained as coordinator-screened |

All ten originals were read. The first four rows of this table account for six texts with direct credit. The [screening file](status.json) is immutable. The [review receipt](review-status.json) applies the six changes separately.

## Calculations and scope

* Grok independently obtained the five equal label probabilities and the two nonzero eigenvalues ±1/√2 of the tag difference. The compression preserves the population and scales even a complex coherence by 1/√2. The lower bound is attained for equal populations.
* For the single coherent mode, Grok obtained (7+3√5)/32 and (15−5√5)/32. The square root √(5/8) in the argument is the norm of the symmetric carrier component. After the specified rotation it is the positive coefficient of the anchor in that component. We clarified this wording after review.
* The reviewer checked the 9/16 and 1/16 probabilities under the two label controls, the sign reversal, the lack of change in all 45 resolved branch comparisons, and the preservation of the answer when the reader is transformed as well.
* The independent calculation confirmed 1/√3 for the unconstrained optimum over three uses. If one fixed effect must initially see zero, the optimal worst signed gap is zero at θ = 0, 1/√6 at θ = ±π/6 and 1/√3 at a quarter turn. The zero-angle example with gaps (0,1,0,0) in [tags44.py](tags44.py) uses a different reader from the interactive comparison. The third gap after correction is forced to zero for every initially blind effect at θ = 0.
* The reviewer checked that the ledger precedes the field loop and reproduced the pin-test outcomes, including the rebuilt reversed sequence. It independently counted the 924 orthogonal fields and their 1,848 signed variants by exact arithmetic.

## Replay differences

The reviewer reported exact output matches for [check_tag44.py](check_tag44.py), [tags44.py](tags44.py) and [controls44.py](controls44.py). The [compression assertions](compression44.py) passed. The archived programs repeated consistently on each machine.

| Archived program | Coordinator vs archived bytes | Reviewer vs archived numbers, maximum difference |
| --- | --- | ---: |
| record_correction.py | Identical | ≤ 5.5 × 10⁻¹⁷ |
| necessity.py | Identical | ≤ 3.9 × 10⁻¹⁷ |
| fixed_point.py | Identical | ≤ 3.4 × 10⁻¹⁶ |
| continuation.py | Identical | Identical bytes |

The [coordinator replay](replay.json) used Python 3.12.16 and NumPy 2.3.5. Grok reported Python 3.13.5 and NumPy 2.5.5. The largest discrepancy is below the comparator tolerance of 10⁻¹². We claim byte equality only where observed. The cause of the small differences was not isolated.

Grok inspected [the V1172 numerical output](cert44.json). Its environment lacked the dependencies to run [cert44.py](cert44.py). The six signed field pairs, the twelve shared flags and the 40 distinct raw numerical records retain coordinator execution status. These tests address supplied fields at the certificate input. Neither party ran full GPU pruning. No independent recertification of earlier campaigns or physical interpretation follows.
