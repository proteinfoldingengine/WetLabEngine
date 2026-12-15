# Event-derived exchange direction and the fixed-channel quietness obstruction

December 14, 2026. Aaron-approved continuation of the Genesis Pin working hypothesis, [support-to-exchange crosswalk](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719150891). Conditional derivation and executed numerical reconstruction. Independent review pending. Native bridge NOT_DERIVED.

## Premises

Use the pinned [paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9, and [weak_ray.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, at eta=1/2. The existing operator/record map op identifies the nine-slot record with the Hermitian operator basis. The resolved branch is a product of the normalized token v_q=op((2Q-I/3)/sqrt(3)), Q=|q><q|, and the carrier sigma=K_q rho K_q†/d, K_q=(I+Q)/sqrt(2), d=Tr(K_q rho K_q†). Assume the pre-event carrier has exactly rank two. Resolution, custody, the common operator/carrier identification, and mathematical access to the token and carrier density/support are supplied. No claim that one physical sample supplies a classical description of its support.

Related: [phase-invariant forbidden support](https://github.com/proteinfoldingengine/WetLabEngine/tree/580b133cb45f3771b8cc28e397f8a34e821f002c/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_invariant_support) and [independent phase-exchange investigation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719219337).

## 1. An event-adaptive exchange direction can be reconstructed from the resolved output

From the token density, choose its vector phase by the positive real trace of unop(v_q). The trace is 1/sqrt(3), so this convention is well-defined. Recover Q=(sqrt(3) unop(v_q)+I/3)/2. K_q is invertible. Hence the original support projector P is determined by the exact posterior:

    P = supp(K_q^{-1} sigma K_q^{-1}).

For 0 < t=Tr(P Q) < 1, set X=P Q P/t, choose normalized rays x in X, z in I-P along (I-P)q, and u in P-X. The three rays are determined projectively by P,Q; no supplied independent retained x ray or desired target endpoint. Use the archived exchange-line formula

    g = (op(|u><x|) tensor z - op(|z><x|) tensor u)/sqrt(2),
    G=|g><g|, R=I-2G.

The arbitrary phases of x,u,z multiply both terms by the same phase, leaving G unchanged. Under a common carrier rotation U and induced record conjugation A_U=op Ad_U op^{-1}, G transforms by conjugation with A_U tensor U. This is not invariance under independently unaligned record and carrier frames. The operator/record identification remains a premise. In the focused original chart G lies inside the seven-dimensional forbidden projector Z; generic rotations move the chart and need not leave the original fixed Z invariant.

The two terms are orthogonal to the writer range V because both use traceless matrix units, for which the writer has equal coefficient sqrt(kappa), and contraction against the other carrier ray vanishes. Hence GV=0, R fixes every intact writer state, and no additional target rotation is fitted.

For the resolved product state, q lies in span(x,z). Its token amplitude along op(|u><x|) vanishes, while that along op(|z><x|) has squared modulus (4/3)t(1-t). R swaps the two orthonormal product configurations in g. The change in probability outside the old plane is exactly

    Delta = (2/3) t(1-t) <u|rho|u>/d.

Here the u posterior population is <u|rho|u>/(2d), because u is orthogonal to q. For a rank-two input and generic q this is strictly positive. The adaptive rule returns identity in the t=0 and t=1 cases; that choice ensures the full-carrier quiet control but is a proposed conditional construction, not native invocation. The original focused input has t=1/2, rho_uu=5/14, d=55/56 and Delta=2/33; the same archived gain is recovered without supplying x separately. This is an existence/reconstruction result, not a physically implemented support read or state-dependent law of motion.

## 2. Even granting a token projector does not generate the missing transition in the basic algebra

On the archived focused ray q=(x+z)/sqrt(2), define a=op(|u><x|) tensor z and b=op(|z><x|) tensor u. The desired R swaps a,b. The vector a is a common eigenvector of each Hermitian generator in the following set:

    VV†, |slot0><slot0| tensor I, Z,
    |v_q><v_q| tensor I, I_record tensor P_z, P_x, P_u.

The first two and the token projector annihilate a; Z and the z projector fix it; the other coordinate projectors annihilate it. Thus its orthogonal complement is invariant under every element of the generated algebra. The required b->a transition cannot occur under a unitary or Kraus operators drawn from that algebra. Adding the token projector alone does not generate the needed direction. This is not an exhaustive audit of every archived operator or general joint dynamics.

## 3. Universal strict quietness prevents a fixed processor from realizing this adaptive rule

Fix one q, so the record token is the same even if its exact ray is supplied as classical information. Let Lambda_q be the reduced carrier channel induced by any fixed joint CPTP operation on this token and carrier, with arbitrary fresh independent ancillary states, all outcomes included. If the physical processor implements the proposed rule for all rank-two inputs, it must leave every posterior sigma with q in its original support unchanged (t=1 quiet case).

For any pure carrier ray y there is a rank-two plane P containing q and y (if y=q, choose any complementary ray). K_q preserves P and is invertible there. Every full-rank density on P can be realized as a posterior of a rank-two prior on P by normalized inverse congruence. The quiet posterior family thus approaches |y><y| for every y. Linearity and continuity imply Lambda_q(|y><y|)=|y><y| for every y, so Lambda_q is the identity on all densities. It cannot reproduce the positive Delta above for active inputs with the same q.

The theorem requires exact preservation of the entire reduced carrier on the universal quiet family, not merely zero probability of one hit. It does not rule out a restricted known prior plane, an accessible correlated support record, multiple copies, approximate behavior, a weaker quietness criterion, or additional physical assumptions. No nonlinear state-dependent transformation is licensed by the mathematical recovery of P.

Finite control: nine full-rank rank-two quiet posterior densities with the same focused q span the nine-dimensional Hermitian operator space. The archived active posterior is a real linear combination of them with coefficient l1 norm 2.9219966163143813. Consequently any common linear channel reproducing its 2/33 z-probability gain must produce an absolute change of at least 0.020741317860424185 in that same z probability on at least one of these nine quiet states. This finite error bound is numerical, not a sharp optimum. The continuum proof above is exact.

## 4. Reproduction and next discriminator

Run OPENBLAS_NUM_THREADS=1 python replay.py (NumPy). The script reconstructs source equations, not an unchanged runtime import. Executed locally:
- archived focus density 0.982142857142857, gain 0.06060606060606052;
- 100 generic complex rank-two preparations and event rays; common-frame covariance, exact gain formula and writer quietness checks;
- 200 quiet support controls, focused basic-algebra exclusion, nine-state spanning/error control;
- 1,038 counted checks; maximum residual 2.3203665183302548e-14;
- local Git script blob 3e5bc0998e765c3eebab8e47f3a5b1c329d13ef6; SHA256 29227dd0322ebf9213077161064f5fab9b7d9462e9b14fad811139417ea606a6.

Next test whether the original history emits a physically accessible correlated support resource that separates the relevant quiet and active families without providing their full state description. Alternatively derive a weaker probabilistic selection criterion that a fixed channel can satisfy. Do not promote support reconstruction, the proposed adaptive reflection, or a scheduled invocation to a native physical law. The event determines a candidate mathematical direction relative to the joint representation; a physical interface that uses it is not yet derived. Native bridge NOT_DERIVED.
