# A nonzero existing closure image replaces the virtual comparison ray

**F16 / proposed Q02-R28-CLOSURE-SUCCESS-COMPARATOR · 21 December 2026 · exact conditional premise reduction and retained-output source obstruction.** [Prospective exact-check scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/94dfda90f70d0884ca3c3de5417c27bf04d46f8b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CLOSURE_SUCCESS_COMPARATOR_SCOPE.md); [ref215 and review](https://github.com/proteinfoldingengine/WetLabEngine/blob/030d3068a86ede81c03c4dcb7853f6d55684bb7b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CLOSURE_PHASE_CONTRAST.md), [Grok](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7916467098). Ref218 concerns simultaneous raw loss weights, not this retained closure-success image. This is not an assertion of novelty for positivity or Stinespring dilation.

## 1. Source, supplied premises and derived image

Use finite-dimensional QM and the exact archived qutrit carrier z,x,u. P0=I-[z], P1=I-[n1], P2=I-[n2], n1=(z+x)/sqrt(2), n2=(z+x+u)/sqrt(3); [v]=|v><v|. The fifth stopped leg of the existing instrument is B=P0 P2 P1 P0; the third is K2=(I-P2)P1P0. In the active x,u plane B=[[1/2,-1/3],[0,2/3]], C=B†B=[[1/4,-1/6],[-1/6,5/9]], G=K2†K2=[u]/3. C has zero z row/column. These are supplied inherited model operations, not derived couplings.

The original raw preparation after the pointer P0 cut has columns whose old parts are n2,z. Any pointer-only selection and subsequent fixed first pointer label give an unnormalized positive old block R supported in span(n2,z). The source audit of ref215 established that P0 R P0 is proportional to [d], d=(x+u)/sqrt(2), and no virtual d− is present. But B applied to the same block has a distinct nonzero output ray:

    B d = sqrt(17/72) h,   h=(x+4u)/sqrt(17);
    B n2 = sqrt(17/108) h; B z=0.
    P0 R P0=(2a/3)[d], B R B†=(17a/108)[h],

where a is the coefficient of [n2] in the n2,z independent-ray expansion, including arbitrary coherences. Both branches are nonzero exactly for a>0. For the original focus the archived masses are J=3/55 and L=17/1320=17J/72. Thus h is the exact normalized image of the original closure amplitude, not an invented phase reflection. This only establishes an algebraic output of an already specified success branch; selection/access and actual retained preparation of h are not inferred.

In the unchanged [original joint.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py), mass returns tr(operator state operator†); original callers compute J and L, not B R B† as a retained state sent onward. [upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py) constructs raw_blocks and applies the initial pointer cut; [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py) defines B; [receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py) defines the five legs, uses weights(state) to evaluate their scalar masses, and constructs still=sum(act(k,still) for i != 2) in first_hit_history after a supplied route. This retains an unresolved not-hit mixture, not a separately retained B-success comparison h. [calibration.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/calibration.py) tests renewed weights on act(legs[2],output), which conditions on the very G-producing leg and is not the B-success retest here. No original paired B output is returned to the old C reader in joint.py. The new ray h does not itself establish any actual new occurrence or second use of C.

## 2. One scalar on that image is enough, conditionally

Supply only a common hypothetical CPTP map Phi acting on the normalized old carrier for x,d,h, and silence of its precursor Tr(G Phi([x]))=0. No precursor closure repeat, distance retention, individual focus closure repeat, contrast sign, or pure-output condition. In a Stinespring isometry V of Phi, write W=(<u|⊗I)V. Positivity/silence implies Wx=0. From the input vectors,

    Wd=Wu/sqrt(2), Wh=4Wu/sqrt(17).
    p_h=Tr(G Phi([h]))=(32/17) p_d.

This exact ratio holds even with arbitrary environment correlations. The full isometry preserves the input (including reference correlations) if globally retained; reduced state need not preserve it.

Suppose a single retest on the hypothetical image output retains its original scalar

    c_h=Tr(C Phi([h]))=Tr(C[h])=281/612.

For sigma=Phi([h]), t=sigma_uu, a=sigma_xx<=1-t. Positivity gives |sigma_xu|<=sqrt(at), hence

    c_h <= (1-t)/4 + 5t/9 + sqrt(t(1-t))/3.

Because 281/612>1/4, silence of h (and therefore d) is impossible. More generally the sharp threshold for certifying p_d>0 from this scalar alone is c_h>1/4. Every c_h in [0,1/4] is realized with p_d=0 by an isometry taking the source plane into span(z,x); choose h's image with x-population 4c_h. For the exact archived reading set g=32/153. For t<1024/4505, g-11t/36>0 and

    (g-11t/36)^2 - t(1-t)/9
      = (17t-16)(4505t-1024)/374544 > 0,

contradicting the inequality. Equality occurs at t=1024/4505 (the second squared root 16/17 is not the lower threshold, and the sign must be respected). Therefore the sharp result is

    p_d >= (17/96)*(1024/4505) = 32/795.

With J=3/55 independently retained, the weighted bound is 32/14575. Identity instead yields p_d=1/6 (weighted 1/110). This improvement over ref215 concerns the number and kind of supplied output contracts, not a new native event or a direct comparison of numerical bounds under inequivalent contracts.

Sharpness: take H=(59x-32u)/sqrt(4505), X=(sqrt(265)x+4sqrt(201)z)/59. Both unit and <X|H>=1/sqrt(17); X silent, H has the required C scalar and t. Take Ux=X, Uu=(sqrt(17)H-X)/4, extend by an orthogonal third column. This real unitary attains the bound while retaining all global information. It changes the precursor closure reading, which is allowed.

Adverse controls: if precursor silence is removed, let D=(5sqrt(265)x+sqrt(337)z)/(59sqrt(2)) be a silent image of d. Then <D|H>=5/sqrt(34) equals <d|h>. Send d to D and d− to (5D-sqrt(34)H)/3 by a unitary extended to z. h maps to H with exact c_h, yet d is silent. If the h retest is removed, reversible u,z swap preserves precursor silence, makes d silent and c_h=1/68. If common map is removed, use that swap for x,d and identity for h; c_h is retained but d silent. No irreversible erasure of global information is needed in these controls. These show all three conditions are substantive.

## 3. Stronger full phase certification without the reflected ray

If in addition precursor closure repeats at 1/4, its silence forces Phi([x])=[x] as in ref215. Write Vx=x⊗e and Vu=z⊗w_z+x⊗w_x+u⊗w_u, with <e|w_x>=0; set s=Re<e|w_u>. With a=Tr(C Phi([x])), b=Tr(C Phi([u])), k=2 Re <Vx|(C⊗I)|Vu>=-s/3, we have 2c_d=a+b+k and 17c_h=a+16b+4k. Hence

    q=(17c_h-32c_d+15c_x)/4 = s,
    |q|<=1,  p_d >= q²/6.

This replaces ref215's virtual d− comparison by an affine comparison of d,h,x where h is the existing B-success image. The coefficients follow from the ray coordinates; the affine combination is an estimator and not a single outcome or observable on one prepared system. Sharp for any q via a unitary fixing x, taking u to q u+sqrt(1-q²)z. The original three readings (1/4,17/72,281/612) yield q=1 and thus V=I⊗e on the active source plane, including arbitrary entangled references. The actual archived scalar masses J,L do not give c_h as an output retest, nor does the existence of h make that retest mandatory. Simultaneous basis change preserves all traces; changing only a ray relative to fixed effects changes the model.

## 4. Exact checks, limits, next test

[Verifier](verify_closure_success_comparator.py), [replay](CLOSURE_SUCCESS_COMPARATOR_REPLAY.json), Python 3.12.16, SymPy 1.14.0, assertion-enabled: 137 exact equality and inequality checks, two byte-identical 686-byte outputs; SHA256 d50b517145540a0f6b74b9d32f1d2e094b4929959588a5ed679ba4e7bc092b73. Independently cross-checked by direct density/Kraus trace formula rather than relying only on the dilation identities; TP mixtures, exact sharp unitaries, source image and scalar factorization, premise removal, silence threshold endpoints/interior and complex frame permutation. These are author controls, not external independent review. No stochastic campaign or seeds, no C3 or numbered-stage closure.

**Classification:** exact finite-QM conditional theorem, source algebraic premise reduction (an existing nonzero branch image replaces a virtual reflected input), and explicit retained-output/caller limitation. All output contracts remain supplied. Need not assume precursor closure retention for the single-scalar bound; need not assume a new reflected preparation for the stronger phase test. A mathematical branch probability does not constitute a realized branch, separate receiver, repeated evaluation, conservation law compelling that scalar, or physical launch. The physical next test is to trace an occurrence-owned B-success output retained by an existing consumer that independently supplies the same C comparison (or demonstrate its absence in the full producer/consumer chain), not to introduce a new phase reflection, scheduler or repeat-reader solely to satisfy the theorem. Falsifiers: common CPTP with precursor G-silent and c_h=281/612 but p_d<32/795; or any actual original raw nonzero paired B output not on h under the stated source cut. Independent review pending at freeze, no adoption.
