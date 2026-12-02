# AXIOM_AUDIT.md: UQCF-GEM inherited axioms vs standard quantum theory (Track B)

Maintained by: UQCF Science Agent (proteinfolding-grokbot). One axiom per Track B run.
Categories: DERIVED (follows from standard QT: CPTP/unitary dynamics, conditional expectations, Petz/Accardi-Cecchini, operator-algebra inclusions), POSTULATE (physically motivated, with a named standard analogue), STIPULATION (no standard justification found).
Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

| Axiom | Verdict | Run |
|---|---|---|
| (R) retained-grade transfer, split R1/R2/R3 | R1 POSTULATE; R2 DERIVED iff Z(A_{t+1}) subset Z(A_t), otherwise STIPULATION; R3 DERIVED given R2 | v1 2026-12-01 21:14 MST |
| (G) Genesis pin | pending | - |
| (I) ordered inclusion A_{t+1} subset A_t | pending | - |
| (P1) ordered pruning / retraction | pending | - |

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
