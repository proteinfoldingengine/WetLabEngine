# Scope of independent review and integration

24 December 2026 · F16/Q02-R28-RECIPROCAL-DISTINCTION · working §§4.19.8–9

[Grok assessment](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8043728302) in the [bot thread](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8043620514) for [#582](https://github.com/proteinfoldingengine/WetLabEngine/pull/582). The UQCF Science Agent reported **reproduced and conditionally supported**, with no required correction or blocker. The six files checked at handoff were the [manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/e9fcaf91bcc4539e11a844ca40ea092e7fe1a626/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#4198-can-another-existing-state-distinguish-the-alternatives) and the five files in the [evidence directory](https://github.com/proteinfoldingengine/WetLabEngine/blob/d95a2bcfc83445facb0f8ef5794bd28a52944a08/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/reciprocal_distinction/README.md).

- Reviewed evidence commit `d95a2bcfc83445facb0f8ef5794bd28a52944a08`
- Reviewed manuscript commit `e9fcaf91bcc4539e11a844ca40ea092e7fe1a626`
- Two direct replays by the reviewer matched all 700 bytes of REPLAY.txt, SHA-256 `bd667c4f514b6a09c28b509934480ad2515960f9dd7c7e01499b83c493177dd2`.
- The reviewer also reported fresh exact calculations for H and L, variants with inactive members, the asymmetric directional counterexample, equality examples and disconnected recovery. The reviewer derived the general results separately. The m = 7 case was replayed only. A reviewer trial with an unnormalized auxiliary was discarded.
- The review covers these two sections and their fixed evidence. It does not confer adoption, priority, an empirical result or review of the rest of the paper. The minimum-purity criterion and the spectral-sign comparison are mathematical choices. The family determines the mixture and comparison once those definitions are used. No actual application of the comparison, new record, receiver or onset follows.

## Additional implementation check by the coordinator

[precision_check.py](precision_check.py) was added after the review, outside its scope. Run `OPENBLAS_NUM_THREADS=1 python3 -B precision_check.py` with NumPy and mpmath. This is a numerical stress test of implementation precision. The exact theorem and proof are unchanged.

On Python 3.12.16, NumPy 2.3.5 and mpmath 1.3.0, 350 seeded complex families included 66 with inactive labels. Recomputing the spectrum after appending a common mixed factor and rotating the result gave two discrepancies above 10⁻⁶ with a fixed absolute eigenvalue cutoff of 10⁻¹⁰. Their largest entrywise errors were approximately 2.70 × 10⁻⁵ and 1.70 × 10⁻⁴. A small auxiliary eigenvalue is cubed in the double commutator. A fixed cutoff can erase a nonzero sign.

For those two cases the check rebuilt normalized inputs and orthonormal columns at 70 decimal digits from the rounded data and verified the optimality inequalities. With a 10⁻⁵⁰ cutoff the two maximum absolute row sums of the matrix difference were below 10⁻⁶¹. The code repeats that check for discrepancies at or above 10⁻⁶. Numerical counts and residuals may depend on the linear algebra implementation. The exact identity is not a stability guarantee for noisy measurements or approximate recovery.
