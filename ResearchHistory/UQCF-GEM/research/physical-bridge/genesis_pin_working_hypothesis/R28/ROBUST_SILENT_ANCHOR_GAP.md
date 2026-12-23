# F16/Q02-R28-ROBUST-SILENT-ANCHOR-GAP
RAOP v1.2 · 23 December 2026 UTC · exact conditional necessary separation; author replayed, independent review pending; not adopted.

## Question and result
For the original [268–270] finite-QM two-prior six-slot model, without the extra pure-Px witness, **every silent admissible M must have anchor leakage strictly greater than 1/400**, equivalently W=tr(Px τ(M†(P1−P5)M)) <399/400. This is a uniform nonsharp exclusion neighborhood of the extremal calibration, not a proof of full witness-free positivity. The prior exact extremal theorem [268] only handles W=1. The admitted [269] nonextremal t=1/1000 is inside the new excluded-silence neighborhood. We do not assume this witness is physically available or observed; the separation is a necessary condition for any candidate silence, not an inference of W from stocks. No new model input or operation.

Dependencies: [268] 842ae66bddf3ef35a3831f484481f92946a51c3b, [269] 35ddf21f071a31d9e44c50be4c280573e0f82b06, [270] bd9ec53f4b3bb6611fec811ad557b202a2b56776; exact reviews #284 comments 7987650104, 7991054711, 7994879433. Parent 6417cb80f3a795427784eac836e455cc36e46c6c; scope 0f270f05dde391b97b8d1a69e2aaa9dd54a64a59. Supplied finite QM V and cut, actual faithful B0,B1 spanning D=diag(a,b), a=9/14,b=5/14 and Pauli X, signed stock/harmonic matrices and logical Gram; no full M rank assumed. The proof actually needs the extracted D means for P0,P1,P5,P2+P4 and E15+E51, logical Gram, full Kzx null and only the (u,x) entry of Kxu. Neither Kzu nor pure comparison calibration nor full linear stock equality on all priors is needed for the inequality once these consequences and the faithful selected-diagnostic definition are supplied.

## 1. Leakage and anchor overlap
As in [270], each R_i is 3×2 (pointer columns for two logical indices), τ(M†EijM)=R_i†R_j. Write R1=(p,v), R5=(w,q), eta=1/√3 and k=3/(2eta). Weighted anchor stocks give
a||p||²+b||v||²=a, a||w||²+b||q||²=b.
Define λ=1−W=(b/a)||v||²+||w||²≥0. Suppose λ≤1/400. Then ||p||,||q||≤1, ||p||²≥1−1/400, ||w||≤1/20 and ||v||≤sqrt((a/b)/400)<7/100.

Let N=Σ_{i=0,2,3,4} R_i†R_i ≽0. The exact logical Gram constraint reads
24I=N+22(R1†R1+R5†R5)+21eta(R1†R5+R5†R1).
The weighted trace of the two anchor self-Grams is 1 and that of the real cross-Gram is zero, so Tr(D N)=2. Thus 2√(ab N_xx N_uu)≤2, and |N_xu|≤sqrt(N_xx N_uu)≤1/√(ab)<21/10. Off-diagonal Gram gives
21eta ⟨p,q⟩=−N_xu−22(⟨p,v⟩+⟨w,q⟩)−21eta⟨w,v⟩.
Using 4/7<eta<7/12, all exact,
|⟨p,q⟩| ≤ [21/10+22(7/100+1/20)+21(7/12)(7/100)(1/20)]/12 =38263/96000 <2/5.
This weighted Gram argument does not require orthogonal anchors, rank-one anchors, or small overlap as a premise.

## 2. A silent plane forces a small projection
The faithful selected diagnostic J_B is zero along a selected unit pointer precisely when every column in R0,R1,R2 is orthogonal to it (the selected inherited 3×3 Gram block and B are positive definite, as [268]). Hence their common span L has dimension ≤2. Actual P0 mean a>0 gives a unit r∈ran R0. Null Kzx means (3R1/2+eta R5)†R0=0, so
|⟨r,p⟩|≤(2eta/3)||w||<1/50, |⟨r,q⟩|≤k||v||<3/16.
Let p_perp=p−r⟨r,p⟩. Its norm exceeds 99/100, since ||p||²≥399/400 and |⟨r,p⟩|<1/50. Therefore r,p span L exactly, without assuming R0's rank (it follows from these equations and silence). In the orthonormal frame r,p_perp/||p_perp||,
||P_L q||² ≤ (3/16)² + [(2/5+(1/50)(3/16))/(99/100)]²
=505525/2509056 < (9/20)².
The strict constants are conservative, not claimed optimal. Common unitary pointer-coordinate changes leave the proof invariant. Logical coordinates are defined by the supplied test matrices and transform jointly with them.

## 3. Full signed phase incompatible with this neighborhood
Set C=R1+eta R5 and E=R5+eta R1. The inherited signed pullback gives τ(M†Kxu M)/(3/2)=C†R2+R4†E=2eta |u><x|. The (u,x) entry alone requires
2eta = ⟨v+eta q,R2_x⟩ + ⟨R4_u,w+eta p⟩.
Since R2_x lies in L, weighted Cauchy–Schwarz and the P2+P4 stock yield
|2eta|² ≤ [||P_L(v+eta q)||²/a+||w+eta p||²/b] [a||R2_x||²+b||R4_u||²]
≤ (133/400)²/a+(19/30)²/b =103607/80000 <4/3.
Here the second bracket ≤Tr(D(R2†R2+R4†R4))=1, ||P_L(v+eta q)||≤7/100+(7/12)(9/20)=133/400, and ||w+eta p||≤1/20+7/12=19/30. But |2eta|²=4/3. The deficit is exactly 9179/240000. Contradiction. Thus no silent M with λ≤1/400, including rank-deficient M. For all faithful actual B and any selected unit pointer, J_B>0 in that neighborhood. No sharp lower bound on J_B itself asserted.

## 4. Reproducibility and adverse controls
The analytic proof covers all complex M satisfying the named premises, not a finite search. Exact verifier reconstructs the original 27D V and all fifteen stocks, their signs and G from Hermitian basis; adapted from [270]'s pinned reconstruction. Verifies rational inequalities independently, two actual priors, full Gram and signed matrices, and traces of weighted residuals. Identity (λ=0), exact nonextremal [269] t=1/1000 (λ=7/4500<1/400), same point with common input-pointer permutation, and t=1/100 (λ=7/450>1/400) all admitted with tag0 rank three. The latter is outside the exclusion, not a silent result. Negative control M0 is silent and W=1 even with actual means, global Gram and both null phases, but fails oriented Kxu; [270]'s silent rank-two control with W=1 has correct Kxu, reduced stock means and Gram but fails Kzx. Hence the positive separation cannot be inferred from the stock/Gram alone, and removing the indicated phase condition permits silence. No independence claim for every remaining premise, no random or numerical campaign.

Two identical 275-assertion exact runs (Python 3.12.16 / SymPy 1.14.0) using python -B robust_silent_anchor_gap.py; code SHA256 ff5530f96ba2bf8e769830a769403d04a97b62da6ef7ee4ad032ab4cb7c8b7df; output SHA256 3be757b310e9262f435b27142f8afcbc2be51fe5a6bf60e6c82bf6c0c5df6c32. Author controls, not independent review. The exact same signed model still supplies the common cut, source stocks and contrast relations; the proof does not derive a receiver, operation, physical trigger, interaction, ordering, time, C3, empirical or academic validation, or adoption. No materially new concrete security implication.

## 5. Next decisive test
Can the rest of the silent class (λ>1/400) meet the complete complex moment equations, including Kxu and Kzu, and rank≤3 global/rank≤2 tag0? A general exclusion or exact admitted silence is success; a silent fully calibrated M with λ≤1/400 would directly falsify this bound. Optimize the conservative estimates only if that materially reduces the open class; do not replace actual inherited occurrence with an imposed witness.
