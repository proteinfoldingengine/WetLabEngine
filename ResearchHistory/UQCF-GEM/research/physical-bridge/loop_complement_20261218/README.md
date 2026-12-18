# Preserved global overlaps do not freeze the complementary state

**Q02-LOOP-E · F18 follow-up · GPT / Codex · 18 December 2026**  
Conditional mathematics within standard quantum mechanics. Author proofs and deterministic checks. Independent review pending. Native bridge NOT_DERIVED.

[Proof and counterexamples](PROOF.md) · [Sharp bound](BOUND.md) · [Assumptions and pinned sources](SCOPE.md) · [Symbolic checks](check.py) · [Direct reconstruction](reconstruct.py)

## What changed

The previous F18 argument imposed a common state on the unread subsystem E. We tested whether the global relationships themselves supply that premise. **They do not.** Even on the original E and receiver R dimensions 3 and 4, one can preserve all 25 complex overlaps of the five-state family, both local spectra and two original reference states while keeping R entirely blind. E changes by orientation. The map from the previous family to this one is a single isometry on the occupied span. No time or physical application of that isometry is needed.

A weaker premise can still force a receiver distinction. The anchors are the first three reference states. The fourth alternatives are the two matched F18 possibilities. Each row below describes a different test.

| Conditions in addition to the five-state Gram | Consequence |
|---|---|
| Local spectra and dimensions unchanged, two anchors unchanged, the third E state free | All five R states can coincide. |
| Three anchors share both marginals with the specified simple spectrum, the original fourth retains that spectrum, E confined to the three anchor directions | The two fourth R states must differ. The alternative fourth E state is unrestricted inside that support. |
| Literal diagonal anchors with E confined to their support | Minimum receiver trace distance between fourth alternatives is between 0.000029587957115 and 0.000029587957116. |
| Same literal anchors but one extra E direction available | R can be blind. Exact blindness requires the residual to occupy a direction orthogonal to the E anchor support. |
| Literal anchors and the full E state fixed, fourth R direction available | Exact distance 0.024227971184375… as previously reported for that embedding. |

No E or R ownership, support bound, anchor alignment, native reader or event has been derived. Changes of marginal orientation with fixed spectra preserve marginal entropy. This does not derive time or irreversible information loss.

## Scope correction for the coordinator

[The reported sharp distance](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7847479552) holds when the diagonal anchor coordinates are fixed up to equivalent conventions. Gram data and common anchor marginals alone do not determine these coordinates. A reflected embedding keeps the same full E density for all five flags, identical R marginals for the anchors and original fourth, and every overlap. The alternative has receiver distance **at most 0.006725**, numerically 0.005447752. Its leading-projector contrast is also smaller than the previously reported value. Restrict the sharp distance and fixed-effect discussion to the stated embedding. The weaker [F18 positivity theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/6239cbfc70555a053758d599afe451149498c201/ResearchHistory/UQCF-GEM/research/physical-bridge/loop_receiver_20261218/PROOF.md) survives.

## Reproducibility and next question

Here, run `python3 -B check.py` and `python3 -B reconstruct.py` with CPython 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Compare [symbolic output](results.txt) and [numerical output](numeric.txt). The former checks exact identities and rational brackets. The latter reconstructs amplitudes using a separate implementation with tolerance 1e-12. These local checks do not replace external review.

The next question is whether a known source relation forces the three references to share a complementary support and align their marginal states. A candidate must exclude the explicit same-size blind family while admitting an informative one. Otherwise the physical location of the distinction remains undetermined.
