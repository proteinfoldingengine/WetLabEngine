# Relative phase selection and the invariant-readout obstruction

December 16, 2026. Conditional mathematical result, pending independent review. Continuation of [fixed quiet-active control](https://github.com/proteinfoldingengine/WetLabEngine/blob/6a275bc1b88cc79a16484e43ad4773be764de60a/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/FIXED_QUIET_ACTIVE.md). Aaron approved investigating whether the existing relationships determine the relative phase and exclude zero, without supplying a clock or trigger.

## Exact phase family

Use the same A,B,C dimension-d factors, c=1/d, P and Q (the two overlapping maximally entangled relationship projectors), H=P+Q, and the active subspace K=Pi+ direct sum Pi-. Let S exchange the two ends. On K, S=Pi+ - Pi-. The null projector is Pi0. The spectral projectors are intrinsic algebraic functions of H, with eigenvalues lambda+=1+c, lambda-=1-c, and zero. In particular Pi- is fixed by P,Q.

For every real phase phi the full-space unitary

U_phi = Pi+ + exp(i phi) Pi- + Pi0

preserves global distinguishability, commutes with S, commutes with H and leaves all states supported in Pi+ unchanged. There is no external clock in this algebraic family, and phi is undetermined by the premises. The map is the identity at phi=0 and the earlier fixed reflection at phi=pi. Each fixed member is input independent. The group composition is U_phi U_psi = U_(phi+psi). Involutivity, if independently required, would reduce the possibilities to 0 and pi modulo 2pi; it still does not select pi or establish why an operation occurs.

On u_k, write u_k=a w_k^+ + b w_k^- and v_k=a w_k^+ - b w_k^- where a=sqrt((1+c)/2), b=sqrt((1-c)/2). Then U_phi u_k=a w_k^+ + e^(i phi)b w_k^-.

The two pair fidelities on u_k and on the uniform mixture P/d are

f_P(phi) = (1+c²)/2 + (1-c²) cos(phi)/2,
f_Q(phi) = (1+c²)/2 - (1-c²) cos(phi)/2.

For d=2 the possible scores include (100%,25%) at 0, (62.5%,62.5%) at pi/2, and (25%,100%) at pi. These are relative changes in fidelity to each declared Bell relation, not copied quantities of information. Sum fidelity and H's entire spectral distribution remain fixed. The opposite active preparation Q/d reverses the two scores under the same U_phi. The quiet preparation Pi+/d remains unchanged. Neither conservation nor these quiet/active constraints select a particular nonzero angle or even exclude zero. The measured pair fidelities themselves cannot distinguish phi from -phi.

## Stronger exact obstruction: all single-occurrence exchange-invariant effects are blind

An effect M with S M S†=M has no off-diagonal matrix elements between the plus and minus parity subspaces. For any density rho supported in K, compress M to K. Its compressed blocks therefore commute with U_phi on K; the diagonal blocks of U_phi rho U_phi† in Pi± are identical to rho's diagonal blocks. Equivalently, the exchange twirl T_S(rho)=(rho+S rho S†)/2 satisfies

T_S(U_phi rho U_phi†)=T_S(rho).

This holds also for mixed or entangled logical multiplicities in K. Thus for any fixed one-occurrence exchange-invariant POVM, every outcome probability is unchanged as phi varies. Any fixed exchange-covariant preprocessing followed by an exchange-invariant readout has the same blindness, since its adjoint pulls the effects back to invariant effects. Even requiring preservation of the distribution of EVERY such accessible observable fails to resolve the phase. The statement is on K, including preparations whose rho has off-diagonal parity coherence; arbitrary input coherences with the common nullspace are not covered. The unitary itself is fully exchange covariant on the whole Hilbert space.

The two pair fidelities differ because P and Q individually are exchanged by S, rather than being invariant effects. The joint relation algebra contains odd observables D=P-Q and an independent odd commutator quadrature i[P,Q]; their expectation contrasts can resolve cosine and sine if a participant can access the physical roles of the two ends. This is a reference/measurement resource, not a mechanism selecting phi. In particular a covariant distributed output with addressed roles is not ruled out by the scalar invariant-POVM theorem. Nonlinear processing of separately acquired pair statistics or multiple copies may carry different operational resources and is outside the theorem.

## Reproduction

Direct full-vector calculations covered 33 angles including both 0 and 2pi, in each d=2..8 (231 phase-dimension cases). For u_0,v_0, verified both pair fidelities, preservation of norm and mutual inner product, the odd fidelity contrast, and every entry of the exchange-twirled density matrix for u_0. Worst residual across all checks 7.771561172376096e-16. Full proof above extends to arbitrary d>=2 and arbitrary input on K. Separate replay is archived alongside this note.

## Interpretation

DERIVED: a complete phase family of quiet-preserving, exchange-symmetric, information-preserving operations. DERIVED: on the active subspace every phase is unobservable to all single-occurrence exchange-invariant effects, despite distinct consequences in addressed pair fidelities. The allowed transformations do not fix their own relative phase or activation. This identifies an exact obstruction to selecting the phase using the invariant relational data of this model.

SUPPLIED: the existing factors, two relation projectors, choice to apply the spectral family and any particular angle. NOT_DERIVED: a physical source of an oriented reference or other invariant way to read the parity coherence, an intrinsic phase selection, an activation law, time or geometry.

Next target: see whether another informational relationship already required by a larger native configuration provides an internally usable reference that permits an invariant comparison of two relative phases (without externally prepared reference, copied state or nominated role). Distinguish access to a phase from its selection and invocation. If zero remains admissible under all native conditions, classify the obstruction rather than declaring a progress rule.
