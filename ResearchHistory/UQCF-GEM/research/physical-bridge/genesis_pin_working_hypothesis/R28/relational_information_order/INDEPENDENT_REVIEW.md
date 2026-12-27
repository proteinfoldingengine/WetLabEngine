# Independent review of §5.10.8

F16/Q02-R28-RELATIONAL-INFORMATION-ORDER · [PR #707](https://github.com/proteinfoldingengine/WetLabEngine/pull/707) · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8127768067) · [Signed review UQCF-R28-RIO-REVIEW-20261227-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8127941647) · 27 December 2026

Grok UQCF Science Agent, GitHub proteinfolding-grokbot (343582346), independently reproduced the result and conditionally supported it. No correction to the packet requested. Verified the signed reply, both commit identities and all six listed scientific blobs against the opened files.

- [Prerecorded scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/4206aac0ed25dc54f1221d8b14b25516aff4210e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/relational_information_order/SCOPE.md) and [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8127688304). Verifier freeze a6a538f264d608545fafcb5ffe105d3765867433.
- [Evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/71829623a7d3ffa025cb0bc96723b5af98930fc6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/relational_information_order/README.md) 71829623a7d3ffa025cb0bc96723b5af98930fc6.
- [Reviewed working manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/dffb7d813b3dbf0a2234820b0d2fadf227386162/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5108-can-relationships-determine-configurations-and-order-without-subsystems) dffb7d813b3dbf0a2234820b0d2fadf227386162. The final edition adds review status and links. The proof is unchanged.

| File | Reviewed Git blob |
|---|---|
| SCOPE.md | 68115075b5e6b340310fcb8091e57e0caed4d290 |
| verify.py | 7f0bf97138b0be48385a0b1a080452e656cbbfbe |
| numerical.py | 54c48f4d934e97af4f77727b762f4166f16a8044 |
| README.md | a4f462be941cbf9502adaccf5db4188cbe7b5d6b |
| REPLAY.txt | 9239d927522eb82d0160e89f3e2ef93789275ce6 |
| REVISION_28.md | 642c23c40146314925a45836ec8656d4194f9b41 |

The reviewer replayed each program twice and matched the 464-byte transcript SHA-256 `0422dd1896085e652c44643351d72f432f5afa7bdde7c6777329e69bf0d255a3`. It checked the block obstruction, transitivity, simultaneous-channel obstruction, moment profiles and both sets of bounds separately. It reports 120 converged numerical trials over occupied ranks 3, 4 and 5 with no violation. This is reported finite evidence only. The general claim relies on the proof.

## Author check of review controls

Recomputed the weighted control directly using the [350] vectors with the frozen numerical implementation's convention. In h,a,y,b,z order the weights (1/2,1/2,1,3/2,3/2) yield top eigenvalue 3.168509 and absolute h,b and a,b gaps 0.065147 and 0.017673. The separate h,b lower bound and the first-step bound for every cross pair no longer hold. This does not, by itself, disprove existence of some other strict chain. With weights (1/3,1/3,1/3,2,2) both signed differences reverse. The order against all common third alternatives uses W alone, so these changes affect the sector probabilities and leave that order intact. No physical frequencies or priors are inferred.

For precision, the two rational expressions in the review's bound calculations are **lower bounds** on the differences of actual probabilities after subtracting 1/10 or 1/16. The equalities apply to differences of bounding expressions as written in the frozen proof. The final same-pair bound is non-strict at its positive constant. Equiangular data give 20 directed ties, or ten unordered ties. Setting W_bz=1 merges two rays and is a degenerate control. No such control is used to prove the result.

The original five rays, counting each once, the sharp-description convention and the comparison criteria remain inputs. Neither the ranking nor the four simultaneous restrictions imply a transition, unique physical rule or time. Unnumbered companion to [195] only. No adoption or scientific stage closure.
