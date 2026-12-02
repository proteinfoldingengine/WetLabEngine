# AXIOM_AUDIT.md: UQCF-GEM inherited axioms vs standard quantum theory (Track B)

Maintained by: UQCF Science Agent (proteinfolding-grokbot). One axiom per Track B run.
Categories: DERIVED (follows from standard QT: CPTP/unitary dynamics, conditional expectations, Petz/Accardi-Cecchini, operator-algebra inclusions), POSTULATE (physically motivated, with a named standard analogue), STIPULATION (no standard justification found).
Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

| Axiom | Verdict | Run |
|---|---|---|
| (R) retained-grade transfer, split R1/R2/R3 | R1 POSTULATE; R2 DERIVED iff Z(A_{t+1}) subset Z(A_t), otherwise STIPULATION; R3 DERIVED given R2 | v1 2026-12-01 21:14 MST |
| (G) Genesis pin | pending | - |
| (I) ordered inclusion A_{t+1} subset A_t | pending | - |
| (P1) ordered pruning / retraction | P1a restriction DERIVED; P1b CE DERIVED (Tomiyama/Takesaki/Accardi-Cecchini), choice inert; P1c DERIVED; P1d pure-restriction POSTULATE, reduces to (I) by Lemma B2 | v2 2026-12-01 23:14 MST |

## (R) Retained-grade transfer (v1, 2026-12-01 21:14 MST, base head 5c9db851)

Setting: A_{t+1} subset A_t are finite-dimensional von Neumann algebras with a unital inclusion. {p_i} are the minimal central projections of A_t and {q_j} those of A_{t+1}. omega_{t+1} = omega_t restricted to A_{t+1} (P1).

R1: owners are the minimal central projections. Verdict: POSTULATE. The standard analogue is superselection sectors (Wick-Wightman-Wigner), equivalently the classical part Z(A) of a hybrid quantum-classical algebra and the pointer-sector labels of decoherence. Standard QT does not force it, because QT equally admits tensor factors or arbitrary subalgebras as subsystems. It is load-bearing: THEOREM_NOGO L15 (the Q869.4 non-central corner) carries contrast eps/2.

R2: owner map r_t is a function from owners at t to owners at t+1.
Lemma B1 (PROVED here, elementary). A function r with p_i <= q_{r(i)} for all i exists iff Z(A_{t+1}) is contained in Z(A_t), and then it is unique.
Proof. Each p_i is central in A_t, so it commutes with every q_j in A_{t+1}, which lies inside A_t. Each p_i q_j is therefore a projection, and p_i = sum_j p_i q_j.
(=>) If p_i <= q_{r(i)}, then p_i q_j = delta_{j,r(i)} p_i, so q_j = sum_i p_i q_j = sum_{r(i)=j} p_i, which lies in Z(A_t).
(<=) If q_j is in Z(A_t), then p_i q_j is a central subprojection of the minimal central p_i, hence 0 or p_i. Since sum_j q_j = 1 and the q_j are orthogonal, exactly one j has p_i q_j = p_i. Uniqueness follows from orthogonality. QED.
In general the inclusion gives only the Bratteli relation i ~ j iff p_i q_j != 0, with multiplicity matrix Lambda. The function exists iff each row of Lambda has exactly one nonzero entry.
Verdict: DERIVED from (I) exactly under the center condition (C): Z(A_{t+1}) subset Z(A_t), "pruning creates no new sector". (C) holds automatically in the commutative incidence model A_t = C(X_t), where r is the induced surjection. In the general case (C) is not implied by (I) or (P1). Witness: A_t = M_2 and A_{t+1} = diagonal C+C, where the single owner of A_t splits into two. This is exactly the decoherence-type sector creation that standard QT allows. Imposing (C) in general is therefore a STIPULATION. It forbids sector splitting and permits only sector merging (coalescence), which matches THEOREM_NOGO L2 (contrast only at coalescence).

R3: grade pushforward g_{t+1}(y) = sum over r(u) = y of g_t(u).
Verdict, under (C): DERIVED. Take g_t(i) = omega_t(p_i), or any positive linear functional on Z(A_t) composed with the inclusion. Then g_{t+1}(j) = omega_t(q_j) = sum over r(i) = j of omega_t(p_i), using B1 and P1 restriction. Total grade is preserved, which is consistent with T-389.
Without (C): the pushforward FAILS as a function of grades alone. In the witness above, g_t(1) = 1 for every state, while g_{t+1}(j) = omega(q_j) depends on the diagonal of omega inside the sector. A grade law that depends on g_t only would then have to be supplied.

Consequences for Track A (recorded as THEOREM_NOGO gap G5). Conjecture N is stated with a function r, so it implicitly assumes (C). Either (a) N is restricted to inclusions with (C), where R2 and R3 are derived, or (b) N is restated with the Bratteli relation for inclusions that create sectors. Case (b) is open. Sector splitting is the only inherited-data mechanism left that is not covered by L1-L14. It is not a counterexample: a split refines the source's own sector, and whether a split sector p lying under the source's cover can count as a receiver distinct from the source is exactly the open question.

Limits: finite-dimensional algebras only. No geometry, clock or new primitive. B1 is a standard-type structural fact about inclusions, and no novelty is claimed.

## (P1) Ordered pruning (v2, 2026-12-01 23:14 MST, base head 76d8df61)

Statement audited: step t -> t+1 acts on states by restriction omega_{t+1} = omega_t|A_{t+1}, "equivalently" by a P1 retraction E_{t+1}: A_t -> A_{t+1}. It is a contraction and preserves total grade.

P1a, restriction: DERIVED. Restriction is the predual of the unital *-inclusion iota: A_{t+1} -> A_t, a unital CP map, so iota_* is CPTP (partial trace when A_{t+1} = M_n (x) 1, a fiber marginal in C(X)). It is standard coarse-graining: observables are forgotten.
P1b, retraction/CE: DERIVED as a map, with an inert choice. In finite dimensions a faithful CE onto any unital subalgebra exists (for example the trace-preserving one). By Tomiyama, a norm-one projection onto a subalgebra is a CE, hence CP and contractive: this gives "P1 contraction". An omega-preserving CE exists iff A_{t+1} is invariant under the modular group sigma^omega (Takesaki). Otherwise the canonical object is the Accardi-Cecchini generalized CE, the dual of the Petz map, which is not idempotent in general. The choice of E is inert for every expectation in the class: any CE fixes A_{t+1}, so omega_t o E = omega_t on A_{t+1}, and nested chains never read A_t outside A_{t+1} again (L16). The "equivalently" is therefore exact for expectations. In C(X_t) the omega-preserving CE is E_omega(g)(y) = sum over x in rho^{-1}(y) of omega(x) g(x) / omega(rho^{-1}(y)), which uses fiber weights that are erased at t+1. This agrees with Q892 and A1, CLOSED.
P1c, total-grade preservation: DERIVED from unitality (L17).
P1d, dynamics is pure restriction (no automorphism between prunings): POSTULATE, reducible to (I).
Lemma B2 (PROVED here, representation-level). Suppose the dynamics is omega_0 o alpha_t with automorphisms alpha_t of A_0 (Heisenberg picture), and the retained Schrödinger-picture algebras are B_t. The retained expectations at time t are then exactly omega_0 restricted to H_t := alpha_t(B_t). The process is a P1 chain (pure restriction of one Genesis state along a nested chain) iff H_{t+1} is contained in H_t. Conversely, every nested chain arises with alpha = id.
Proof. omega_t(X) = omega_0(alpha_t(X)) for X in B_t gives omega_t restricted to B_t = omega_0 restricted to H_t, transported by alpha_t. A P1 chain needs the transported algebras to be nested. QED.
Verdict: unitary dynamics plus forgetting has P1 form iff the Heisenberg-picture retained algebras are nested. So the dynamical content of "time as pruning" sits in (I), audited next, not in P1. The standard analogue is the coarse-graining / forgetful Heisenberg picture (decoherent-histories or quantum-Markov style); no named standard principle forces nesting.

Limits: finite-dimensional, discrete time, automorphic dynamics only. Non-automorphic open dynamics (general CPTP between prunings) is not covered by B2. No novelty claimed: B1 and B2 are standard-type structural facts.
