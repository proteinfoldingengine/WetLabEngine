# Robust retention from unordered aggregate comparisons

**F16/Q02-R28-FRAME-SCORE-ROBUSTNESS (FSR) · geometry companion [195] · 28 December 2026 UTC · conditional theorem, original version independently reviewed with a control correction.** [Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8163569191) · [prospective scope and source](https://github.com/proteinfoldingengine/WetLabEngine/tree/39aa444d890bd8d3b1c62e38e5553ca623804f0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/frame_score_robustness) · [reviewed CFR](https://github.com/proteinfoldingengine/WetLabEngine/blob/67d956f62d98622d6a6624a7a05304e4c6f617d5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cyclic_frame_retention/README.md) · [signed CFR review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8162819643).

## Question and conditional result

CFR proved that a zero aggregate score is equivalent to preservation of all three geometrically identified singleton rays. Does this result collapse if the score is merely small, or if the complex completion comes close to singular? Keep its strict five-ray setting and mathematical joint comparison. The three normalized singleton vectors x_j are independent, have squared overlaps W_12=4/5, W_13=1/2, W_23=2/5; the two twins have the inherited overlap signatures and compatible strict Gram. The singleton weights w_j=Tr(P_j S) are 23/10, 22/10, 19/10, with S=sum P_j and T=sum w_j P_j. Put L=T S^+, so Lx_j=w_j x_j on A=span{x_j}, L=0 on A-perp. The weighted aggregates are mathematically supplied; no separate label or privileged matching is introduced.

For a single hypothetical CP trace-preserving assignment Phi (or CP trace-nonincreasing relaxation, explicitly losing trace), define
    E = Tr(L† L Phi(S)) - 2 Re Tr(L Phi(T)) + Tr(T S^+ T),
    delta_j = 1 - Tr(P_j Phi(P_j)).
These compare the fixed original rays and the same recovery rule. Deficit delta is loss of retained original-ray probability, not loss of global quantum information. It lies in [0,1]. In the trace-decreasing case it includes discarded mass and must not be relabeled as conditional fidelity.

**Uniform bound:** E >= sum_j gamma_j delta_j, where gamma_j depends only on the singleton squared-overlap signatures; all three are strictly positive. Exact conservative rational constants in signature order are 4/575, 9/2600, 36/725. Stronger W-only constants are approximately .00718070674, .00350889359, .06360589702. The result allows arbitrary admissible complex phases, twin exchange and global changes of basis, including the noncyclic CFR completion. No need to assume Phi is unital, preserves S or P_r, or has a particular Kraus rank. No assertion that the constants are globally optimal over the coupled channel class.

## Proof

Use Kraus matrices K_i with sum K_i† K_i <= I. Since Tr(T S^+ T)=sum_j w_j^2 and Phi(T)=sum_j w_j Phi(P_j), expansion gives the exact nonnegative identity from the CFR review:
    E = sum_j [sum_i ||(L-w_j I) K_i x_j||^2
                       + w_j^2 (1-Tr Phi(P_j))].
Call the bracket E_j. It is nonnegative; the trace-loss term vanishes in the TP case.

Fix j. Let k,l be the two other indices, Y=[x_k,x_l], C=Y†Y (positive definite), H_j=Y†(I-P_j)Y (positive definite by independence), D=diag(w_k-w_j,w_l-w_j), N=D C D. Any vector y decomposes uniquely as a x_j + Y c + z, z orthogonal to A. Then
    ||(I-P_j)y||^2 = c†H_j c + ||z||^2,
    ||(L-w_j I)y||^2 = c†N c + w_j^2 ||z||^2.
Both identities use actual orthogonal norm, not a substituted Euclidean coordinate norm. D is invertible because the weights are distinct. Hence the best pointwise constant for this fixed Gram is min(w_j^2, lambda_min(N,H_j)) on the occupied five-dimensional space. Here lambda_min means the least generalized eigenvalue of two positive matrices. It is attained by a least-eigenvector or a vector in A-perp, depending which is smaller. This sharpness concerns unrestricted y, not necessarily simultaneous Kraus outputs on all three labels.

The orthogonal-projection inequality H_j <= C implies
    gamma_j = min(w_j^2, lambda_min(N,C))
    ||(L-w_j I)y||^2 >= gamma_j ||(I-P_j)y||^2.
This lower bound depends on the two weight gaps a,b and only the squared overlap t=|<x_k,x_l>|^2. Direct 2x2 determinant and trace give
    det(C^-1 N)=a^2 b^2,
    tau=Tr(C^-1 N)=(a^2+b^2-2 a b t)/(1-t),
    lambda_min(N,C)=2 a^2 b^2/(tau+sqrt(tau^2-4 a^2 b^2)).
The denominator is positive; the alternative quadratic-root expression is equivalent. In particular lambda_min >= a^2 b^2/tau; the table lists these exact rational relaxations. The weights make w_j^2 larger in all three cases. For every K_i x_j apply the inequality. Add w_j^2 times the nonnegative trace loss, using w_j^2 >= gamma_j. The sum of the squared orthogonal projections plus trace loss is
    Tr((I-P_j)Phi(P_j)) + 1-Tr Phi(P_j) = delta_j.
Thus E_j >= gamma_j delta_j, and summing proves the joint bound. Every equality and inequality is phase-covariant and independent of the conditioning of the full singleton Gram as long as independence holds. With TP, the usual pure-state trace-distance inequality gives D_tr(P_j,Phi(P_j)) <= min(1,sqrt(E/gamma_j)). This uses a hypothetical normalized quantum output, not an occurrence. No unitary dynamics, memory operation or measurement is presumed. At exact rank loss L may cease to distinguish the three eigenrays, so the assertion does not extend by continuity to that rank-deficient endpoint.

| signature w_j | tau | determinant | rational lower bound |
|---|---|---|---|
| 23/10 | 23/100 | 1/625 | 4/575 |
| 22/10 | 13/50 | 9/10000 | 9/2600 |
| 19/10 | 29/100 | 9/625 | 36/725 |

The exact square-root constants are the W-only bound stated above; the rational ones are sufficient without any floating-point claim. The least of the three W-only constants is positive. If weights tie, the relevant gap vanishes. The symmetric three-ray Gram (I+ee†)/2 has all w_j=1+1/4+1/4=3/2 and T=(3/2)S. Reflection through the orthogonal complement of the symmetric eigenline preserves S,T and gives E=0 with every deficit 8/9. The original text and control used 2, the unsquared sum. See [review and correction](INDEPENDENT_REVIEW.md). This is outside strict W and shows the distinct-weight premise is substantive. An approaching-singular, singleton-only family with last off-diagonal phase cosine tending to 7/8 retains the phase-independent bound as long as the Gram is positive; it is not asserted to extend to the strict five-ray family at every point.

## Falsification controls and replay

With CPython 3.12.16 and NumPy 2.3.5, assertions enabled, from this directory:
    python3 -I fsr.py produce > /tmp/fsr-produced.json
    cmp /tmp/fsr-produced.json records.json
    python3 -I fsr.py verify /tmp/fsr-produced.json | diff - REPLAY.txt
Two full local passes matched byte-for-byte. The producer evaluates ambient aggregate matrices and whitened generalized eigenvalues; the verifier rebuilds the same fixture universe by Hermitian square root and independent projected-coordinate readouts and determinant/trace eigenvalue calculation. 168 representations of seven inherited geometries (all singleton permutations, gauge, pair exchange), eight maps apiece, 1,344 comparisons and 4,032 per-ray inequality checks. Representations are not independent physical experiments. The first and second methods separately evaluate the inequality, including half attenuation and half pinching. Identity and H sign reflection have E=delta_j=0; full reset into H gives E=687/50 and all deltas 1; half attenuation and half identity plus half reset both give E=687/100 and all deltas 1/2. Distinct maps can therefore have identical score and deficit. This is an explicit failure of identifying a unique operation even with these calibrated summaries. They differ on outputs, not a claim of identical complete evidence. Exact rational verifier, five corrupted-record rejections, invalid trace-budget rejection, equal-weight and near-rank-loss controls passed. No finite enumeration establishes the general theorem. All result files are frozen with checksums.

## What this changes and does not

CFR's zero-score condition has a quantitative neighborhood: an arbitrarily small calibrated score cannot conceal a large violation of fixed singleton retention in this CP comparison class. The bound is uniform across allowable phases even where the cyclic criterion fails. It does not derive that score is small, that a comparison is physically selected, that every candidate preserves global information as an actual channel, or that a prior independent recovery occurred. Preserve the original whole; the comparison and its TNI relaxation are mathematical tests only. For a genuine CP instrument a discarded trace would be accounted for in an enlarged global description, not interpreted as destruction; none is supplied here.

Compare [observer DCPW](https://github.com/proteinfoldingengine/WetLabEngine/blob/755fb0859552ef83eb776f9484d17becf9903bef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/observer_decoder_compatible_phase/README.md): its calibrated phase-sensitive witness has a bound controlled by a decoder commutator and source hull; FSR constrains deviation of the original geometrically identified singleton rays from calibrated aggregate data. Neither compels those data or derives prior access. The [initiation rival](https://github.com/proteinfoldingengine/WetLabEngine/blob/06d23a5f2ec3b20efe74ab641953493b5445df37/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/prior_access_rivals/README.md) and identity never-read whole remain admissible: identity has zero aggregate score without any past read. Fixed H imperfect recovery versus complete A blindness in the inherited FCR geometry remains a fixed capability contrast, not actual loss; absence of advantage for one decoder alone is weaker than blindness to every effect. A next decisive test would be a separately compelled compatibility constraint that bounds E without supplying its two aggregate values, paired with a positive-score rival if it fails. A claim about historical access remains unproved unless admissible never-read explanations are excluded.

[The original review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8163938732) reproduced and conditionally supported the original theorem with the tied control correction. This amended file is coordinator checked. There is no adoption, empirical validation, full foundational Actions certification, or scientific merge. The underlying trace-distance, generalized-eigenvalue and Kraus machinery are standard finite quantum mechanics; no priority claim for those ingredients.
