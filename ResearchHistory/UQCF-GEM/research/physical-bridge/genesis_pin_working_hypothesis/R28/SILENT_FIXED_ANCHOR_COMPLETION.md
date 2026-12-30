# F16/Q02-R28-SILENT-FIXED-ANCHOR-COMPLETION
RAOP v1.2 · 23 Dec 2026 UTC · exact conditional reduction and adverse control · author replayed; independent review pending; working manuscript only.

## Question, dependencies and correction

In the supplied finite-QM six-slot 27D embedding of [268–271], can silent feasibility with fixed anchors be checked without searching the full complex receiver rows? Scope b150e631300315245bda19c03ea0eedb297502db, original unfrozen working draft 1c2267ecde4b81a32d9200c39bdeb678726eebe3, correction scope 133087fed52001e769ca825ee5fefe5c88443534. Evidence [268] 842ae66bddf3ef35a3831f484481f92946a51c3b, [269] 35ddf21f071a31d9e44c50be4c280573e0f82b06, [270] bd9ec53f4b3bb6611fec811ad557b202a2b56776, [271] c9e514d0d5486b0d6b6182f79d0ca7122f4cd731 (independent exact-version disposition #284 comment 7999190599). The initial draft suggested two PSD blocks would suffice for the full original data. Direct reconstruction found an omitted stock condition. The draft is superseded by the proof below; the reviewed necessary [271] bound is unaffected because it used necessary consequences only.

**Result:** the two blocks characterize a **relaxation**, not a proved full criterion. The full fixed-anchor system is equivalent to a complex 2×2 splitting matrix T, its PSD residual, and two real trace equations on the residual orientation. When both anchor combinations have full column rank, the remaining orientation is only a unit-circle phase (or absent). An explicit 2×2 real affine-circle feasibility test determines whether any given T admits full completion. A synthetic reduced kernel using the actual signed target and actual two priors has a unique reduced completion that violates both extra stocks. This does not establish an admissible inherited silent example or prove that the original anchor domain has a reduced-feasible/full-infeasible point.

## 1. Exact original stocks: an additional collective condition

Use the row convention R_i (3×2), i=0,…,5; logical columns labeled x,u; τ(M†E_ij M)=R_i†R_j. Let η=1/√3, P_i=E_ii, J=E_24+E_42, and H_H=E_15+E_51, all zero-based slots. The actual faithful priors are B0=[[9/14,−√3/7],[−√3/7,5/14]], B1=[[9/14,−3/7],[−3/7,5/14]]. As in [270], reconstruct H_j=18 V†(P_{t_j}⊗I₃)V from the original 27D V and the fifteen rays (z,x,u, then each pair's real ± and imaginary ± superpositions). Direct exact expansion gives six mean generators P1,P5,H_H,P0,P3,P2+P4. Denote the means of each subsequent four H by m_k, k=3,7,11, and signed matrices
- F3=(3/2)E10+ηE50,
- F7=(3/2)E53+ηE13,
- F11=(3/2)(E12+E45+η(E41+E52)).
Let s_k=(−1,−1,+1), j_k=(0,0,ηJ) for these blocks. Then
H_k=m_k+j_k/4+(F_k+F_k†)/2;
H_{k+1}=m_k+j_k/4−(F_k+F_k†)/2;
H_{k+2}=m_k−j_k/4+s_k i(F_k−F_k†)/2;
H_{k+3}=m_k−j_k/4−s_k i(F_k−F_k†)/2.
In particular the real-pair minus imaginary-pair sum of the x/u block is ηJ, not zero. The first three obey H0=P1+P5+ηH_H, H1+H2=4H0+P1+P5, H1−H2=3(P1−P5). The subsequent four-means are m3=P0/4+(9/4)P1+P5+(3/2)η H_H, m7=P3/4+P1+(9/4)P5+(3/2)η H_H, m11=(P2+P4)/4+(9/4)(P1+P5+ηH_H). These identities give both inclusion directions: the real Hermitian span of the fifteen test stocks has dimension 13, as the six means, six signed harmonics and J are linearly independent (even over complex numbers). Requiring each original stock mean Tr(B_i τ(M†H_jM)) to match its inherited value, together with the already-required full signed complex matrices, is therefore equivalent to preserving the six mean generators and both **additional** means Tr(B_i τ(M†JM))=0 because τ(J)=0. The exact verifier checks all identities, matrix ranks and the original target, not observations sampled from the same formula.

## 2. Fixed anchors and exact full criterion

Fix R0,R1,R3,R5 satisfying their inherited diagonal and cross mean stocks and full null F3,F7. Fix a two-dimensional plane L containing columns of R0,R1. Any silent candidate can be embedded in such an L; the faithful selected diagnostic vanishes iff the selected pointer is orthogonal to the common column span of R0,R1,R2. The plane is a candidate variable, not a prescribed receiver. Set C=P_L(R1+ηR5), E=R5+ηR1, K=2η|u><x|, and
H=24I₂−22(R1†R1+R5†R5)−21η(R1†R5+R5†R1)−R0†R0−R3†R3.
For X=R2∈L, Y=R4∈C³, the full signed F11 condition and logical Gram give
C†X+Y†E=K, X†X+Y†Y=H.
The mean of P2+P4 follows: Tr(B_i H)=1 by anchor stock means, and both omitted J means are
Tr(B_i(X†Y+Y†X))=0, i=0,1.
No other stock is omitted by §1.

Put A=C†C, B=E†E. For any T=C†X, set Z=K−T, with Moore–Penrose pseudoinverse superscript +. Full feasibility is exactly the existence of T satisfying the support conditions AA⁺T=T and ZB⁺B=Z, and
S=H−T†A⁺T−ZB⁺Z† ⪰0,
together with residual factors D_x,D_y satisfying
D_x†D_x+D_y†D_y=S,
Re Tr(B_i (X0+U D_x)†(Y0+V D_y))=0 (i=0,1).
Here X0=C A⁺T, Y0=E B⁺Z†; the orthonormal-column frames U,V span L∩ran(C)^⊥ and ran(E)^⊥ respectively (V in this paragraph is a residual frame, not the 27D embedding). The sizes are (2−rank A)×2 and (3−rank B)×2. Necessity follows by subtracting the least-column-Gram solutions: the slack lies in these two orthogonal complements; mixed within-row Gram terms vanish. Conversely choose X=X0+U D_x, Y=Y0+V D_y: support restores the exact signed equality, residual Gram restores H, and the two real constraints restore precisely the extra original mean stocks. This proves iff, including all rank-deficient cases, without assuming invertibility of M. It replaces six complex columns by a 2×2 splitting and a constrained small residual factor. For rank-deficient anchors residual orientation may still require solving a genuine coupled quadratic problem; no convex equivalence claimed.

## 3. What two PSD blocks really prove

If the two cross mean equations are dropped, existence of X,Y is equivalent to there being T and Hermitian Q with
[[A,T],[T†,Q]] ⪰0, [[B,Z†],[Z,H−Q]] ⪰0.
Necessity is their actual Gram matrices with Q=X†X. For sufficiency use generalized Schur complements. Both support conditions follow; Q≥T†A⁺T and H−Q≥ZB⁺Z†, hence S≥0. If either rank is below two, total residual dimension 5−rank A−rank B≥2, sufficient for any PSD 2×2 Gram by factorization. If both ranks are two the residual dimension is one. For S positive definite, replace T by T+tI₂ continuously (automatic supports). The trace of S(t) tends to negative infinity as t→∞, because its quadratic coefficient is −Tr(A⁻¹+B⁻¹)<0. At the first exit from positive definiteness S(t) is PSD singular by continuity, hence rank≤1. At that new T a residual exists. If S already has rank≤1 no movement is needed. This proves exact relaxation feasibility, not pointwise rank-two completion for a given T. Moving T need not preserve the omitted cross means.

## 4. Full-rank reduction to a real phase circle

If rank A=rank B=2, X=X0 and Y=Y0+n r for a unit n∈ran(E)^⊥. Necessarily S=r†r and rank S≤1. If S=0 set r=0 and test the two means directly. For rank-one S choose any row s with s†s=S; all rows r realizing S are r=e^{iθ}s (proof: nonzero rank-one factors have the same row direction and norm). Define z_i=Tr(B_i X†n s), d_i=−Re Tr(B_i X†Y0). The conditions are exactly
[Re z_i, −Im z_i] (cos θ,sin θ)^T=d_i.
With real 2×2 coefficient L_c and d vector, reject inconsistency. For rank2 accept iff the unique solution has Euclidean norm exactly 1; for rank1 accept iff the least-norm solution has norm ≤1 (orthogonal free line intersects the unit circle); for rank0 accept iff d=0. This also covers complex phases, any choice of s,n, and degeneracies; choosing different frames rotates the phase variable but does not alter feasibility. The full criterion still quantifies over T, so this is not an SDP or a claim of a unique calibrated completion. Simultaneous pointer-coordinate unitary changes preserve all equations, traces and plane membership; logical relabeling must transform the supplied B_i and K jointly.

## 5. Decisive controls

1. Rank-removal example: C=E=[z,x], K=0,H=I₂. T=0 gives S=I₂ (rank two); T=diag(1/√2,0) gives S=diag(0,1) and a concrete reduced completion. Its extra mean is nonzero, illustrating why this move alone does not certify full calibration.
2. Rank-deficient support: C=E=[z,0] and K=diag(0,1) violate the forbidden corner of the support constraints. A separate rank-deficient construction with two residual dimensions achieves S=I and both cross means zero.
3. Real phase circle: direct complex residual examples check both prior trace equations independently at the four cardinal phases; separate exact controls cover rank 0/1/2 and inconsistent affine systems.
4. **Synthetic kernel with no full completion:** choose C=[z,x], E=[x,z], actual K=2η|u><x|, H=η²I₂. These are abstract kernel data, not claimed to be legitimate inherited anchors. A=B=I₂. For any reduced solution Tr H ≥ ||T||_F²+||K−T||_F²=2||T−K/2||_F²+||K||_F²/2=2||T−K/2||_F²+2η². Equality forces T=K/2 and no slack. Unique reduced X=C K/2, Y=E K†/2 satisfy K and H. Yet X†Y+Y†X=η² σ_x and actual prior cross means are −2η²√3/7 and −6η²/7, both nonzero. Thus dropping the equations is not a universally valid kernel completion method. This control uses actual K and both actual priors but does not assert admissible original anchor stocks. A common complex pointer rotation checks coordinate independence.
5. Inherited identity and frozen M0 from [268–271]: actual all fifteen means, logical Gram and both null signed matrices checked directly; identity passes all signed matrices but has selected span rank3, M0 is silent but fails F11. Fix their own anchors, choose L from R0,R1; C_u=0, ||E_x||²=η²,H_uu=1. Any putative silent completion would need |Y_u†E_x|=2η; Cauchy implies ||Y_u||²≥4, contradicting H_uu=1. Both fail even the reduced problem under those fixed anchors.

All calculations exact, deterministic SymPy, no sampled search/seed. Run python3 silent_fixed_anchor_completion.py; output frozen in SILENT_FIXED_ANCHOR_COMPLETION_REPLAY.txt. 205 exact assertions. The direct 27D reconstruction adapted from [271] and earlier [270]; the stock-span, completion and synthetic controls are new. Author replay is not independent review.

## 6. Premise audit and next test

Supplied: standard finite QM, inherited 27D embedding, priors, all original fifteen means and signed harmonics, global logical Gram, fixed admissible anchors and a candidate silent plane. Derived: the thirteenth Hermitian stock direction, exact fixed-anchor residual criterion, phase-circle test, and explicit limits of the reduced PSD criterion. No extra physical operation, observer, coupling, trigger, endpoint, scheduler or physical partition is derived or proposed. No proof that the actual calibrated anchor domain admits a reduced/full discrepancy or any silent solution; the [271] necessary λ>1/400 remains valid, not sufficient. No claim of empirical information transfer, global recovery beyond inherited constraints, actual occurrence or adoption. Strongest next falsifier: find a calibrated anchor/plane outside [271]'s excluded neighborhood with exact T passing residual and both stock equations; alternatively derive a necessary contradiction from the actual anchor stocks and phase-circle restriction. Never infer failure of the full system merely from one rejected T or a synthetic kernel.
