# F16 / Q02-R28-TAG-LOSS-SILENCE — a sharp loss threshold replaces local channel factorization

**Proposed exact conditional finite-QM result**, not a physical occurrence or a new adoption. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/47191d60525735155b77bf53b536447fe3a009da/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/TAG_LOSS_SILENCE_SCOPE.md). Depends on [240] [coarse carrier witness](https://github.com/proteinfoldingengine/WetLabEngine/blob/a0e3411c9f96faa2b0ef45b57ba9d485e5c53f9d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/COARSE_CARRIER_WITNESS.md) and its original raw code and old closure effect. The genuinely new premise reduction: dispense with the factorized local channel; permit a common arbitrary globally information-preserving isometry, and isolate exactly how much of one pre-existing old tag must be lost if a calibrated matched contrast is to coexist with zero paired consequence.

## Fixed inherited data, hypothetical admissible class

Source [upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py), [joint.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py), [paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py). With ordered qutrit orthonormal basis z,x,u, n=(z+x+u)/sqrt(3), the raw states are A B_i A† with orthonormal columns A=(x tensor n,u tensor z), and B_i=[[a,c_i],[c_i,b]], a=9/14,b=5/14,c_0=−sqrt(12)/14,c_1=−6/14. Both have determinant >0 (33/196,9/196). The original old-event projectors have normals z,(z+x)/sqrt(2),n; set L=P0 P2 P1 P0 and O=L†L. In this basis:

    O = [[0,0,0],[0,1/4,−1/6],[0,−1/6,5/9]].
    S = support O = span(x,u), ker O = span(z).
    kappa = ||Pi_S n||² = 2/3.
    C0 = a <n|O|n> = 17/168.

Supply standard finite QM and this already used source split, states and paired effect. Allow **any one common isometry V of the logical two-dimensional support into the same pointer and old qutrits, with optional environment**, not just a factorized pointer action. V†V=I preserves the entire logical density matrix, by inverse on the range. It describes possible globally preserving configurations, not a new physical action asserted to occur. Denote its columns v0,v1, and omit the identity on any environment. Define P=[z] tensor I, K=[z] tensor sqrt(O), T=I tensor [n], t_i=Tr(B_i V†P V), J_i=Tr(B_i V†K†K V), and epsilon=1−<v0|T|v0>. Epsilon is the loss of the old n tag **in the first existing support column**, not necessarily an experimentally available independent preparation or calibration, and not a claim of unchanged old marginal in the raw mixed states.

## Exact threshold

Set Delta=t_1−t_0 and r=|Delta|/(2|c_1−c_0|). Here c are **raw logical** offdiagonals, not the reduced pointer d of [240]. Put M=V†P V, alpha=M00. Because P is an orthogonal projection and V is an isometry, 0<=M<=I. The equal diagonals of the two B_i give Delta=2(c_1−c_0) Re M01. By the (0,0) entry of M²<=M,

    r² <= |M01|² <= alpha(1−alpha).
    r <= 1/2, alpha >= f(r) = (1−sqrt(1−4r²))/2.

Suppose either J_i=0. Positivity and strict positive definiteness of B_i imply K V=0 (the squared Hilbert-Schmidt norm of K V sqrt(B_i) vanishes and sqrt(B_i) is invertible), so **both** paired weights vanish. In particular q=P v0 has its old coordinate in ker O. Since T commutes with P, and projection onto n of a vector whose old coordinate lies in ker O has squared norm at most (1−kappa)||q||², even with arbitrary environmental flags,

    epsilon = ||(I−T)v0||²
            >= ||(I−T)q||² >= kappa ||q||²
            = kappa alpha >= kappa f(r).

Therefore, for any allowed signed Delta, at a tag-loss upper budget epsilon_max, **joint silence is feasible iff epsilon_max >= kappa f(r)**. If the budget is strictly smaller then neither raw preparation can be silent. If r>1/2 the common isometry itself cannot satisfy the contrast. There is no bound on an effect trace or channel factorization here; the tradeoff follows from the fixed inherited tag/closure relation and positivity. With exact tag retention (epsilon=0), any nonzero matched contrast forces J_0,J_1>0. For r=2/5, zero consequence requires at least 2/15 tag loss, i.e. surviving tag overlap at most 13/15. This is a hypothetical contrast, not observed data or the archived N (whose matched contrast is zero).

## Sufficiency with no added environment or dimensions

For alpha=f(r), let sigma=sign(Delta/(c_1−c_0)) (either sign at zero) and k the normalized kernel projection of n, here z. On the same two-qutrit output use

    v0 = sqrt(alpha) z tensor k + sqrt(1−alpha) x tensor n
    v1 = sigma (sqrt(1−alpha) z tensor k − sqrt(alpha) x tensor n).

These orthonormal columns make M=[[alpha,sigma*r],[sigma*r,1−alpha]]. K kills both. Epsilon=kappa alpha by orthogonal pointer sectors, exactly the threshold. There is a unitary on the existing 9D space sending the two columns of A to these columns because both frames are orthonormal; complete each frame to any orthonormal basis. No unique completion, evolution or environment is required by the proof. This realizes either signed Delta including saturation r=1/2. Identity on the actual input A is another silent zero-contrast, zero-loss null. The construction establishes feasibility, not selection or a native trigger.

## A positive lower bound below the silence threshold

While the exact zero boundary is sharp, the following *positive magnitude bound is not claimed sharp*. Let s=||(I tensor Pi_S)q||² and epsilon_q=||(I−T)q||²<=epsilon. Project the old coordinate of q onto h=Pi_S n/sqrt(kappa). The h overlap of T q has norm sqrt(kappa)||T q|| while the h overlap of (I−T)q is at most sqrt(1−kappa)||(I−T)q||, by a norm of the rank-one contraction. Reverse triangle inequality gives sqrt(s)>=sqrt(kappa(alpha−epsilon_q))−sqrt((1−kappa)epsilon_q). If epsilon<kappa f(r), it follows that

    s >= g = (sqrt(kappa(f(r)−epsilon))−sqrt((1−kappa)epsilon))² >0.

Let lambda be the smallest strictly positive eigenvalue of O, here (29−sqrt(265))/72. Then ||K v0||²>=lambda s. Completing the square in J_i = a||K v0||² + b||K v1||² + 2 c_i Re <K v0,K v1> gives J_i >= (a−c_i²/b)||K v0||² >= (a−c_i²/b) lambda g. The positive coefficient is 33/70 or 9/70. This is only an inferred lower bound for the existing unread paired probability. It is not a proof that that outcome itself carries the matched distinction; Delta refers to the pointer effect instead.

## Controls and premise audit

* Same-space silent isometries for r=0,3/10,2/5,1/2, either sign; hypothetical exact tag-retaining active configuration also has r=2/5. A rational partial-tag case has epsilon=26/375<2/15, and both J_i satisfy the lower bound. Any falsely stricter budget rejects the threshold-saturating silent inputs. Identity leaves the original raw marginal F=a[n]+b[z] and J_i=t_i=0.
* **Stationary old raw marginal is not the needed tag calibration.** With two orthogonal environment flags e0,e1, form w0=(sqrt(a) x tensor n+sqrt(b) z tensor z) tensor e0 and w1=(sqrt(a) x tensor n+sqrt(b) u tensor z) tensor e1. Use v0=(w0+w1)/sqrt(2), v1=(w0−w1)/sqrt(2). For both B_i the old reduced state is exactly F; K kills both columns. Yet Delta=b(c_1−c_0), r=5/28; epsilon=5/21. Even with unchanged old carrier and perfect global information preservation, matched contrast can coexist with zero paired consequence. Orthogonal flags are a possible countermodel, not an asserted physical extra environment.
* Strict positivity matters for the statement that one silent prior entails both silent: use v0=sqrt(b) p+sqrt(a) q, v1=sqrt(a) p−sqrt(b) q with p=z tensor n, q=x tensor z. The rank-one logical prior on (sqrt(a),−sqrt(b)) is silent; the inherited full-rank B_1 is not; hence the conclusion cannot be extended without support conditions. If a physically established case uses only singular priors, redo the support argument rather than import it.
* Common V matters (as in [240]); preparation-dependent maps do not share M. Co-rotate all states and effects by independent pointer/old tensor unitaries, including a signed permutation and phase, and the scalar statement is unchanged. The tag and pointer effects are inherited specific relationships, not a claim of partition-free or reference-free physics.

[Verifier](verify_tag_loss_silence.py) explicitly calculates full matrices and isometric inverses, the exact source O, strict determinants, two-signed threshold and endpoints, orthonormal completions, active and rejecting controls, direct reduced old matrices and covariance. 155 counted exact assertions, two identical deterministic runs, [replay](TAG_LOSS_SILENCE_REPLAY.txt) SHA256 ddfda57418fbcf85aebacbd8d0cdc20a70be46acd3f784c7fb65645f237f892b. Initial checker failed at an equal-matrix comparison because SymPy immutable matrices were not recognized by isinstance(Matrix); changed to MatrixBase (no physical or theorem correction). No sweep, numerical campaign or external experimental data. Analytic proof supplies continuum coverage.

**Supplied-to-derived delta:** local map factorization is not essential to a conditional positive consequence; a precise budget on loss of one existing closure-bearing tag suffices. Silence can be hidden by enough tag loss, even with actual raw marginal stationarity in a countermodel. The bound neither derives the tag-loss budget nor establishes a nonzero matched contrast, the common physical occurrence, causal order, interaction, time, receiver formation or native triggering. No claim that there is an independently measured tag calibration in the archive; the support column could be merely mathematical. Strongest next test: find an independently inherited occurrence that supplies or constrains this specific tag retention and matched raw contrast from its actual physical data, or derive a weaker witness in terms of directly established native raw marginal relations without supplying the column calibration. A silent common isometry strictly below the stated boundary or a failure of the same-space saturation would falsify the theorem. Review requested on frozen evidence; not yet independently reproduced at proof freeze.
