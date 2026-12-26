# Pairwise fidelities do not determine the receiver calibration correction

**F16/Q02-R28-PHASE-SENSITIVE-ENSEMBLE-CALIBRATION · conditional finite quantum mechanics.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/010646b25aa973ed6fc544f145c445701998e5a2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/phase_sensitive_ensemble_calibration/SCOPE.md). Extends [the ensemble-mismatch score theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/081ca0478f847b42af9f6364e12078d10c117dba/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ensemble_mismatch_receiver/README.md) and its [scoped review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8071065415), which does not review this packet.

## Exact reduction

Supply two orthonormal pairs a₁,a₂ and b₁,b₂ of pure preparations in one finite complex space. Pair membership is part of the test, not a physical factorization. Define P and Q as their rank-two projectors and H=Q−P. The previous score's worst-case ensemble mismatch is T=||H||₁/2, rather than the trace distance between normalized pair averages, which is T/2.

Let Cᵢⱼ=⟨aᵢ,bⱼ⟩, S=Σ|Cᵢⱼ|², K=|det C|². The four-state Gram matrix is [[I,C],[C†,I]]. It is positive if and only if C is a contraction, by its Schur complement. Any such Gram matrix is realized in complex dimension at most four. If λ₁,λ₂ are the two eigenvalues of C†C, the possibly nonzero eigenvalues of H are ±√(1−λᵢ). To see this, use the singular vector bases to reduce the Gram product with the sign matrix diag(−I,I) to two 2×2 blocks. Their eigenvalues away from zero coincide with those of H by the AB/BA identity. Eigenvalue zero contributes nothing to T, including at λᵢ=1. Hence

    T² = 2−S + 2√(1−S+K).

Within-pair overlaps are zero. The remaining pairwise fidelities fix S but do not fix K. Write p=|C₁₁ C₂₂|, q=|C₁₂ C₂₁| and k=Re(C₁₁ C₂₂ overline(C₁₂ C₂₁)). Then K=p²+q²−2k. The real cyclic overlap product k is invariant under rephasing the rays, conjugation and swaps within either pair. Interchanging the two pairs also preserves k and T. It is a collective invariant in this model. The equivalent scalar Tr(PQPQ)=S²−2K would also calibrate T if independently known. This identity grants neither access to the scalar nor an actual device able to measure it.

## Sharp overlap-only interval

Assume dimension four or greater is available, or is unconstrained. A nonempty set of completions requires S≤2 and

    K ∈ [(p−q)²,(p+q)²] ∩ [S−1,∞).

The first interval is exactly the determinant range of the independent complex phases, since the sole phase combination in the cross determinant varies continuously and freely (if pq=0, it is a point). The second is exactly the positive-Gram condition once S≤2: the eigenvalues of C†C are nonnegative, and their sum is S and (1−λ₁)(1−λ₂)=1−S+K. Both would have to exceed one to satisfy the product sign while violating contraction, which S≤2 excludes. The constructive Gram realization proves attainability at every point in the intersection. Apply the increasing expression for T to both endpoints to obtain the exact interval. For an unknown phase a conservative bound for the previous receiver score is the upper endpoint; a lower endpoint alone cannot justify a calibration budget.

If the ambient dimension is externally limited to at most three and the data are feasible there, the Gram rank condition forces λᵢ=1 for at least one i, and therefore K=S−1 and T=√(2−S). A one-edge-zero check likewise removes phase dependence even without a dimension restriction. Neither constraint is derived from the full-dimension pair data.

## Exact discriminating controls

All four cross magnitudes may equal 1/3. Compare C=(1/3)[[1,1],[1,1]] and C=(1/3)[[1,1],[1,−1]]. Both Gram matrices are positive definite and rank four. All six pairwise fidelities are identical, and all four preparation rays are distinct. The mismatch is 1+√5/3 in the first realization and 2√7/3 in the second. The difference is therefore not explained by a dimension increase. Changing the last entry to i/3 yields an interior completion. At equal magnitudes 3/5, the same-sign endpoint is infeasible, and positivity clips the exact lower endpoint to √14/5. Feasibility fails altogether for equal magnitudes 3/4. Orthogonal subspaces give T=2 and identical subspaces give T=0.

For any fixed preparation realization, max over unrestricted effects 0≤F≤I of |Tr(FH)| is T. A projection onto the positive spectral support attains it. A supplied binary flag isometry ψ↦|+⟩√Fψ+|−⟩√(I−F)ψ retains global information. This is a mathematical extremum across hypothetical effects, not an assertion about a fixed calibrated parity effect or source correctness. A constant effect gives zero signed excess even when T is positive.

[Exact verifier](verify.py) and [replay](REPLAY.txt), SHA-256 `9b0300b5c80d1977df19a22b62e28a197e4f98943253b541b83ca721c9a9b902`. The tests use exact SymPy arithmetic to check Gram positivity, characteristic polynomial, endpoint phases, phase and pair relabeling, dimension loss, and the determinant/trace-product identity. No experimental data or numerical sweep. Next physical test: independently acquire the single collective scalar or certify a dimension bound contemporaneously, together with verified all-attempt counts and receiver/source success semantics. Without either, use the upper endpoint in this orthonormal-pair model. Outside that model the earlier general trace-norm bound remains, and this interval is not asserted.
