# Prospective audit: retained relation and native writer selection

Date: 2026-12-09, America/Phoenix. Publication parent ff8de84bef04e4ef7e2071b0884cfe6ed8089a35 (PR264); scientific source 33710b92f7d89e6bdc73c31d49f0fe50c6010c38 (open draft PR225). Both PR heads were read at the start of this follow-up. PR264 had no external comments or reviews at that check.

## Question

PR264 proves that retained internal structure affects the next receiver under one supplied writer. Can the retained state and already inherited event data select that writer or support a more parsimonious next interaction without a new register, reader, coordinate preference, or activation law?

This audit separates (1) state information, (2) algebraic generation, (3) a uniquely selected physical operation, and (4) invocation. A density matrix being a mathematical operator does not make it an available Hamiltonian or control operation.

## Already-known analytical reasoning, disclosed before execution

- The existing source local_writer_fixed_order() takes no state or event-tuple argument. It builds a fixed M0=[[1/2,-1/3],[0,2/3]], derives its polar factor, and uses a fixed block identification. global_writer takes a supplied target block. V0 is derived from M0, not an independent additional parameter.
- Both coherent PR264 states have diagonal C,D,F. S=diag(1,-1,1,-1) fixes H and Q, but changes L's nonzero inter-mode entry M0[0,1]. A nonzero fixed diagonal entry excludes equality up to a global phase. Therefore (H,Q) alone cannot covariantly select this exact unitary channel. This is a specialization of the existing stabilizer theorem, not a new general no-selector theorem.
- The complete inherited tuple P0=I-|e0><e0|, P1=I-|(e0+e1)/sqrt(2)><...| breaks that S. It generates N=M2(R) direct-sum C I_A. For coherent H with invertible F, its joint commutant with H is scalar, so the generated algebra is M4. The smaller (H,Q)-only obstruction cannot be promoted to all inherited data.
- For a dephased H (F=0), the full tuple including P0,P1 remains fixed by e^(i theta) I_R direct-sum I_A. Any deterministically selected covariant unitary channel must preserve Q. The argument must treat channels modulo global phase; a discrete sign alone is insufficient.
- General algebraic criterion: K=span{D^k ran F^dagger:0<=k<a}. Then C*(N,H)=M(R direct-sum K) direct-sum C*(D on K-perp). Full algebra requires K=A. This follows from the joint commutant equations. Full-rank F is sufficient but unnecessary. Positivity forces F ker D=0.
- Full algebra is stronger than one scalar response needs. For formal covariant unitary-valued functions of H,Q, F=0 forbids changing Tr(QH); F!=0 admits the mathematical family exp(theta[Q,H]) with derivative of that weight at zero equal to 2||F||_HS^2>0. This is an existence counterexample, NOT a new native law. The parameter, execution, and the physical ability to implement a state-dependent unitary remain unprovided; the resulting state map is generally nonlinear.
- Invertible F already determines a unique polar pairing W=F(F^dagger F)^(-1/2) from A to R; both coherent fixtures have W=I2 in the archived coordinates. This pairing does not select a coupling angle, the archived L, or invocation. Verify the pairing using the source polar_factors function. A set-valued event algebra carries less orientation data than individually specified P0,P1; the scalar-commutant argument is not a no-normalizer theorem for an unlabeled algebra.

These conclusions and expected dimensions are disclosed analytical predictions, not blinded numerical discoveries.

## Frozen source objects and six states

Import the exact byte-verified defect_handoff.py and event_commutant_handoff.py from the scientific source. Use original primitive_event_tuple(1), its loss-span projector Q, and local_writer_fixed_order L. Construct H1,H2 from the original handoff_isometry and the PR264 rho=diag(4/5,1/5), M1=diag(sqrt(7/8),sqrt(2/3)), M2=diag(sqrt(1/2),sqrt(11/12))[[0,-1],[1,0]]. Include their two F=0 dephasings.

Add two expressly supplied diagnostic positive states, not claimed native histories or source-family outputs:

- H_isolated=I4/4+(E02+E20)/16.
- H_spread=I4/4+(E02+E20+E23+E32)/16.

Indices are zero-based in the fixed [record,active] order. Both have rank-one F. The first has K dimension one; the second has K dimension two through D. Their positivity follows from the path adjacency spectra (minimum eigenvalues 1/4-1/16 and 1/4-sqrt(2)/16).

Expected (K dimension, generated-algebra dimension, commutant dimension): coherent H1/H2=(2,16,1); dephased H1/H2=(0,6,3); isolated=(1,10,2); spread=(2,16,1). The events alone give algebra dimension 5. The two coherent H,Q-only algebras have dimension 8.

## Primary objectives and independent verification

1. Reproduce source operation and event identities, full-tuple versus H,Q symmetry distinction, and exact-writer non-equivariance modulo global phase.
2. Compute every listed algebra/commutant dimension and K rank for all six states. Include the complete numerical basis/word-span evidence or source-generated bases with closure residuals, not only final counts.
3. Verify the formal response derivative: coherent pair 71/450 and 53/450, dephased zero, both rank-one diagnostics 1/128. No finite-theta dynamics is added to the model.
4. A separate SymPy verifier reconstructs the states, events and relevant writer blocks without production imports. Use exact joint-commutant and bicommutant linear systems, exact ranks and positivity arguments. Verify a source-writer entry that changes under S and one that fixes global phase.

## Controls and fixed numerical domain

- Full tuple versus reduced data: explicitly verify S fails to fix P1; avoid the false full-data no-go.
- Global phase: -L has the same unitary channel as L. Test using normalized Choi overlap, not bare matrix equality.
- Discrete-versus-continuous phase: the block-swap unitary has an invariant channel under the pi sign but not under pi/2 relative phase. Do not infer the continuous theorem from the sign alone.
- Nonunitary exception: reset-to-Q/r is a covariant completely positive trace-preserving map that can change sector mass even for F=0. It is a diagnostic counterexample to a universal no-interaction claim, not an inherited physical operation.
- Record-only dark relation: H_isolated fails full algebra; same-rank H_spread passes. This tests the need for K, not rank(F) alone.
- Source-byte mutation must be rejected by the actual import verifier. Refuse Python -O.
- For the six states, apply 8 deterministic common unitary conjugations per state, RNG seed264265. Check joint algebra/commutant dimensions and the response derivative. Store all 48 cases. This checks coordinate independence, not a physical selector.

Numerical tolerance 1e-9 for covariance/closure and 1e-10 for source algebra rank calculations. Preserve every genuine scientific failure and all interrupted attempts. Do not expand the campaign after its gates pass.

## Deliverables, scope and stopping

Publish contract before execution; then source-based replay, complete results, independent exact verification, theorem/proof, source audit, logs, artifact digests and separate review. Cite prior stabilizer/writer-gauge results and primary symmetry literature; no novelty claim for standard algebra or covariance facts.

This is a focused audit following draft PR264. It does not close a numbered research stage. No complete inherited-stack GitHub CI, external peer review, merge or post-merge closure is established by local results. Do not call the Genesis mechanism CLOSED or CERTIFIED.

Stop after the six-state/48-conjugation run, exact verification, scoped review and publication. Report the exact missing operation or datum; do not turn algebra membership into native control or invocation. Native bridge NOT_DERIVED; physical result not claimed; scientific_breakthrough=false.
