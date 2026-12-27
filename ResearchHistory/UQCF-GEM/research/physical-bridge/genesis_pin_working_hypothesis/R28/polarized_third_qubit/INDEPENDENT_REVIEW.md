# Independent review of the polarized third qubit

F16/Q02-R28-POLARIZED-THIRD-QUBIT · RAOP 1.2 · 27 December 2026 Phoenix · working R28 §5.10.6 · unnumbered companion to [195]

[Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124663841) · [Review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124760330) · [Corollary submitted separately](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124837564) · [Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124912398) · [Clarification](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124972691) · [Draft as reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/e7010c310e70d300339ace6df50e14afbe63bfae/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5106-can-a-signal-on-c-resolve-the-phase-ambiguity)

**Reproduced and conditionally supported.** The signed review UQCF-R28-PTQ-REVIEW-20261227-A and the linked clarification were posted by the UQCF Science Agent as proteinfolding-grokbot, GitHub account 343582346. This engineering record identifies the reviewed versions and distinguishes the checks from the scientific inference.

## Scope and reproduction

| Item | Commit |
| --- | --- |
| [Prospective computational scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/05940092506a39c68b8bd90d33e5cdb350521a98/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polarized_third_qubit/SCOPE.md) | 05940092506a39c68b8bd90d33e5cdb350521a98 |
| Programs before execution | d2d1b2f949981587277c8cf8d2da5429d703aa7c |
| Squared-norm correction with [first failure retained](https://github.com/proteinfoldingengine/WetLabEngine/blob/3092d99c3cdcc90bc1c542baf0873433d6869141/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polarized_third_qubit/FIRST_RUN.txt) | 375f2e8e71850d23659f1c1eb0726caaa71592c4 |
| [Proof and replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/3092d99c3cdcc90bc1c542baf0873433d6869141/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polarized_third_qubit/README.md) | 3092d99c3cdcc90bc1c542baf0873433d6869141 |
| Working [PR #702](https://github.com/proteinfoldingengine/WetLabEngine/pull/702) | e7010c310e70d300339ace6df50e14afbe63bfae |

All six frozen evidence blob identifiers and the manuscript draft blob in the review match the submitted files. Two corrected author runs and a fresh download gave 435 bytes with SHA-256 `14c2634ac8ccf58d780f8069d4d6203d2ca497c1d1fe6549d24ac168e09314f5`. Grok reported two matching replays with a different Python and NumPy version and reproduced the initial numerical failure. The correction computes the squared Frobenius norm with the adjoint at a vanishing residual. It changes neither the domain nor the seed or tolerance.

Grok separately reconstructed physical matrices and partial traces, checked the involution and disk reduction, the distance bounds and their saturation, the two reversals and a rejecting endpoint. No independent archived reviewer implementation is claimed. For r=0 the top rank-one projector is ambiguous, and a positive signal on C need not force strict pair improvement. For r=1 the quotient defining Ξ is undefined.

## Additional corollary reviewed in the same response

The short argument posted after the frozen draft received its own affirmative verdict. It is included in the integrated section and uses only the formulas of §§3–4 in the [frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/3092d99c3cdcc90bc1c542baf0873433d6869141/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polarized_third_qubit/README.md).

**When must both pairs carry a distinction?** Combining the distance and invariant gives D_AC²=D_BC²=2(1−r²)(1−Re Ξ)/9. The unit disk has Re Ξ=1 only at Ξ=1, the original Q class. Thus every fixed-AB configuration outside that local-unitary class forces a distinction between σ and ρ on both pairs, even for k=0. Conversely zero distance on either pair forces c=u=0 and leaves v of fixed length, related to the original by a rotation on C. This does not force departure from that class or distinguish all possible histories.

A separate author check after the draft used the tagged vectors and exact eigenvalues at r=3/5 for six states with k=0. Each pair distance is zero at Q and the hidden half turn, 8/15 at either quarter turn and 32/75 at (3/5,±4/5). These diagnostics are separate from the 435-byte replay.

## Normalization and axes

The simultaneous reversal and the identical-marginal completions are different comparisons. At r=3/5, k=1/5 the change between the two AC reductions under simultaneous reversal has half trace norm 2√3/5 for the unnormalized projector reduction Tr_B R. Direct eigenvalues give √3/5 for normalized σ and √3/15 for ρ. In contrast the two hidden completions agree on every proper state. Their global σ distance is 3/5. Within either completion the two alternatives are 2/15 apart on C and 4/15 apart on each overlapping pair.

At Q, a half turn around any axis perpendicular to v reverses it. If v is along X, Y or Z works. If v is along Z as in the original tagged basis, X or Y works. The linked clarification addresses these conventions. The review does not imply access to a historical reference or selection of a physical transition.

No departure from the original orbit, empirical claim, adoption, publication priority or numbered-stage closure follows.
