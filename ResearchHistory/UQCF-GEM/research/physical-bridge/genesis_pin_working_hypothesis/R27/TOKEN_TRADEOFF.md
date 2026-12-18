# A local token constraint from the four-ray geometry

F16 / proposed Q01-R27-TOKEN · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284 · conditional theorem, author checks, unreviewed.

[Carrier predecessor](https://github.com/proteinfoldingengine/WetLabEngine/blob/ad2b1856c9065f3128232e81b35b3badf9123c4c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/CARRIER.md) · [signed inequality](ONE_PHASE.md) · [writer](../R25/four_arm.py) · [sector map](local.py).

## Question and premises

Does an existing participant have a restricted reduced state even with no phase decoder? Yes for the token in the fixed writer below. The pointer is a negative control. This uses the signed consistency inequality behind the carrier deficit, not the scalar deficit alone. No physical application of a projector, interaction, ordering, activation or measurement is assumed.

Keep the R27 token/pointer factorization, the normalized three sector maps of the writer and maximally mixed logical input. Keep three original sector vectors

    q0=(√u,√v,i√w), q1=(√u,√v,−i√w), q2=(√u,i√v,i√w)
    (u,v,w)=(8/9,1/24,5/72).

Release the fourth vector d completely within that sector space, retaining only the three overlap magnitudes b,a,r with q0,q1,q2 respectively, where b=√3490/72, a=√530/24, r=31/36. The first three determine the other three magnitudes and signed phase. These are alternative encodings, not four simultaneous subsystems. The earlier unrestricted-dimension result is being specialized to a supplied physical model.

## Exact local statement

For d=(dS,dA,dB), put A=|dA|² and B=|dB|². The token has scalar weight 1−A−B, antisymmetric weight A spread uniformly over three slots and symmetric traceless weight B over five slots. The pointer is I₃/3. The script verifies all diagonal and cross partial traces for the normalized maps. In particular the token state has no off-diagonal sector phases. The marginal cannot distinguish d from its conjugate. Conjugating the entire input configuration reverses its handedness while preserving these populations.

Gauge ⟨q0|d⟩=b. Write ⟨q1|d⟩=a exp(ix), ⟨q2|d⟩=r exp(i(y−φ)), where exp(iφ)=(23+i)/√530 gives the phase of ⟨q0|q2⟩. Subtract the q0 amplitude from the q1 and q2 amplitudes to get

    B = (a²+b²−2ab cos x)/(4w)
    A = (b²+r²−2br cos(y−φ))/(2v).

Let B0=(a−b)²/(4w) and A0=(b²+r²−2br cos φ)/(2v). B0 is a minimum and A0 is a reference value. Set K=br sin φ/v. Then

    B−B0 ≥ ab sin² x/(4w)
    A−A0 = (br/v)[cos φ (1−cos y) − sin φ sin y] ≥ −K sin y.

Insert these into h sin x − j sin y ≥ δ/2 from ONE_PHASE (h,j,δ positive, δ called gap in code). The resulting inequality contains only two local weights and fixed constants.

    √((B−B0)/ΔB) + (A−A0)/ΔA ≥ 1
    ΔB = ab/(4w) [δ/(2h)]² ≈ 1.5057794768433 × 10⁻⁷
    ΔA = K δ/(2j) ≈ 5.5430920138304 × 10⁻⁵.

Hence B=B0 forces A≥A0+ΔA. A≤A0 forces B≥B0+ΔB. These conservative bounds are necessary. They are not an exact characterization of attainable marginal states. They hold also for the conjugated triple by conjugating d back. No sign or carrier needs to be decoded by the token.

## Adversarial controls

* Each target alone is attained. In the predecessor's Gram coordinates, q=v†T G⁻¹Tv is the squared norm of the unique three-coordinate solution for the specified complex overlaps (here v denotes the phase column). On x=0 move y from −t to −π, and on y=0 move x from t to π, t=atan(1/136). Exact checks give q<1 then q>1 on each path. Continuity gives normalized completions. Numerically the two (A,B) pairs are (0.048761245324,0.069291260240) and (0.035792926607,0.069991145931). Their combined target (0.035792926607,0.069291260240) is excluded.
* Release only the q2,d overlap. Put L=(a+b)/2, J=v A0, M=u(1−A0−B0). Choose m=√J exp(iθ) with cos θ=(L²+J−M)/(2L√J) strictly inside [−1,1]. Then d=((L−m)/√u,m/√v,i(b−a)/(2√w)) is normalized and realizes both targets with q0,q1 overlaps b,a. One missing magnitude is 0.861106682506 instead of 0.861111111111. This small difference cautions against assuming experimental robustness.
* The original d=(√u,i√v,−i√w) already satisfies the constraints. All four original token marginals coincide and all pointer marginals coincide. No local change or record is necessary.
* Remove the fixed embedding of the first three rays. A common unitary on the three sector coordinates can send the original fourth vector to any normalized d, including the excluded target above. It preserves every complex Gram entry and the carrier deficit. Thus the deficit and even the full Gram data alone cannot pick a token population constraint. The local restriction depends on how the first three rays sit in the physical sectors.

## Reproduction and next test

Run python token_tradeoff.py and python token_tradeoff_numeric.py here. Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5, SciPy 1.17.0. Exact script checks writer identities, constants, norm crossings and removal construction. Direct sector reconstruction checks both endpoints and 361 radial directions including the repeated endpoint, with no random seed. These computations are author checks. No physical validation or new dynamics is claimed.

Next retain only the three initial token marginals and the relational Gram data. Test all compatible embeddings for survival of the excluded pair. A single admissible rotation preserving those marginals and realizing the pair defeats this weaker premise.