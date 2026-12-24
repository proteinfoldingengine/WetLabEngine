# A quantitative response floor without the additional extremal witness

**F16/Q02-R28-CALIBRATED-RESPONSE-FLOOR · proposed §5.6.80.3 companion to [276–278] · 24 December 2026 UTC.** Exact conditional robustness theorem, author verified; independent review pending. This extends [§5.6.80.2](https://github.com/proteinfoldingengine/WetLabEngine/blob/d9b9e0bf2d65a0fd52400491689d7b21582cbac8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silent_gram_tolerance/README.md) from exactly zero response to a continuous quantitative obstruction. [Prospective scope](SCOPE.md); exact parent working R28 bc09dac10880c33c6632d2ee08d938ab890e2a03. No new physical operation or actual occurrence is assumed or derived.

## 1. Domain and result

Use the reviewed six-slot 27D model, including singular coefficient matrices, with the same two faithful prior states B0=D−√3 X/7, B1=D−3X/7 (X=σ_x), and all thirty real-prior stock comparisons and both nulls. Work in the D-weighted complex 3×2 rows A0,R,U,A3,V,S, with a=9/14, b=5/14, D=diag(a,b), η=1/√3, F=ηS, τ=√15/7. Define

    G=U†U+V†V,
    W=22 R†R+66 F†F+21(R†F+F†R),
    T=W+G+A0†A0+A3†A3,
    K=(R+F)†U+V†(R+3F)/√3.

In particular ||A0||²=||R||²=a, ||A3||²=||S||²=b, Tr G=1, Re Tr R†F=0 (Frobenius norms); the real stock equations also give Tr T=24 and Tr(XT)=0. The full signed target is K=τ|u><x| and nulls are (3R/2+F)†A0=0 and (3S/2+ηR)†A3=0. We do NOT add [268]'s pure logical extremal stock witness. With any orthogonal rank-two pointer-plane projector P, put

    s² = ||(I−P)A0||²+||(I−P)R||²+||(I−P)U||²,
    γ = ||T−24D||op.

**Theorem:** every candidate satisfying the foregoing stocks, nulls and full K obeys

    γ + 260 s + 200 s² > 37/400.                     (1)

The full Gram-preserving case γ=0 therefore has **s>1/3000**. For either faithful actual prior and any fixed designated unit pointer normal z to P, the inherited diagnostic J_B satisfies

    J_B > 17/233280000000  (about 7.29×10^−11).       (2)

The explicit bound is conservative, not optimal, and is on positive response probability, NOT on a difference of probabilities between the two actual priors. In particular the inherited identity gives J_B0=J_B1=17/4032. Condition (1) without Gram preservation is just a mathematical premise-removal tradeoff, not an admissible global-information-preserving operation.

## 2. Exact geometry from the nonzero anchor

Assume the opposite of (1), so 0≤s≤(37/400)/260<1/2. The largest singular value of A0 is at least √(a/2)>1/2. Choose a unit w in ran A0 by applying A0 to its corresponding unit right singular vector and normalizing. Then ||(I−P)w||≤2s and Pw≠0. Form a new plane P' by taking span(w,y), where y is any unit vector in ran P perpendicular to Pw. The two planes share y; on its orthogonal two-dimensional complement the difference of their rank-one projectors has eigenvalues ±||(I−P)w||. Consequently ||P'−P||op≤2s. If s=0 take P'=P. This is a mathematical witness chosen from the admitted anchor, not a physical change or measurement.

Since (3R/2+F)†w=0, the projected harmonic P'(3R/2+F) has rank ≤1. Put Rhat=P'R, Uhat=P'U, Rperp=R−Rhat, Uperp=U−Uhat, δ=||Rperp||, ε=||Uperp||. The existing norms ||R||,||U||≤1 imply δ,ε≤3s. Also ||F||=√(b/3)<1/2, ||V||≤1. Choose a unit logical p in the kernel of P'(3R/2+F), and h perpendicular. As in the reviewed lower proof, adjust their arbitrary column phases so Q=[h,p]=diag(1,e^{iφ}) O, O=[[1,−t],[t,1]]/√(1+t²), initially allowing θ=arctan t up to π/2. All following matrices can be expressed in this basis; their unitarily invariant norms are unchanged. In this basis P'F_p=−3 Rhat_p/2. Set c=Re Tr Rhat†F. Since Re Tr R†F=0, |c|≤δ||F||≤δ/2.

Let What and Ghat denote W and G with R and U respectively replaced by Rhat and Uhat. Directly expanding the harmonic relation gives

    What_hh =22(a−δ²)+41||Rhat_p||²+66||F_h||²+42c
            ≥22a−22δ²−21δ.
    W_hh ≥ What_hh−21δ.
    W ≤ T ≤ 24D+γ I.

The second inequality follows from W−What=22 Rperp†Rperp+21(Rperp†F+F†Rperp); the first term is nonnegative. Therefore sin²θ≤(2a+γ+22δ²+42δ)/(24(a−b)). By δ≤3s and the assumed opposite of (1),

    γ+22δ²+42δ ≤ γ+198s²+126s ≤ 37/400.

The reviewed angular limit is therefore valid, including singular harmonic rank zero: 0≤tanθ≤.51. This justifies the finite chart without assuming a special logical alignment.

## 3. Transfer the frozen certificate slack to the almost-silent domain

For the five exact rational certificate pairs (H,Λ), α>0 and real scalar multipliers ℓ,m,n from [the reviewed verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/d9b9e0bf2d65a0fd52400491689d7b21582cbac8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silent_gram_tolerance/verify_lower.py), pick the interval covering t. Set H'=e^{-iφ}H. Let Khat=(Rhat+F)†Uhat+V†(Rhat+3F)/√3. For Rhat,Uhat in P', the identical two-square completion and rowwise positive matrix inequalities apply to these projected arrays even though **their stock equations need not hold**:

    2 Re Tr(H'†Khat) ≤ α Tr Ghat + ℓ||Rhat||² + m||F||²
                          +2n c+Tr[Λ(What+Ghat)].

The rational verifier here independently checks all five certificate matrices, angular gap and bounds ||H||F<6, 13/20<Tr Λ<1 (Λ≻0, hence ||Λ||op<1), |ℓ|<13, |n|<5. This inequality thus does not rely on projecting an exact solution to another exact solution. In fact Tr Ghat≤1, ||Rhat||²=a−δ², 2n c≤5δ and, since Ghat≤G,

    Tr[Λ(What+Ghat)] ≤ Tr(ΛT)+21δ
                       ≤24 Tr(Λ Q†D Q)+γ Tr Λ+21δ.

The first estimate uses |Tr(Λ Rperp†F)|≤||Λ||op δ||F|| and the nonpositive term −22 Tr(Λ Rperp†Rperp) in What−W.

The signed matrix changes by at most

    ||K−Khat||F ≤ (||R||+||F||) ε + ||V|| δ/√3
                 ≤ (3/2)ε+δ ≤ (15/2)s.

Here the additional term Rperp†Uhat is exactly zero since the two pointer ranges are orthogonal. In the rotated logical frame the same norm bound holds. Consequently

    2 Re Tr(H'†K_target') ≤ α+ℓa+mb/3+24 Tr(Λ Q†D Q)
                              + γ Tr Λ + 168s+117s²,

since 2||H||F||K−Khat||F≤90s, 26δ≤78s and 13δ²≤117s².

The *strict* reviewed rational quadratic gap with γ_c=37/400 asserts precisely

    2 Re Tr(H'†K_target') > α+ℓa+mb/3+24 Tr(Λ Q†D Q)+γ_c Tr Λ.

The verifier checks it without floating-point arithmetic for every t in all five closed intervals. Since Tr Λ>13/20, 168s+117s²≤(260s+200s²)Tr Λ. The hypothesized γ+260s+200s²≤γ_c contradicts that strict gap. This proves (1) on the entire declared complex domain; no sample, optimization or prescribed process. All operations in the proof (rotated plane, dual test and projection) are mathematical constructions. For exact Gram, 260/3000+200/3000²<37/400, proving s>1/3000. The same argument retains the previously established γ>37/400 at s=0.

## 4. Translate to the actual diagnostic, not a new receiver

In the original model the selected tag-0 effect is J_B=(17/108)Tr(G00 [M(B⊗zz†)M†]00), with G00=diag(1,22,1)/24 and the identical fixed six-row cut; see [268](https://github.com/proteinfoldingengine/WetLabEngine/blob/842ae66bddf3ef35a3831f484481f92946a51c3b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ACTUAL_PRIOR_SILENCE.md). Using the common pointer coordinate convention (conjugate z if rows are transposes), write the weighted rows as A0,R,U. The unweighted rows are each weighted row times D^{-1/2}. Thus

    J_B ≥ (17/2592) λ_min(D^{-1/2} B D^{-1/2}) s².

All diagonal tag0 weights are at least one. The two whitened matrices are I−(2/√15)X and I−(2/√5)X, respectively, each with min eigenvalue strictly greater than 1/10 (compare squares to (9/10)²). Hence exact Gram implies J_B>17/(25920·3000²)=17/233280000000. No minimum is asserted to be attained at this bound. The formula is invariant under common pointer unitary (transform the designated pointer as well); change logical coordinates together with D, K and the priors. A zero response when Gram or signed phase is removed remains possible, as the frozen control constructions show. Distinguish positive internal readout probability from distinguishing the two prior states, an accessible physical record, or a native occurrence.

## 5. Controls and next falsifier

The first verifier implements rational matrices and polynomial minima with Python's standard library independently of the earlier SymPy implementation. The second reconstructs the inherited 27×6 coefficients and exact effect comparisons (SymPy) for the identity and two published adverse constructions, checks both faithful priors, every stock, both nulls, full K, exact Gram, projected leakage, actual J_B and pointer covariance. The signed-phase-removal control passes Gram and 30/30 but fails exact K; the Gram-removal control passes K and 30/30 but fails Gram. Neither meets the full domain. An explicit rational complex plane example establishes projector movement and projected null identities; adverse constants are rejected. No stochastic campaign, seed, extrapolation, C3, new witness, empirical validation or cryptographic-system test.

Falsifier: any fully specified admissible row sextuple (or a failure of any inequality) satisfying the domain with γ+260s+200s²≤37/400; at exact Gram and either actual prior, J_B≤17/233280000000. The strongest next test is a sharper estimate of the actual receiver probability minimum or a proof of positive **difference** for some intrinsically available existing relationship. Identity is a direct obstruction to forcing a difference of these two particular scalar responses. We have not derived the supplied full signed calibration, actual receiver, occurrence, time or interaction from existing relations. The adopted edition and main branch remain unchanged.
