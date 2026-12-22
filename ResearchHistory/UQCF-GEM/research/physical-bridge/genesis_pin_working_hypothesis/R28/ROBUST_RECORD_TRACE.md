# F16 / Q02-R28-ROBUST-RECORD-TRACE — finite-error trace certificate and nonzero-quiet ambiguity

Proposed exact conditional finite-QM theorem and explicit counterexample, not adopted. [Prospective scope and disclosed analytic candidates](https://github.com/proteinfoldingengine/WetLabEngine/blob/28cb2178f1776a6184375df67f0e9307d05e0695/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ROBUST_RECORD_TRACE_SCOPE.md). Dependencies [248] [proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/d380020c0efbccc407217bba1c87194222d22123/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/GENERIC_RECORD_SPAN.md), [independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7947553612), [review-integrated parent](https://github.com/proteinfoldingengine/WetLabEngine/blob/bc6044be5541b970a74c4c022b5e83ff9c7d7a4f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md), [244–247]. Source: original pinned PR365 joint.py at 728d6aabd37a9768fd86a9e9d2c706f96b7740ac, previously audited in [248]; no original archive execution or new random campaign. The exact source model and its finite software residual are not independently calibrated physical data.

## 1. Question and supplied premises

In the [248] common finite-QM model, exact quiet zeros plus generic focus masses fixed the unread paired weight. Does this remain an identifiable consequence when quiet constraints are known only to finite accuracy? Can useful bounds survive without a particular orthogonal focus pair? Supplied, not derived: finite-dimensional quantum mechanics, B a logical density with a=9/14 on original x⊗n column, n=(z+x+u)/√3, E=P_z⊗O with Oz=0 and <n|O|n>=h=17/108, common isometry W, coherent 9D token v_q=vec((2P_q−I/3)/√3), and independently matched hypothetical finite data for one T=(I⊗√E)W√B. Norms of T and contractions are Hilbert–Schmidt. J=||T||², m_v=||(<v|⊗I)T||². Let S be the seven-dimensional quiet token span and R=S^⊥ the real Hermitian x,z symmetric/antisymmetric two-coordinate plane (complexified for the vector space). Write L=||P_ST||², J_R=||P_RT||², J=L+J_R. No source effect, physical receiver, measurement arrangement, actual calibration, dynamics, trigger or time is derived. Mathematical real coordinates require the same record geometry as [248].

## 2. Arbitrary finite-error data and signed trace certificate

For a finite spanning set of normalized quiet tokens ζ_j in S, let F_Q=Σ_j |ζ_j><ζ_j| and λ>0 any valid lower bound on its smallest restricted eigenvalue: F_Q≥λP_S. If each quiet mass is at most q_j≥0, then λ L≤Σ m_{ζ_j}≤Σ q_j and therefore L≤ℓ=Σ q_j/λ. Poor quiet conditioning enlarges ℓ; rank failure gives no such positive λ. This does not infer exact silence from approximate zeros.

For each normalized focus v_i write s_i=P_Sv_i, r_i=P_Rv_i=ρ_i u_i with ρ_i>0 and u_i a unit real residual direction. Let β_i=||(<u_i|⊗I)T||²=u_i^T H u_i, H=Re G positive semidefinite, G complex Gram of T restricted to R. If m_i in [m_i^−,m_i^+] (nonnegative), triangle and reverse triangle give

    b_i^− = (max(0, sqrt(m_i^−)−||s_i|| sqrt(ℓ))/ρ_i)^2
    b_i^+ = ((sqrt(m_i^+)+||s_i|| sqrt(ℓ))/ρ_i)^2
    b_i^− ≤ β_i ≤ b_i^+ .

This holds for arbitrary complex T: the inverse triangle applies to actual vector contractions, not directly to probabilities. Any real weights c_i with Σ c_i u_i u_i^T=I_R give J_R=Σ c_i β_i. Define c_i^+=max(c_i,0), c_i^−=min(c_i,0). Then

    max(0, Σ (c_i^+ b_i^− + c_i^− b_i^+)) ≤ J
    J ≤ ℓ + Σ (c_i^+ b_i^+ + c_i^− b_i^−).

(Signed upper must hold for realizable data; inconsistent intervals need not admit a solution.) At ℓ=0 and m_i=ρ_i²w these collapse to J=2w because Σ c_i=2. Any three distinct projective lines supply signed weights by [248]; degenerate/near-degenerate directions may fail or require large signed coefficients. If only two nonorthogonal lines span no I, no identification as [248]. No statistical confidence is inferred; m bounds and geometry must be independently justified.

## 3. Sharper positive frame bound

If c_i≥0 and Σ c_i u_i u_i^T=I_R, put M=Σ c_i m_i/ρ_i² and K=Σ(c_i/ρ_i²)|s_i><s_i| on S, κ=||K||. Stack all focus contractions multiplied by sqrt(c_i)/ρ_i. The R-part stack has squared norm J_R by the tight frame; the S-part has squared norm tr(K G_S)≤κL for PSD Gram G_S (equivalently sum of squared contractions). Thus |sqrt(M)−sqrt(J_R)|≤sqrt(κL). In particular, if M∈[M_−,M_+] obtained from the nonnegative coefficients and mass intervals,

    L + max(0,sqrt(M_−)−sqrt(κL))^2 ≤ J
    J ≤ L + (sqrt(M_+)+sqrt(κL))^2.

Eliminate unknown L∈[0,ℓ]. The upper is monotone, attained as bound at ℓ. The lower is minimized at L*=min(ℓ, κ M_−/(1+κ)^2): on the unsaturated interval it is M_−+(1+κ)L−2√(κ M_− L); in the saturated interval it is L and cannot be smaller. For κ=0 or M_−=0 the same expression gives L*=0. Hence the explicit uniform certificate

    L* + max(0,sqrt(M_−)−sqrt(κL*))^2 ≤ J ≤
    ℓ + (sqrt(M_+)+sqrt(κℓ))^2.

No global sharpness for the full model is asserted. Lower ≥ M_−/(1+κ) (including loose quiet constraints), so positive data can exclude silent alternatives, but this is not an intrinsic activation mechanism. At exact quiet zeros the interval becomes [M_−,M_+]; with exact [248] products it is {2w}. All quantities are invariant under common record-basis isometries, co-rotated real residual basis and permutation of data; no phase reader is selected. Existence of positive c is extra geometric condition: in 2D the doubled-angle unit directions must have origin in their convex hull (rank-one projectors have trace 1 and traceless part given by doubled angles); it is not guaranteed by three distinct lines. The signed result covers the other case. Example directions (1,0),(3/5,4/5),(4/5,3/5) have unique c=(2,25/7,−25/7); these amplify signed uncertainty. Duplicating a line can destroy the span.

## 4. Exact nonorthogonal calibration fixture and counterexample

Use [248] coordinates z,x,u and orthonormal real-Hermitian residual e1=(xz†+zx†)/√2, e2=i(xz†−zx†)/√2 (operators vectorized). Quiet set ζ of axes z,x,u and rays (x+u)/√2,(x+iu)/√2,(u+z)/√2,(u+iz)/√2 has rank 7; exact Gram entries follow (4|<p|q>|²−1)/3. A safe lower eigenvalue λ=1/tr(G_Q^{-1})=2/27; verifier independently confirms every leading principal minor of G_Q−λI positive. For focus directions u1=(1,0), u2=(3/5,4/5), u3=(3/5,−4/5), take q_i=(x+(u_i1−i u_i2)z)/√2. None of these lines is orthogonal to another. Tokens v_i=d+ρ(u_i1 e1+u_i2 e2), d=(v_x+v_z)/2, ||d||²=1/3, ρ²=2/3. Positive weights (7/16,25/32,25/32) satisfy Σ c_i u_i u_i^T=I and κ=1 since all s_i=d. For example if finite quiet upper data certify ℓ=w/16 and M∈[7w/4,9w/4], w=ah/48=17/8064, then J/w∈[15/8−√7/4,25/8]. This is an illustrative conditional error envelope, not measured or archived residual size. As ℓ and the focus intervals shrink to zero error, recover J=2w.

**Exact equal-data ambiguity with finite nonzero quiet masses.** Keep these very same seven quiet and three focus rays. Let L=w/32, k_±=−L±√(2Lw) = (7/32)w or (−9/32)w, h1=w−L/2−k, h2=w−L/2−3k/8. Both positive. On orthogonal record e1,e2,dhat=√3d choose complex amplitudes b1=√(h1/(ah)), b2=i√(h2/(ah)), bq=±√(L/(ah)), sign matching k. The real quiet-focus cross term g=ah b1 bq satisfies k=√2g, since k²=2Lh1. The source effect mass there is h1,h2,L; all cross terms except e1:dhat have zero real part. For every focus u_i=(s,t),

    m_i/ρ² = s²h1+t²h2 + L/2 + k s .

For s=1 or s=3/5 and corresponding t²=1−s², this equals w. Every quiet token contraction has m_ζ=L|<ζ|dhat>|², independent of the sign. In particular at least one quiet mass is strictly positive. Yet J=h1+h2+L=2w−11k/8, yielding J_+=435w/256 and J_−=611w/256. Neither equals 2w; all ten mass values agree. Trace ambiguity survives exact finite measurements of these products when the quiet zeros are relaxed. The source record geometry and same chosen finite set are preserved, but quiet-focus correlation is not independently fixed.

**Physical-admissibility control within supplied QM, not a native occurrence.** Let f be the independent quiet Hermitian x,u symmetric direction, orthogonal to e1,e2,dhat. Use each of e1,e2,dhat as a flag with W_j=(b_j z⊗n,0) columns, and f with W_f=(√(1−α)x⊗n,u⊗z), α=Σ |b_j|²=J/(ah)<1. Then W=Σ flag⊗W_j, W†W=I_2 exactly and E annihilates both columns of W_f. Both alternatives globally preserve information isometrically; same B population a gives the same masses for any permitted logical prior. The deposited verifier explicitly calculates 81×2 W, W†W, all ten selected products and J for three positive priors including a complex prior. These countermodels satisfy only the reduced paired products, not every old or new pointer marginal, likelihood, full post, or independently specified common physical writer. They are not themselves claimed as physical events. The comparison is between two hypothetical common writers each compatible with the same reduced finite data, not a change of W within one data set. Identity/silent W=f⊗(x⊗n,u⊗z) is isometric and produces all zero masses, ruled out only if positive focus data are supplied. Dropping the same-map condition decouples unread and selected records; dropping quiet rank reopens [247–248] hidden surplus.

## 5. Replay and strongest next step

Exact SymPy deterministic checks of the rational and radical construction, 348 assertions, two byte-identical outputs, SHA256 ecc77cd19e861aa386201e749b30415e556c802ef5d0b5459927da0a8a453a7a. Code independently calculates full contractions, not just supplied scalar formulas; tests positive and signed frame weights, quiet rank and certified λ, permutations/conjugation of residual coordinates, duplicate directions, PSD positive priors, isometric identities, same ten masses across both alternatives, exact limit, finite interval and silent control. This is author verification, not independent review. No new numerical campaign.

Supplied → derived: a spanning quiet frame with finite mass bounds plus common-record focus products constrains J robustly; exact nonzero quiet products may nonetheless leave an unobserved relative cross term, allowing distinct J under global preservation. This explicitly separates finite-evidence robustness from exact trace determination, without choosing an orthogonal focus reader. It does not derive a physical operation or independent matched records, and no previously archived numerical tolerance is treated as experimental calibration. Strongest falsifier: a single valid common-map instance violating either interval; or invalidity of any explicit equal-data isometry or trace calculation. Next test: ascertain whether an existing independently justified occurrence supplies the missing quiet-focus cross constraint or a sufficiently tight frame bound without choosing a new read, and recover actual original run coordinates/environment rather than claiming bitwise identity from the seed reconstruction. No C3, native trigger, security result, or R28 adoption.
