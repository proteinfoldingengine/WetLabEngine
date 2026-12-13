# Intact-record reactivation: a conditional joint-state continuation without a new receiver

2026-12-12 MST | Author derivation and local computational replay | Extends PR339. Scope frozen at 6e909ddee626db19382ab2957053a9d0f8e8b3fd, explicitly recording derivations before the prospective execution. Credits Part 2 onward relay, nonblank receiver and blind-space results in comments 7662441765, 7662898035 and 7662965855. **Native bridge NOT_DERIVED.** Not independent review, CI, merge or certified numbered stage.

## Question and construction

Can a distinction hidden from the unread carrier after the supplied joint range test become consequential again without replacing the actual joint output by a product, supplying a fresh receiver, reading an event label, or selecting an outcome?

Use the same minimal weak-channel writer V from PR338/339, constructed by unchanged record_dilation.isometry_from_kraus. For d>=2, 0<eta<=1, let c=sqrt(1+(d-1)eta)-sqrt(1-eta), lambda=1-c^2/(d+1), b=(1-lambda)/d, p=lambda+b/d, q=1-p, t=p-q, m=t^2. In the Hermitian orthonormal basis F_0=I/sqrt(d), F_j traceless, its Kraus stack is L_0=sqrt(p) I, L_j=sqrt(b) F_j. Its range projector is S=VV†. The complementary state for the mathematical reference input I/d has eigenvalues p and b/d (multiplicity d^2-1). Since p-b/d=lambda>0, the rank-one scalar Kraus sector is unique under a simultaneous environment basis change. Let A be its projector tensor I_d. No individual traceless Kraus basis or donor ray is selected by A. Calculating A from a known writer and I/d is a diagnostic; it does not establish an original physical invocation or require preparing a new blank during the cycles.

For a projection T, the unchanged atomic_actualization.minimal_face_path(T,1) returns T,I-T; both outcomes are applied and summed by the original apply_branch. Write P_T(X)=TXT+(I-T)X(I-T). Start with the full joint state J=P_S(X), including all correlations. Apply P_A and then P_S, always retaining the entire resulting state. No reset, partial-trace-and-replacement, outcome-conditioned choice, new receiver or fresh program token occurs during the continuation. A selection of two operations and their order is supplied; this is not an inherited caller.

## Exact alternating-face decomposition

Define B=AV/sqrt(p), C=(I-A)V/sqrt(q) and U=sqrt(q)B-sqrt(p)C, so V=sqrt(p)B+sqrt(q)C. Both B and C are isometries with orthogonal ranges; V and U likewise. Write D=I-VV†-UU†. Since B spans the whole A range, D is annihilated by A and S. In the (V,U) coordinates A has blocks pI,sqrt(pq)I,sqrt(pq)I,qI, while S=diag(I,0). Thus these two projections act as two qubit-sector projections tensor identity on the logical d-dimensional carrier on this span. They both vanish on D.

For any Hermitian J commuting with S write Y=V†JV, Z=U†JU, H=U†JD, K=DJD. There are no V-U or V-D cross terms. Direct block multiplication of P_S P_A gives Y'=(p²+q²)Y+2pq Z, Z'=2pq Y+(p²+q²)Z, H'=p H, K'=K. In particular after n complete cycles,

    Y_n=(Y+Z+m^n(Y-Z))/2,
    Z_n=(Y+Z-m^n(Y-Z))/2,
    H_n=p^n H, K_n=K.

The full output is V Y_n V†+U Z_n U†+U H_n+H_n† U†+K. The two mode factors are m=t² and p; they may coincide. Both are less than one for positive eta. The conserved blocks Y+Z and K are not new information. The exact asymptotic joint state has equal Y,Z and zero cross block H. The zero-strength case q=0 is outside the decomposition.

Two exact neutral controls: P_S alone on J is the identity, and P_A alone acts locally on the environment and cannot change the carrier marginal. The supplied composition is necessary for the observed reactivation in the matched fixture.

For an intact writer output V rho V†, initially Y=rho and Z=H=K=0. The reduced carrier after n cycles is lambda_n rho+(1-lambda_n)I/d, where lambda_n=[d²(1+t^(2n+1))/2-1]/(d²-1). This follows because the B encoding reduces to identity and C reduces to (d Tr(X)I-X)/(d²-1); cross terms of the two environment sectors vanish on partial trace. The limiting lambda_n is (d²-2)/(2(d²-1)). The logical carrier has not undergone a new logical transformation: this is changing the sector encoding, not renewal of a new relationship or participant.

## Reactivating the exact blind family

Use the agent's matched nonblank receiver construction with d>=3, sigma diagonal, its first two eigenvalues 1/(2d), and the remaining positive eigenvalues summing to 1-1/d. Delta=diag(x,-x,0,...), x=1/72 in the replay, with physical donors rho_+=I/d+Delta/2 and rho_-=I/d-Delta/2. Let tau(rho)=Tr_C(V rho V†) be the writer's unread complementary state. The difference of the first supplied inputs is X=tau(Delta) tensor sigma. The initial full joint difference J=P_S(X) has Tr_E J=0 and Tr(SJ)=0. Equality of the unread receiver and initial success frequency is not physical idleness; the full joint states differ.

Here Delta is traceless and {Delta,sigma}=Delta/d. From basis completeness, B†XB=0, B†XC=b sqrt(p/q) sigma Delta, C†XC=(b²/q)(Delta-{Delta,sigma}/d). Substitution in the V and U embeddings gives Y=(b/d)Delta, Z=0 and U†XV=-b sqrt(p/q)Delta/(2d). Partial tracing the sector population difference gives M=Tr_E[V(Y-Z)V†-U(Y-Z)U†]/2=b d t Delta/[2(d²-1)]. For the U-D cross term, Tr_E(UU† X)=-p b d Delta/(d²-1), and Tr_E(U U† X V V†)=-p b d Delta/[2(d²-1)] using the scalar and traceless encodings. Subtract the V and U blocks (Z=0); add the adjoint. Hence N=Tr_E(UH+H†U†)=-p b d Delta/(d²-1). As the initial marginal difference is zero, the later difference is (m^n-1)M+(p^n-1)N. Exactly,

    Delta_C(n)=f_n Delta,
    f_n=b d/(d²-1) [t/2 (m^n-1)+p(1-p^n)].

For d=3, eta=1/2, lambda=7/8, b=1/24, p=8/9, t=7/9, m=49/81. The first-cycle coefficient is -5/5832 and the carrier trace distance is 5/419904. The signed coefficient reverses between cycles 4 and 5; the exact limit is f_inf=1/128, giving trace distance 1/9216. The revival is small but nonzero. It is not a violation of contractivity: the two full joint inputs never became identical, and the later fixed channel uses them both. No physical timescale is inferred from event counts. This gives a concrete two-mode retention/cancellation mechanism, not evidence of spontaneous activation or a new physical law.

## Executed verification

Local run of reactivation.py used seed 340339, unchanged original module byte identities:
- record_dilation.py: 2b722dc944b0c36361265fcdc6e37bc2d841067b
- atomic_actualization.py: 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c

16 configurations (d=2..5, eta=1/8,1/2,7/8,1), 96 random full joint states and 96 intact writer states, 36 matched blind pairs (d=3..5; three frames per strength), 1,632 cycles, 4 simultaneous environment-gauge changes, 4 excluded eta=0 controls. 24 stock writer calls, 92 stock pointer-state calls, 40 stock face constructions and 8,152 stock branch applications. 6,402 numerical checks; maximum residual 7.105427370843629e-15; tolerance 1e-10. Positivity and trace checked on iterated states. Rational focus f_1 and sign reversal checked separately using Fraction. Large finite n=10000 checked against the analytical fixed-point behavior; exact limit follows from the decomposition. No external scientific review or Actions run.

[Exact executed archive](REACTIVATION_EXECUTED.zip) (5,449 bytes), Git blob 2daa5a9d54555e8fedc423f921115efc8d92afda, SHA256 bf00718c9c3623a06f88b33e613808e3802a21d92e01eddaa52b2b9ce91f6948. Contains reactivation.py, reactivation_result.json and reactivation_run.log, not a regenerated report.
- reactivation.py: Git blob 3bf00dab9a4a49ad7c37fab3d4d927563ec8ff23; SHA256 c09369d64692265922ffed8194153303bf51dac4c9bedeba3adf11cd64fc8a98
- reactivation_result.json: Git blob 9420d4d9c4579a1cbaa09d37cdd5d87821cef137; SHA256 de79e17a28fde9307ae903897751204b194db8602a0672cac815eedc411cd421
- reactivation_run.log: Git blob 9783dbbdb049a4c273c659bab7a501e8dca05cb6; SHA256 6cc6ffc66a5cb4aa2b3c9c499b722f6f7f30df3ac2d3a0d0e32b394584ce159d

Extract ZIP beside the two pinned originals and run OPENBLAS_NUM_THREADS=1 python reactivation.py. Source pins checked before import; floating residuals can vary with numerical libraries.

## Ledger and next distinguishing test

DERIVED: exact block recurrence; retained hidden information can become visible at the original carrier after the fixed full-joint composition, without a further supplied receiver or replacement product. Conditional modes and exact nonzero limiting contrast.

STILL SUPPLIED: donor-to-receiver initial routing and tensor factors, writer, original first face invocation, selection of the scalar-sector face, joint operation strength and order of subsequent faces. The code calls the original routines through a new composition; it does not locate an unchanged native caller. No new participant is created or selected, no physical occurrence or native active/idle control is derived, and the original retained joint distinction is not newly produced information.

NEXT: trace an original operation that, from the actual post-range joint state, determines and activates the appropriate alternative face without an analyst's ordered call, including a matched idle case. If none follows from the existing axioms, isolate that selection/activation assumption. Do not mistake a repeating diagnostic sequence for self-starting physical recurrence. Native bridge NOT_DERIVED.
