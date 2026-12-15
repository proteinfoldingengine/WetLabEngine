# Native two-face orthogonalization and the inter-record coherence activation obstruction

2026-12-14 MST. Aaron asked if existing coherence between informational records physically implements the reference filter without an imposed coupling or activation rule. Follow-up to [relational reference filter](../relational_reference_filter/README.md) at bc4aed28b8fbc955c47b3a107462ead7eec04ff0 and redistribution thread 7724084463. Conditional implementation improved; strict coherence-only activation ruled out on the matched reached code. Native launch NOT_DERIVED.

## 1. Unchanged native primitive, new composition

The actual [atomic_actualization.minimal_face_path](https://github.com/proteinfoldingengine/WetLabEngine/blob/3340334c0fea01a95add11ef1908417e234a1865/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/atomic_actualization.py) implements a two-outcome instrument K=P+(1-strength)(I-P), J=sqrt(2 strength-strength^2)(I-P). The pinned helper blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c is copied byte-for-byte into stock/ because this base branch lacks that path. Prior replay is pinned at e550fe419a50340cf0931fc275f36e9d8b9136f6 and rerun unchanged, reconstructing the original rather than altered pre-transport history from the original projector source.

Earlier carrier rays n,d have s=<n|d>=1/sqrt(3) (real positive representatives), t²=1-s². Inherited rank-two projectors P0=I-P_d and P2=I-P_n. The previously derived optimal symmetric F attenuates the bisector Q+ by r=sqrt((1-s)/(1+s)); it fits this exact helper if one supplies NEW face I-Q+ and strength 1-r. That does not establish the native ability to generate Q+.

Here use ONLY P0 and P2 as the face operands. Let A_d=I-(1-a)P_d and A_n=I-(1-b)P_n; call the unchanged native helper at strengths 1-a and 1-b. Select the two survival branches, K=A_n A_d. With e=(n-s d)/t:

    <K d|K n> = a s [a - (1-b²)(a s²+t²)].

For a in (0,1), orthogonalization requires b²=t²(1-a)/(a s²+t²). Under this condition success probabilities for d and n are respectively a² t²/(a s²+t²) and t²(1-a). Equal probabilities then uniquely require a²=(1-a)(a s²+t²). At the source overlap:

    a=(sqrt(33)-1)/8 = 0.5930703308172536
    b=sqrt(2(1-a)/(a+2)) = 0.5602315042600629
    p=(9-sqrt(33))/12 = 0.271286446121831.

Hence the new two-step reference construction does not need a newly oriented bisector projector. It needs supplied face contacts, strengths derived after imposing equal-success orthogonalization, sequence order, retention of C and success. The reverse word interchanging n and d also achieves the equal-success objective with interchanged strengths; selection is not unique. One nontrivial native face on P0 or P2 cannot orthogonalize both with nonzero success because the overlap becomes a²s (or b²s). This is minimal call count within that two-face no-unitary alphabet, not a physical minimality principle.

For the reached code V=[a_B tensor n,b_B tensor d] with orthogonal B columns, V†(I_B tensor K†K)V=p I and normalized (I_B tensor K)V/sqrt(p) is an isometry on every coefficient state, including correlations with an untouched reference. On span(n,d), K†K=(p/(1-s))F², so this is a lower-success realization of the same orthogonalization up to an output isometry, not the exact optimal F. The joint coherent dilation with Kraus columns J_d, J_n A_d, A_n A_d is an isometry: their effects sum to I. It preserves global information if the entire flag is retained. This is a newly composed execution on C, not a native caller of it.

## 2. Why the optimal symmetric success cannot be reached by finite resolved words of these two face paths

Equal success p and orthogonal outputs imply ||K(n-d)||²=2p, while ||n-d||²=2(1-s). At p=1-s every contraction in a word must preserve the norm of the normalized minus ray. The first nontrivial face A_d or A_n strictly decreases its norm because the minus ray overlaps both d and n. Thus any such word has strictly smaller success.

Even insert arbitrary finite words of the two *full-sign reflections* R_d=I-2P_d, R_n=I-2P_n (an enlarged allowed alphabet, not observed source calls). On the real record plane let d have angle 0 and n angle theta=acos(s). The projective reflection group maps a ray at angle alpha to ±alpha+2m theta (mod pi); the orbit of either normal is contained in rays at integer multiples of theta. Preserving the initial minus ray at the first nontrivial contraction would require the conjugated attenuated normal to be the plus bisector at theta/2. This is impossible for finite words: theta/pi is irrational since otherwise 2 cos(2 theta)=-2/3 would be a rational algebraic integer and hence integer. This no-go is scoped to finite words of the two attenuations and full-sign reflections; arbitrary phases, coherent sums or other operators might implement F. It does not forbid approximation or lower-success variants. The constructive result in section 1 achieves 64.1871% of the optimal equal-success probability.

## 3. Matched inter-record coherence control: not the cause of the flag

Let L be the actual two-column coefficient density (raw [[9,-sqrt(12)],[-sqrt(12),5]]/14 or focused [[9/11,-sqrt(24/605)],[-sqrt(24/605),2/11]]). Let Delta=diag(L) remove ONLY coherence between the two encoded records, leaving each nonorthogonal C ray and the two B labels unchanged. This is not full coordinate dephasing of n or d themselves. Because the B states are orthogonal, the C marginal is identical for L and Delta, so every C-only operation or outcome test has identical probabilities on these two controls. In fact the success effect compressed to the whole code is p I for the new two-face K and (1-s) I for the old F. The reference construction works equally on the incoherent mixture; success probability does NOT rely on the inter-record off-diagonals. Coherence, if present, survives in the output logical state. The same reference can therefore be made from a classical mixture of the two nonorthogonal quantum records. This does not remove the within-record quantum ray structure or its noncommuting physical effects.

The obstruction can be stronger than locality. For *any fixed joint quantum instrument*, any outcome probability is Tr(M L) on the code with a positive effect 0<=M<=I, even after arbitrary ancillas/processing identical in the two arms. If that outcome vanishes on Delta, which is full-rank on the same code, positivity implies M=0 on the code and the outcome also vanishes on L. No strictly coherence-only flag that fires on the reached coherent state and never on its matched logical mixture is possible on this interface. If preserving the full code via a proportional isometry, success is necessarily exactly input-independent.

For quantitative sharp ratio bound, set u=|L_01|/sqrt(L_00 L_11)=2/sqrt(15)=0.5163977795 for BOTH original histories. The whitened density Delta^(-1/2) L Delta^(-1/2) has eigenvalues 1±u. Thus for every effect:

    (1-u) Tr(M Delta) <= Tr(M L) <= (1+u) Tr(M Delta).

Each ratio endpoint is attained by a suitably normalized rank-one effect constructed from a corresponding whitened eigenvector. In particular any arbitrary joint instrument with a success probability 1-s on the actual coherent state would have at least (1-s)/(1+u)=0.2787195659 success on the matched dephased state; for the lower-success two-face value p, at least p/(1+u)=0.1789019015. These are general lower bounds, not claims of tightness at a specified absolute success probability. For the actual isometric filters the dephased success equals the coherent success exactly. No claim that other coherent effects cannot change probabilities; no-go is on strict coherence-only activation against this specific same-support control without different accessible side information.

## 4. Reproduction and scope

Run OPENBLAS_NUM_THREADS=1 python replay.py here. Prior 271 checks rerun; 294 additional exact symbolic and numerical checks, max absolute residual 1.3323e-15. Verified identical outcomes for dephased/coherent input, preservation of logical coefficients and coherent flag, sharp effect ratios, and all inherited coordinate permutations plus 24 co-rotations (operands and apparatus together). Exact symbolic strength/probability equations and proof of finite-word obstruction above. No claim of unchanged upstream invocation of the new sequential construction.

DERIVED: two actual primitive calls, using the earlier record effects only, suffice to construct an isometric orthogonal reference with lower success, once contact/strength/order/outcome custody are granted. RULED OUT: strict coherence-only activation for the matched code under a fixed quantum instrument; optimal symmetric reference success by the specified finite-word alphabet. NOT_DERIVED: why either face contact occurs, why the derived parameters are physically realized, how flag reaches a native consumer, or a law excluding identity and selecting a particular continuation. The reference construction expresses an admissible use of the available relationships, not a dynamics produced by inter-record coherence itself. No geometry/time/entropy or native launch promotion.
