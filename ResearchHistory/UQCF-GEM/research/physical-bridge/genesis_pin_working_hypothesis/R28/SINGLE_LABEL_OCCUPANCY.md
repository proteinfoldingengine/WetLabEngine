# One shared label bounds carrier participation under imperfect pair retention

F16 / Q02-R28-SINGLE-LABEL-OCCUPANCY · conditional exact finite-dimensional quantum-mechanical theorem · proposed working extension, not an adopted result. [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/efebfcadb1833e97d1451b77779a2bb9b66f8e46/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SINGLE_LABEL_OCCUPANCY_SCOPE.md). [Ref225](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2d3c506f07c51b31087ceaaf23f440f6fb85dc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CARRIER_ASSOCIATIONS.md) and its [all-pair quantitative bound](https://github.com/proteinfoldingengine/WetLabEngine/blob/2a36fe5d4ade31c26af21a4048492308b0071c91/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CARRIER_BOUND.md); [ref232](https://github.com/proteinfoldingengine/WetLabEngine/blob/0eae550d1856e73fbb347e1e0a2d50fb13bb2e0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SILENT_RETENTION.md). This reduces the calibration and exact-retention premises of [225]; its stronger all-input bound is not replaced.

## 1. Supplied, not derived

Use finite standard QM. Supply a common CPTP map to pointer P and carrier C, two normalized input states, a single silent carrier ray z, a pointer label projector [i], and the fact that its pullback to the input has rank one. Let normalized joint output densities be rho and sigma. Write D=Tr_C rho, p=Tr(([i] tensor I)rho)>0 and p'=Tr(([i] tensor I)sigma)>0. Supply a single pointer support domination D >= lambda [i] for some lambda>0. No full-channel equality, joint purity, full-state recovery, all-input orthogonal preservation, or dimension of C beyond the specified ray is needed. Supply an effect 0<=E<=I with Tr((I-E)rho)<=delta and Tr(E sigma)<=delta for 0<=delta<=1. This states pair distinguishability with bounded worst-case error, not existence of a physical receiver or implementation. If T(rho,sigma)>=1-delta, a Helstrom effect has both errors <=delta because their sum is <=delta; this sufficient premise is not needed if the two errors are otherwise bounded. The input pair need not be orthogonal for the theorem.

Define S=I_P tensor [z], J=Tr((I-S)rho) in [0,1]. Write [v] for unit ray projection. This is probability weight outside a specified silent ray, not a participation event, time or selector.

## 2. Exact theorem

Let a=|i> tensor |z>. The rank-one pullback of [i] implies the label-conditional carrier density tau_i is common to every input with nonzero label probability. Indeed the label-i Kraus rows L_k from input to carrier satisfy sum L_k^dagger L_k = a positive rank-one operator. Each annihilates its kernel by positivity, hence L_k=|b_k><ell| with one common bra; factor its norm into b_k so that sum ||b_k||^2=1. The diagonal output block is p tau_i (or p' tau_i), tau_i=sum |b_k><b_k|. Consequently if s=<z|tau_i|z>, J>=p(1-s) and <a|sigma|a>=p's >= p' max(0,1-J/p).

Write R=I-E. Since R is an effect,
    
    ||sqrt(R) S sqrt(rho)||_2
        <= ||sqrt(R) sqrt(rho)||_2 + ||sqrt(R)(I-S)sqrt(rho)||_2
        <= sqrt(delta)+sqrt(J).

Here ||.||_2 is the Hilbert-Schmidt norm, and ||sqrt(R)||_infty<=1. The silent-reset state is D tensor [z] = S rho S + D_A tensor [z], where D_A=Tr_C((I-S)rho(I-S)) is positive with trace J; off-diagonal carrier blocks vanish under partial trace. Therefore

    Tr(R (D tensor [z])) <= (sqrt(delta)+sqrt(J))^2+J.
    lambda <a|R|a> <= delta+2sqrt(delta J)+2J.

The second step uses the supplied pointer domination and positivity of R.

Independently, the other conditional output obeys

    sqrt(<a|sigma|a>) = ||sqrt(sigma) a||
        <= ||sqrt(sigma) E a|| + ||sqrt(sigma) R a||
        <= sqrt(delta) + sqrt(<a|R|a>).

For the first norm use ||sqrt(sigma)sqrt(E)||_infty <= ||sqrt(sigma)sqrt(E)||_2 = sqrt(Tr(E sigma)) and ||sqrt(E)a||<=1. For the second use sigma<=I and R^2<=R. No commutativity of E with S or the label is assumed.

Combining the three statements yields the exact necessary inequality

    lambda [sqrt(p' max(0,1-J/p))-sqrt(delta)]_+^2
        <= delta+2sqrt(delta J)+2J.                         (1)

This is a robust finite-dimensional witness, not asserted optimal. For exact pair discrimination delta=0 it gives

    J >= lambda p p'/(2p+lambda p') > 0.                    (2)

If J>=p this is automatic; otherwise rearrange (1). For approximate discrimination one explicit sufficient lower bound is

    J >= ([sqrt(p')-(1+1/sqrt(lambda))*sqrt(delta)]_+
            /(sqrt(p'/p)+sqrt(2/lambda)))^2.               (3)

Use sqrt(p') <= sqrt(p' max(0,1-J/p))+sqrt(p'J/p), and the Euclidean triangle sqrt((sqrt(delta)+sqrt(J))^2+J)<=sqrt(delta)+sqrt(2J). Full silence is excluded whenever delta < lambda p'/(1+sqrt(lambda))^2. Applying the same proof with rho/sigma exchanged gives a separate floor for the second state if its pointer support has a positive domination for the same (or another calibrated shared) label. No claim both must participate in absence of the reverse premise. No number of required comparisons or physical onset follows.

This ties occupancy to a *single shared relationship* and measured or independently justified pair discrimination. The original [225] floor for all orthogonal pairs used the constant complementary marginal for the whole channel and independence of all three label effects. Those premises are absent here. Conversely neither source label probabilities alone nor any single input suffices. The proof uses positivity and the common map, not a physical reference orientation; joint re-expression of label, ray, states and effect preserves every scalar.

## 3. Exact inherited software calibration and diagnostic pair

The source [upstream.py, raw blocks and range check](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L38-L53) computes its loss rows, whitens them with the inverse square root of the Gram h, constructs raw_blocks, and checks encoding encoding^dagger = I-[n] with n=(sqrt(3),sqrt(2),sqrt(6))/sqrt(11). Thus the three label probabilities on logical inputs arise from rank-one row effects, not an independently supplied population target within that software. The attached tags are a=(z+x)/sqrt(2), b=(z+x+u)/sqrt(3), z. The full raw pointer is D=(U A U^dagger) elementwise G, G the tag Gram matrix. These are inherited model formulas from the named operation, not an independently observed physical output.

For this exact encoding plane choose the diagnostic orthonormal rays

    v=(sqrt(2),-sqrt(3),0)/sqrt(5),
    w=(sqrt(18),sqrt(12),-5)/sqrt(55).

They are input-coordinate-independent representatives of two orthogonal logical preparations (via the inverse source isometry). Their label weights are (2/5,3/5,0) and (18/55,12/55,25/55). D_v's nonzero block is [[2/5,-2/5],[-2/5,3/5]], positive definite. D_w is positive definite on all three labels by invertibility of G (det G=1/6). For a supported label the maximal lambda is 1/<i|D^+|i>, from Cauchy-Schwarz on the support; D^+ is the pseudoinverse. With G inverse diagonal (4,3,2), the exact source-model calibrations and (2) are:

| first | label | p | p' | maximal lambda | exact pair lower bound J |
|---|---:|---:|---:|---:|---:|
| v | 1 | 2/5 | 18/55 | 2/15 | 3/145 |
| v | 2 | 3/5 | 12/55 | 1/5 | 2/95 |
| w | 1 | 18/55 | 2/5 | 9/110 | 6/385 |
| w | 2 | 12/55 | 3/5 | 4/55 | 12/605 |

Each direction thus has a strictly positive bound from just label 2 and this pair's perfect discrimination. Even delta=1/10000 lies strictly below the full-silence threshold in both directions. The original raw isometry realizes J_v=3/5 and J_w=17/55; for the original I/2 prior raw J=5/11 follows algebraically. These are not the sharp floors. In the source [run and inputs](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L66-L124), the archived computation invokes the selected normalized branch and weak operations on original mixed or altered priors, not the v,w pair independently, and does not retain and consume a pair-discrimination certificate E. The raw-block construction is an actual inherited software calculation only; the diagnostic pair and comparison remain supplied. Global information conservation in a full dilation does not imply the supplied joint-output discrimination.

## 4. Premise-removal and controls

* Remove rank-one calibration: a common measure-and-prepare channel in the diagnostic orthogonal basis can output D_v tensor [z] and D_w tensor [x]. It retains the two full pointer densities and perfectly distinguishes the pair with silent v. The label effect is now diag(p,p'), rank two. This joint channel can lose superposition information; a full isometric dilation preserves it globally. The constructed conditional flag is not a native operation.
* Remove support domination (not merely nonzero label mass): the source's settled isometry U tensor z keeps the two orthogonal inputs globally and jointly distinguishable, label probabilities unchanged and both completely silent. The pure pointer v has support not containing the individual shared label; lambda=0. The full raw pointer coherences are changed. An explicit witness is n perpendicular to v yet overlapping label 1.
* Remove pair distinguishability: the common channel Lambda(A) tensor [z] retains all raw pointer data and rank-one labels but is jointly silent; D_v,D_w have positive trace overlap. Their joint output is not perfectly distinguishable. This is [232]'s static extension, not an actual transition.
* Remove the one-ray silence premise: copy the three raw tags isometrically into a three-dimensional designated silent subspace, adding two independent directions outside the original span and keeping the two old active axes. This preserves the pair and all pointer data but is silent relative to the old active plane. Extra directions are supplied, in agreement with [227].
* A stationary product identity/settled map is allowed without pointer-support calibration; phase/permutation re-expression changes no bound if the label and silent ray are transported with the states. Do not use a fixed lab label after re-expression.

The author [exact verifier](verify_single_label_occupancy.py) reconstructed source-plane, pointer and label identities, certified maximal domination by principal minors and a rejecting oversized lambda, checked the four rational floors, positive noise tolerance, actual raw model weights, all four premise-removal examples, and simultaneous complex coordinate changes: 114 checks, two byte-identical [replays](SINGLE_LABEL_OCCUPANCY_REPLAY.json), SHA256 b5a6ae5ae829bf32de075e19d81221c83a05eb23489ffeb7fd147b09e52ea4af. This is named symbolic diagnostic checking, not a numerical campaign. The general bound is the inequality proof above, not inference from test counts. Reviewer independent challenge pending.

**Interpretation:** a single jointly calibrated shared label and sufficient preserved pair contrast can force nonzero weight outside one silent direction. This does not show the label geometry compels the comparison, that the required shared-label effect or pair certificate is independently physically established, or that occupancy makes any physical consequence happen. No new receiver, interaction, time, scheduler, coupling, fundamental law, native trigger, C3 result, empirical validation or adoption. Next falsifier: an actual inherited operation producing both pair calibration and pair retention with no supplied comparison, then verify the corresponding scalar consequence; absent that, keep the finite-QM conditional bound and source limitation distinct.
