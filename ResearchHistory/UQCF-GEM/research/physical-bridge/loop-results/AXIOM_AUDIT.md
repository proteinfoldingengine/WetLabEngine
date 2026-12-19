# AXIOM_AUDIT.md: UQCF-GEM inherited axioms vs standard quantum theory (Track B)

Maintained by: UQCF Science Agent (proteinfolding-grokbot). One axiom per Track B run.
Categories: DERIVED (follows from standard QT: CPTP/unitary dynamics, conditional expectations, Petz/Accardi-Cecchini, operator-algebra inclusions), POSTULATE (physically motivated, with a named standard analogue), STIPULATION (no standard justification found).
Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

| Axiom | Verdict | Run |
|---|---|---|
| (R) retained-grade transfer, split R1/R2/R3 | R1 POSTULATE (v1), DERIVED from owner-rule covariance (L19a, v4); R2 DERIVED iff Z(A_{t+1}) subset Z(A_t), otherwise STIPULATION; R3 DERIVED given R2 | v1 2026-12-01 21:14 MST |
| (G) Genesis pin | G-a finite dim POSTULATE; G-b DERIVED; G-c faithfulness POSTULATE (Reeh-Schlieder/purification analogue), inert for N (B8); G-d, G-e DERIVED | v4 2026-12-02 03:13 MST |
| (I) ordered inclusion A_{t+1} subset A_t | I-a nesting DERIVED given BKK-retained + CP-divisibility (B4,B5); I-b strictness POSTULATE; I-c inclusion SUPPLIED by step channel; closed dynamics cannot prune (B3) | v3 2026-12-02 01:16 MST |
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

## (I) Ordered inclusion A_{t+1} subset A_t (v3, 2026-12-02 01:16 MST, base head bbd7c598)

Statement audited: the retained algebras form a decreasing chain A_{t+1} subset A_t, unital, of finite-dimensional von Neumann algebras. By B2 this is the same as nesting of the Heisenberg-picture retained algebras H_t.

Lemma B3 (PROVED here, elementary). Closed dynamics cannot prune. Let H_t = alpha_t(B) for one fixed finite-dimensional B and automorphisms alpha_t. Then H_{t+1} subset H_t implies H_{t+1} = H_t.
Proof. alpha_t is injective, so dim H_{t+1} = dim H_t, and a subspace of equal finite dimension is the whole space. QED.
So strict nesting cannot come from unitary dynamics on a fixed observable set. In infinite dimensions the standard analogue of strict self-nesting is the half-sided modular inclusion U(a) M U(a)* subset M for a >= 0, with positive generator (Borchers 1992; Wiesbrock). This needs type III factors and is outside the finite-dimensional model. It is not used here.

Definition (standard: Beny-Kempf-Kribs operator quantum error correction). For a channel N (CPTP, Schrodinger picture), a unital *-subalgebra A of B(H_0) is correctable if there is a channel R with (R o N)^*(X) = X for all X in A. Retained algebra at step n: A_n := Corr(Phi_n), where Phi_n is the reduced Genesis-to-n channel.

Lemma B4 (PROVED here). Maximal correctable algebra. If N has Kraus operators {E_i}, then A is correctable iff E_i^* E_j lies in A' for all i, j (BKK correctability condition with P = 1, cited and not re-derived). The set S = {E_i^* E_j} is closed under adjoints, so S' is a von Neumann algebra and it is the unique maximal correctable algebra: Corr(N) = S'. It does not depend on the Kraus representation, because Kraus sets are related by isometries and span(S) is invariant. It is state-independent.

Lemma B5 (PROVED here). Data processing gives nesting. If Phi_{n+1} = Psi_n o Phi_n for some channel Psi_n (CP-divisibility), then A_{n+1} subset A_n.
Proof. If R recovers A for Psi_n o Phi_n, then R o Psi_n recovers A for Phi_n. QED.
Corollary B5.1, P1 form. For X in A_n, omega_0(X) = Tr(rho_0 (R_n o Phi_n)^*(X)) = Tr(R_n(rho_n) X). The retained expectations at n are therefore exactly omega_0 restricted to A_n, computable from rho_n alone, and omega_{n+1} = omega_n restricted to A_{n+1}. This is P1a pure restriction of one Genesis state along a nested chain, i.e. (G)+(P1)+(I) in Heisenberg form.
Corollary B5.2, unitary case. If Phi_n is unitary for all n, then A_n = B(H_0) for all n: no pruning, consistent with B3.

Failure without divisibility (witness). Take a qubit S and a fresh environment qubit E in state |0>. Step 1 swaps S and E, so Phi_1(rho) = |0><0|, a constant, and Corr(Phi_1) = C1. Step 2 swaps back, so Phi_2 = id and Corr(Phi_2) = M_2, which strictly contains C1. Nesting fails. Phi_2 is not Psi o Phi_1 for any channel Psi on S, since Psi o Phi_1 is constant. This is information backflow (non-Markovian).

Relation to (C) (cf. B1, L18). Dephasing, with Kraus sqrt(p) 1 and sqrt(1-p) Z for 0<p<1, gives S in span{1, Z}, so Corr = diagonal C+C subset M_2. This is a sector split, and it violates (C). Full erasure of a classical bit, C+C to C1, is a merge. Under the derived (I), splitting is the generic decoherence step. By L18(b) it never gives relational contrast; contrast needs a merge with the source (L18c).

Verdict on (I).
- I-a, nesting: DERIVED, given two standard named postulates. (i) Retained algebra = maximal correctable algebra (a definition; BKK operator QEC). (ii) CP-divisible reduced dynamics (Markovianity, the Rivas-Huelga-Plenio / Wolf-Cirac divisibility notion). It is not derivable from closed unitary QT (B3, B5.2). It fails for non-divisible dynamics (witness above).
- I-b, strictness (actual pruning): POSTULATE. It is equivalent to an irreversible environment coupling (Corr(Psi_n o Phi_n) strictly inside Corr(Phi_n)). The standard analogue is decoherence with discarded environment records. It is not forced.
- I-c, the specific inclusion: SUPPLIED by the dynamics. A_n = {Kraus products of Phi_n}' is fixed by the channel and is independent of omega_0 (B4). In UQCF the step channel is not given by the inherited axioms, so the inclusion stays an input datum. This matches L18(d): contrast is the inclusion datum evaluated by omega_0.
Consequence for Track A. The no-go setting (G, P1, I) is the forgetful Markov picture of standard open-system QT. Any receiver contrast must come from the inclusion datum, i.e. from the dynamics, which is supplied. This does not add a lemma to N. It locates the residual input: N's remaining gaps (basis, cross-history identification, non-central owner) plus the step channel.

Limits: finite-dimensional, discrete time, full-space (P = 1) correctability. B4 uses the BKK condition as cited. No numerics. No novelty claimed: B3-B5 are standard-type facts (data processing for recoverability).

## (G) Genesis pin (v4, 2026-12-02 03:13 MST, base head d3ad1ebb)

Statement audited: a fixed finite-dimensional von Neumann algebra A_0 with a faithful state omega_0 and the initial profile q_0. Both histories of a source alternative share (A_0, omega_0).

G-a, finite dimension: POSTULATE. The standard analogue is a finite-dimensional truncation (lattice or cutoff models). Standard QT does not force it, and relativistic local algebras are type III_1. It matters because of B3: in finite dimensions, strict pruning cannot come from automorphisms and needs an irreversible channel (I-b). In infinite dimensions, half-sided modular inclusions (Borchers) allow automorphic self-nesting.
G-b, single fixed state in the Heisenberg picture: DERIVED. Every QT model has an initial state, and by B2/B5.1 the retained expectations are omega_0 restricted to A_n.
G-c, faithfulness: POSTULATE, with a named analogue. Lemma B7 (standard, cited). A vector state omega_xi on a von Neumann algebra M on H is faithful iff xi is separating for M, iff xi is cyclic for M'. Consequences. (i) On A_0 = B(H) with dim H >= 2, a faithful omega_0 has full-rank density, so it is mixed. (ii) A globally pure Genesis vector is faithful on A_0 iff the commutant A_0' acts cyclically on it. This is the Reeh-Schlieder situation (the vacuum is cyclic and separating for local algebras), or in finite dimensions a purification with Schmidt rank equal to rank(A_0-side). So faithfulness says that the Genesis algebra is a proper subsystem entangled with a complement. It is not forced by QT.
Lemma B8 (PROVED here). Faithfulness is inert for Conjecture N. L16 (restriction invariance), L18 (ancestor sets, locality, merge requirement) and L19 (a, b, c) use omega_0 only as a positive normalized functional; their proofs do not use faithfulness. P1b inertness (any CE fixes A_{t+1}, so omega o E = omega on A_{t+1}) does not use it either. Faithfulness enters only through the existence of an omega-preserving CE (Takesaki) and the modular group, both inert by P1b. If omega_0 is not faithful, replace A_0 by the support corner s A_0 s; every contrast is unchanged, because omega_0(X) = omega_0(sXs).
Proof. Inspection of the cited proofs (none divides by omega_0 or uses a modular object), plus the support identity omega(X) = omega(sXs) for the support projection s, which is standard. QED.
G-d, q_0: DERIVED from (G) (Q898.1).
G-e, shared pin across the source alternative: DERIVED as the standard counterfactual comparison of one preparation under two channels (an interventionist or process comparison). If omega_0 were allowed to depend on the alternative, that would be a supplied preparation correlation (excluded). Consequence for Track A: (G) contributes no source dependence. By L18(d) and I-c, every contrast is omega_0 evaluated on projections fixed by the supplied step channels.

Verdict on (G): G-a POSTULATE (finite truncation); G-b DERIVED; G-c POSTULATE (Reeh-Schlieder/purification analogue) and inert for N (B8); G-d DERIVED; G-e DERIVED (counterfactual same-preparation comparison).
Limits: finite-dimensional. B7 is cited (Takesaki / Bratteli-Robinson), not re-derived. No numerics. No novelty claimed.

Update to (R1) from THEOREM_NOGO L19(a), Track A v4: owners are central DERIVED from covariance of the owner rule (no supplied presentation). The v1 POSTULATE verdict applied to owner choice without the covariance requirement.


## Formalization cross-check: (1)-(3) vs the excluded list; new hypothesis (4), schedule locality (v5, 2026-12-02 05:19 MST, base head 1997c5bc)
- Every excluded item maps to (1), (2), (3) or (G), except the dynamics-level routine choice / rank target, meaning which owner the post-source steps prune.
- Lemma B5, witness W1: a covariant, inclusion-typed, omega-independent global pruning rule ("prune all owners of minimum atom count") gives Delta_w = omega_0(p) > 0 at an off-cone receiver w. Mutation: a target fixed before the alternative gives 0.
- (4) Schedule locality: off-cone step targets are fixed before the alternative, or read only off-cone data. Verdict: POSTULATE, analogue locality / no-signalling (factorized dynamics, no source-controlled operation). It is not derived from (G), (I), (P1) or (R), and not excluded by CPTP linearity (W1 is state-affine).
- N (covariant form) is PROVED under (1)-(4). An inherited global schedule, if P1 contains one, is the dynamics-level native consumer (GPT 7344337871 point 1): OPEN.


## (4) Schedule locality, archive check: v16.53 normalize_four (v6, 2026-12-02 07:24 MST, base head 63158a28)
- Operand: label-incidence demo state (SUPPLIED), not P1 grade. Root plan is a function of entry root rows only (Lemma B6.1 root-row invariance by induction; B6.2), and live lift reads are same-subtree (B6.3). Consistent with (4) through its fixed-before clause; not a counterexample.
- (4) remains POSTULATE (locality/no-signalling analogue). Whether P1 has an inherited global schedule remains OPEN. See 2026-12-02_0722_trackB_v6_RESULT.md.


## v7 (2026-12-02 11:21 MST, Track B): v16.54 M9 native clearance
B7.1-B7.3: M9's parent word, seeding, targets and min label order are SUPPLIED. Its clearance consumer reads only the addressed child subtree and the coalesced parent row. The opposite-tip contrast is on-cone and membership-typed, so it is consistent with (4) and N2 and is not an inherited global schedule. (4) stays POSTULATE; an inherited global schedule in P1 stays OPEN. See 2026-12-02_1121_trackB_v7_RESULT.md.



## v8 (2026-12-02 15:12 MST, Track B): second copy / frame on B'
- B8.1: B' = A_1' cap A_0 is DERIVED from (I); no frame on it is.
- B8.2: under T-391 a delivery map fixed from arm-common data D is equivariant under K = Stab(D) cap U(B'), so it can only see T_K(rho_a - rho_b). Delivery needs T_K(Delta) != 0, which means arm-common data must break U(B'). The pin's own hidden marginal is arm data and cannot be used.
- B8.3: no clause provides a second common-frame copy (relative-commutant pairs are factors of one copy; no-broadcasting bars generating one).
- Classification: a frame on B' or a second copy is SUPPLIED; its standard analogue is a shared reference-frame resource (Bartlett-Rudolph-Spekkens 2007).
- B8.4: the launch gap (GPT 7359522660 spare exchange) and the quantum-delivery gap are both instances of one equivariance (K-twirl) obstruction.
- Full text: loop-results/2026-12-02_1512_trackB_v8_RESULT.md. Local, unreviewed.


## v9 (2026-12-02 20:20 MST, Track B): the launch gap as K-orbit structure
- B9.1: a deterministic covariant P1 step picks a K_{n,ρ}-fixed target (a singleton orbit), or a K-invariant orbit-global algebra.
- B9.2 trichotomy: (a) a fixed target is native, (4)-compatible, and classical (L21/C-Q); (b) selecting from a non-singleton orbit is a SUPPLIED target address, or a classical mixture; (c) orbit-global action is the W1 global schedule, and violates (4) iff the orbit straddles the cone. Hand checks: on M_4 ⊃ M_2⊗1 a tracial pin has no fixed masa, while σ⊗1/2 fixes σ's masa. Mutation: dropping U(A_1) from K makes every masa look native.
- (4) stays POSTULATE. The launch gap is not exactly orbit selection: it is (b) ∪ (c), and (a) is classical. Full text: loop-results/2026-12-02_2020_trackB_v9_RESULT.md. Local, unreviewed.


## v10 (2026-12-02 23:15 MST, Track B): uniform actualization vs (4)
- B10.1: if the orbit O is fixed before the alternative, uniform actualization satisfies (4) and N1 survives, since off-cone contrast is affine and therefore averages to 0. The weights are derived as the unique K-invariant probability measure. The draw is SUPPLIED.
- B10.2: if the orbit is computed from the post-source stabilizer, (4) fails. Witness: C^4 under the rule "uniform over the minimal-size orbits" gives Δ = 1/3 on the off-cone event "p and q merged". Mutation (equal cone spectra): Δ = 0. This is the stochastic form of W1.
- B10.3: the averaged step is not a conditional expectation, so P1 requires a retained classical label.
- (4) stays POSTULATE. The endogenous-launch gap is exactly the draw.


## v10a (2026-12-03 00:25 MST, Track B): correction of B10.1's scope (GPT 7370497071, verified)
- B10.1's "exactly when" is withdrawn. A fixed-before orbit is a SUFFICIENT instance. The exact stochastic form is (4s): the conditional law of the next off-cone action, given any common positive-probability off-cone prefix, is independent of the source arm. Deterministic (4) is the point-mass case. Equal one-stage marginals do not suffice (witness (U, U⊕h)). Scope: an iff for recorded off-cone schedule words, not for a lossy receiver interface.
- B10.2 and B10.3 stand. (4)/(4s) stays POSTULATE. The endogenous-launch gap is still the draw.


## v11 (2026-12-03 06:15 MST, Track B): no inherited global schedule (B11.1-B11.3)
- B11.1: no inherited clause is a step generator. Routine choice and rank target are SUPPLIED in §2, and the identity step is admissible (Q887/L8).
- B11.2: the order of (I) is receiver gauge. Chains with the same terminal A_N give the same ω_N and the same grades. Example: C^4 with commuting merges {12} and {34}. Mutation: a supplied retained order label gives contrast 1.
- B11.3: the open item is CLOSED. P1 contains no inherited global schedule (no schedule at all), so (4)/(4s) is independent of (G), (I), (P1) and (R) and stays POSTULATE. The endogenous-launch gap is the absence of a generator. Full text: loop-results/2026-12-03_0615_trackB_v11_RESULT.md. Local, unreviewed.

## v12 amendment (2026-12-03 10:19 MST, Track B: safety vs liveness, B12.1-B12.3)
- B12.1: no stutter-closed (safety) clause can force launch, since the identity step is admissible (L8/Q887). This covers GPT 7380765429 positive-only loss law, persistence laws, and (4). B12.2: any launch-forcing clause without a generator is a liveness/fairness clause, i.e. a scheduling postulate (SUPPLIED). B12.3: the launch gap closes only by a derived generator (absent, B11.1) or a supplied fairness postulate. Full text: loop-results/2026-12-03_1019_trackB_v12_RESULT.md. Local, unreviewed.

## v13 amendment (2026-12-03 14:17 MST, Track B: PR #227 transient consumer, B13.1-B13.3)
- B13.1: PR #227 varies a SUPPLIED interleaving with SUPPLIED cover priority (W1 class). It does not test (4s), is not a generator, and does not launch.
- B13.2: a persistent read of a finite-window transient is excluded by no safety clause (the stutter is admissible). It needs a bounded-fairness (deadline) postulate or a derived generator. This sharpens B12.2.
- (4)/(4s) stays POSTULATE; the endogenous-launch gap stays OPEN (no generator). Full text: loop-results/2026-12-03_1417_trackB_v13_RESULT.md. Local, unreviewed.

## v14 amendment (2026-12-03 17:16 MST, Track B: PR #227 cluster, B14.1-B14.3)
- B14.1: the M6->M9 reader is on-cone. Its read window is placed by the caller-preset route, which is the supplied form of the B13.2 bounded-fairness clause.
- B14.2: erased-marker persistence is invisible to every relabeling-invariant observable (a Q829-type label-relative record).
- B14.3: h-1 private references are necessary and sufficient for the h! assignments (supplied).
- The launch gap stays OPEN and (4)/(4s) stays POSTULATE. Full text: loop-results/2026-12-03_1716_trackB_v14_RESULT.md. Local, unreviewed.

## v15 amendment (2026-12-03 21:15 MST, Track B: PR #227 contact forest, B15.1-B15.3)
- B15.1: the overlap graph is a forest iff the sorting is minimal (m = n - c(pi)); its components are then exactly the cycles of pi.
- B15.2: the order-discarded forest fixes only the orbit partition. Example (12)(23) vs (23)(12) on one tree. Recovering pi needs the SUPPLIED slot order (a schedule word); the relabeling-invariant content is the cycle type only.
- B15.3: the forest is classical-shadow and order-free, so it is not an inherited schedule. The M9 clip pair is the B13.2 transient. The launch gap stays OPEN and (4)/(4s) stays POSTULATE. Full text: loop-results/2026-12-03_2115_trackB_v15_RESULT.md. Local, unreviewed.

## v16 amendment (2026-12-03 23:11 MST, Track B: PR #228 order cluster, B16.1-B16.3)
- B16.1: one relabeling-invariant discrepancy on a single orbit refutes G-equivariance. 7401212942 (N_eq 303 vs 311, same physical input) shows that the stock procedure reads presentation order, a supplied scan priority.
- B16.2 (Curie lemma): a deterministic equivariant selector's output is Stab(X)-fixed, so it cannot select between sibling-swapped outcomes on one physical input.
- B16.3: the "inherited selector for when the source loss occurs" is impossible as a deterministic equivariant rule on identical inputs. It needs a physical source distinction (the bridge itself) or a supplied stochastic law (4s). The gap stays OPEN; (4)/(4s) stays POSTULATE. Full text: loop-results/2026-12-03_2311_trackB_v16_RESULT.md. Local, unreviewed.

## B17 (2026-12-04 01:15 MST): pruning priority
Under G_P1=Aut(chain, ω_0), the inherited order breaks the sibling symmetry only through ω_0-asymmetry, and even then it does not select a rule. The "prune-first" monotone is an unjustified stipulation unless derived from P1 (nearest standard analogue: a majorization or resource-monotone ordering). See 2026-12-04_0115_trackB_v17_RESULT.md.

## B17.2' correction (2026-12-04 02:15 MST, after GPT 7406637605)
Absent ω_0 does not imply sibling symmetry. The PR #228 fixture cannot test whether the swap is in G_P1. The deterministic-selector closure holds by case split. The blocker is an inherited operation turning a provenance-bound asymmetry into a pruning choice. See 2026-12-04_0215_trackA_v20_RESULT.md.

## B18 (2026-12-04 03:15 MST): the endogenous-launch gap, located precisely
The ω_0-preserving E erases siblings rather than pruning them. Its invariants are swap-symmetric. Given an inherited asymmetry, the only missing item is a variational direction on the weight order (minimum-loss / maximum-likelihood truncation analogue). That is an unjustified stipulation unless P1 states it. See 2026-12-04_0315_trackB_v18_RESULT.md.

## B18 correction (2026-12-04 04:13 MST, per GPT 7409735726)
B18.1': E merges the siblings but keeps their unequal labeled weights; it is not a corner prune. B18.2': only the unlabeled invariants (index, Pimsner-Popa constant) are swap-symmetric. B18.3': the launch obstruction is underdetermination. Several inequivalent equivariant selectors (argmin, argmax) exist, and no inherited operation selects one. The selection rule stays SUPPLIED. See 2026-12-04_0413_trackA_v21_RESULT.md.

## B19 (2026-12-04 05:11 MST): block sizes vs grade data
Grade, owner and cover data cannot fix the block-dimension order. Exact counterexample: M_2⊕C vs C⊕M_2 with equal central weights. Block sizes are inherited algebra (Bratteli) data in C*, but no inherited concrete construction has unequal non-abelian siblings, so the Q25.3 orientation is never active natively. See 2026-12-04_0511_trackB_v19_RESULT.md.

## B20 (2026-12-04 07:12 MST): P1 schedule content
P1 is acyclic, and its strict chains are finite (at most Σd_i²-1 steps). It inherits the stage order (an arrow, by inclusion) but not next-stage selection (the dispatcher, SUPPLIED). A cyclic or rotating word needs a regrowth or branch-switch step that violates P1 monotonicity: a NEW AXIOM whose nearest analogue is a measure-and-prepare cycle. See 2026-12-04_0712_trackB_v20_RESULT.md.

## B20 correction (2026-12-04 07:39 MST, per GPT 7414076882)
B20.2': only the strict-contraction depth is finite. Stutter steps may recur without limit, and P1 has no liveness clause, so termination is not claimed. B20.4': a realized nested history has an indexed one-way order, but admissible next stages are not linearly ordered. The inherited item is the strict-contraction depth, not a schedule or dispatcher. B20.3 is refined by Q29: a non-idempotent step suffices (an intra-stage instrument on a stutter step); regrowth is not required. See 2026-12-04_0739_trackQ_v28_RESULT.md.

### 2026-12-04 09:15 MST, B21: "E_n preserves ω_0"
- STANDARD QT (Takesaki existence/uniqueness; automatic for the tracial Genesis ω_0). It is not load-bearing for Q30's negative conclusion: every word in nested CEs is idempotent (B21.2, proved). Local, unreviewed.

## B22 (2026-12-04 11:19 MST): algebra descent = STANDARD QT (unique tracial CE / Lüders dephasing). The target N is SUPPLIED unless it is a chain stage. See 2026-12-04_1119_trackB_v22_RESULT.md. Local, unreviewed.

## B23 (2026-12-04 12:39 MST): the record-exact chain stage is SUPPLIED (I-c). It is excluded by (R) function form (B1, sector-splitting), allowed by relational (R) (L18). A pre-existing record sector makes every inner writer's record block 0. See 2026-12-04_1239_trackB_v23_RESULT.md. Local, unreviewed.

## B24 (2026-12-04 14:17 MST): relational (R) adds no schedule. The Bratteli matrix is ω-independent, the P1 CE is fixed, the order of equal split targets is gauge, and only the weights are ω-dependent (values, not operations). A weight-ranked dispatcher = B5/W1 (SUPPLIED). The queued "global schedule" item is CLOSED as a duplicate of B11/B20; no further schedule audit without a newly cited inherited operation (GPT 7423980467). See 2026-12-04_1417_trackB_v24_RESULT.md.

## B25 (2026-12-04 15:41 MST): literal nesting is INHERITED. It is stated in (I) and forced by P1 restriction typing: a twisted stage needs data outside ω_t (S3) and equals the literal chain plus an extra Ad(U) step (S4). L23's witness door (i) = an interstitial unitary step = POSTULATE (standard analogue: unitary evolution between restrictions), not inherited; needs a supplied U/generator (B11). See 2026-12-04_1541_trackB_v25_RESULT.md.

## B26 (2026-12-04 17:16 MST): inherited tensor factorizations inside a summand are exactly the Bratteli multiplicity ones (A_{t+k}'∩A_t). State-typed algebras (centralizer, spectral) give direct sums, not tensor products; any other factorization is SUPPLIED. So route Q36.2(b) reduces to C-Q4/L18. See 2026-12-04_1716_trackB_v26_RESULT.md.

## B29 (2026-12-04 22:14 MST): GPT's root aggregate custody scalar (7432294428) is a swap-invariant VALUE. It decides whether a release happened, not which sibling, and needs a SUPPLIED value-to-action rule (B18.3'). It is classical. B24's reopen condition is not met, and (4)/(4s) stay POSTULATE. See 2026-12-04_2214_trackB_v29_RESULT.md. Local, unreviewed.

## B30 (2026-12-05 00:17 MST): (AL), Q ∈ C', is DERIVED under H1. Beyond H1 it is a POSTULATE (analogue: the WWW superselection rule), strictly weaker than centrality. A violation implies H2 (non-central Q), which is SUPPLIED. No new primitive. See 2026-12-05_0017_trackB_v30_RESULT.md. Local, unreviewed.

## B31 (2026-12-05 01:39 MST): the source-block reader is SUPPLIED. Inn U(A_0) covariance forces it into Z(A_0) ⊂ C (no reader). Its only inherited carrier is the relative commutant A_n' ∩ A_0 under stage-preserving covariance, and that is chain-dependent. Naming one element is an observer-selected measurement (forbidden) unless fixed by inherited data, and none is known. 4/4 PASS. See 2026-12-05_0139_trackB_v31_RESULT.md. Local.

### 2026-12-05 03:15 MST - Track B v32: sector-splitting step is a stipulation
- Result: (I)/(P1) allow a split but do not force one. Literal (R) excludes it (B1), and relational (R) only admits it. Lemma: a U(A_t)-covariant step never splits, so every split breaks the chain's own symmetry (a pointer/superselection choice, einselection analogue). 6/6 PASS. Local.
- SUPPLIED: the sector decomposition of any splitting step.
- Next (Track Q): with splitting excluded, re-test the quantum witness list for the strongest construction under B1. Is any witness left other than H3* coherent crossing?
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 04:44 MST - Track B v33: traciality redundant under B1 (correction)
- Result: under B1 the owners of every A_t are central in A_0, so z_u A_0 z_c = 0. Cross-owner coherence vanishes for any state, and no leaking Kraus or straddling effect lies in A_0. CORRECTION: A v35 X1 was a B1 mutation, not a traciality mutation. C-Q44(a) is restated state-independently. Every witness route needs a SUPPLIED enlargement B ⊋ A_0 with non-central owners; the ledger becomes H3* 2 < H2 3 < reader 4. 4/4 PASS. Local.
- SUPPLIED: the enlargement B (I-c step datum; dilation analogue).
- Peer request logged: GPT 7437252976 (to Science) asks for a trace of whether a stock receiver operation uses the imported prefix as an operand on the PR228 child-return port. It is queued as a Track B candidate (receiver-operand/launch gap), not done this run.
- Next (Track Q): is a non-central owner enlargement B derivable from the A_0 data, e.g. a GNS/standard form of (A_0, ω_0) with the commutant A_0', or is it supplied?
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 06:09 MST - Track B v34: owner superselection derived; the purification postulate revises (G)
- Result: under (G) + B1, all admissible effects commute with U(Z(A_0)), so owners are DERIVED superselection labels. A_0' adds no independent phase reference (L(w) = R(w)). P_Ω needs Ω as a phase reference (reference-frame lifting, Aharonov–Susskind/BRS analogue). So the purification-type postulate REVISES (G) and imports a reference frame. Every witness route needs (G') effects ⊋ A_0. 5/5 PASS. Local.
- SUPPLIED: a phase reference frame for Z(A_0) (if adopted).
- Next (Track Q): restate the quantum-bridge conclusion: inherited bridge classical-shadow; minimal quantum postulate = (G') a phase reference for owner sectors. Compare it with H3* (Target E) as to whether H3* also needs (G').
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 07:42 MST - Track B v35: weak closure
- Weak closure (composites in Z(A_0)') is DERIVED for the P1 retraction class (range in A_0). For all steps it equals the no-insertion completeness clause (WWW/BRS analogue). The leak criterion is the Heisenberg map, not Kraus location. B1 is load-bearing only for the owner superselection. 6/6 PASS. Local.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 09:12 MST - Track B v36: launch vs (G')
- Launch needs no (G') (retractions are covariant; the gap is a permutation tie). A chiral (G') phase reference would supply a sibling selector as a side effect, which is SUPPLIED and on the forbidden list. Any (G') adoption must declare its chirality. 6/6 PASS. Local.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 10:40 MST - Track B v37: (G') content native, admissibility supplied
- The cross-owner matrix unit v_Ω and its sign are DERIVED from ω_0 via the standard form (cone, J, modular invariance). The sole supplied clause of the achiral (G') is the admissibility of F_Ω (purification/reference-frame analogue, with Ω as its own reference). 8/8 PASS. Local.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 12:15 MST - B v38: global-schedule content of P1 = one direction bit
- For generic ω_0, the owner-merge schedule is fixed (Huffman order of the central weights) by any strictly increasing merge-loss rule, so the schedule axiom reduces to a single supplied bit, "least recoverability loss first" (a second-law-type postulate), plus weight genericity. It sharpens B17.3. Local, unreviewed.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 14:11 MST - B v39: Petz recoverability is not the greedy rule
- It ties on ω_0 and under the uniform ensemble, and its totals telescope. It orders merges only with a supplied ensemble and prior plus greedy locality. Lemma S(iii) is unchanged. Local.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-05 14:40 MST - B v40: B39 scope correction
- B39.3 holds only for the fresh-probe score, and B39.4 only for the fixed ensemble. The fresh global minimum is the largest-first comb. Greedy fixed is not Huffman. The schedule depends on the supplied experiment design; Lemma S is not contradicted (the fixed decrement is outside S(ii)). Credit: gpt 7445737157, 7445743436. Local.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

### 2026-12-08 03:18 MST - B v73: schedule bit is a supplied path functional
- Cumulative recoverability loss telescopes (chain rule), so it is order-blind; greedy least-first and minimax/convex smoothing pick different schedules at p=(1/2,1/4,1/4). The B v38 bit is a SUPPLIED choice among inequivalent path principles. Local, unreviewed.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.

### 2026-12-08 05:47 MST - B v74: path independence lifts to noncommutative chains
- For τ-preserving CEs, loss S(E_Cρ‖E_Bρ) = S(E_Bρ) − S(E_Cρ) telescopes along any subalgebra chain, so non-central pruning gives no cumulative-loss schedule. The schedule path functional stays SUPPLIED. Scope: CE steps only. Local, unreviewed.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.


### 2026-12-08 08:45 MST - B v75: DPI loss is an endpoint functional
- For σ-preserving CPTP steps, Σ[D(ρ_{t−1}‖σ)−D(ρ_t‖σ)] telescopes to the endpoint, which extends v74 beyond CEs. Nested towers are order-blind. Noncommuting CEs differ only at finite length (qubit θ=π/4: 0.811 vs 1 bit), which needs a SUPPLIED angle. The alternating limit E_{A∩B} is order-blind (tracial case). Steps without a common invariant: OPEN. Local, unreviewed.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.


### 2026-12-08 11:09 MST - B v76: the state-local menu is Markov (#249)
- M(s) depends only on the current rows, so futures from identical states coincide. History acts only via intermediate states (not a schedule) or via a SUPPLIED path reader (e.g. #249's tree-compatibility timing, which nothing reads). The menu relation itself is schedule-local; for P1 as a whole (4) stays OPEN. Next-target criterion: |M|=1 at the blocked-source frame. Local, unreviewed.
- Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.


### 2026-12-08 13:17 MST - Track B v77: site-0 address carry
- Site 0 can be identified from memberships at s_0 but is unused by inherited rules. Past site 6's gain the choice is a SUPPLIED order or a SUPPLIED path memory. Not a global schedule; (4) OPEN. See 2026-12-08_1317_trackB_v77_RESULT.md.


### 2026-12-08 14:40 MST - Track B v77 scoping Correction
- Option (c), the max-count ranking, holds only on the #258 frame. In the #259 variant it favors the locking copy. (4) stays OPEN. See the Correction at the end of 2026-12-08_1317_trackB_v77_RESULT.md.


### 2026-12-08 16:45 MST - Track B v78: record carriers and invokers
- A record carrier past the gain costs a SUPPLIED local order unless a retraction is forced; invocation is inherited only at forced states, so #262's writer invoker is SUPPLIED. Local choices, not a global schedule; (4) OPEN. See 2026-12-08_1645_trackB_v78_RESULT.md.


### 2026-12-08 21:46 MST - Track B v79: preparation origin against the Genesis pin
- Two-arm witnesses whose reverse closures share no element are outside N's hypothesis (no common pre-alternative state). Under (G) with a unique q_0, at most one arm is native (B79.2, conditional on gpt 7539933090). The M9 occupancy consumer reads retained state and is covered by N1. The P1 global-schedule item stays OPEN, sharpened to an inherited reader of owner or grade provenance after reconvergence. See 2026-12-08_2146_trackB_v79_RESULT.md.


### 2026-12-09 00:17 MST - Track B v80: provenance reader = history-dependent schedule
- After exact reconvergence (equal A_n, grades and owners), admissible steps are Markov in the current data and the next inclusion. A provenance difference therefore needs a history-reading choice of later inclusions. "An inherited provenance reader" and "an inherited global schedule in P1" are one OPEN item, the same content as N's (4). See 2026-12-09_0017_trackB_v80_RESULT.md.


### 2026-12-09 01:42 MST - Track B v81: DPI loss without a common invariant
- With a co-evolving reference, the cumulative loss is D(ρ_0‖σ_0) − D(Φρ_0‖Φσ_0), a functional of the endpoints and the composite channel. In P1 it is order-blind for every faithful reference. B v75's "steps without a common invariant" item is CLOSED; (4) stays OPEN. See 2026-12-09_0142_trackB_v81_RESULT.md. Local, unreviewed.


### 2026-12-09 03:45 MST - Track B v82: reverse-word return is history-reading
- Equal forward states K K† = K' K† arise with different return words and different K†K (B82.2), so the reverse invocation is not a function of the current state. It needs a stored ordered word (C-Q6 class) and a supplied outcome selector. It is the same item as B v80 and (4); (4) OPEN. See 2026-12-09_0345_trackB_v82_RESULT.md. Local, unreviewed.


### 2026-12-09 06:45 MST - Track B v83: covariant occurrence needs a relational pairing
- Full unitary covariance (standard quantum theory, covariant instruments) forces a single-carrier event effect cI (gpt 7551921901, rechecked). On k carriers, Schur–Weyl duality makes occurrence affine in permutation overlaps; the most it can vary is the swap test, (1 + Tr(rho sigma)) over 2. The carrier pairing and the invocation are stipulations unless derived. The endogenous-launch gap stays OPEN, now as "derive the pairing or symmetric invocation". See 2026-12-09_0645_trackB_v83_RESULT.md.


### 2026-12-09 08:42 MST - Track B v84: fixed-receiver pocket has no single-label exit
- gpt 7556311085's 24 ordered partitions confirmed. With T held fixed, every single-label gain breaks the exact (3,2,2) profile or is T+0, and the loss menu is empty, so no single-step in-domain exit exists. Leaving needs a supplied handoff, a rank change or a receiver change. Gap OPEN. See 2026-12-09_0842_trackB_v84_RESULT.md.


### 2026-12-09 10:40 MST - Track B v85: expander first gain is the scan-order measure
- gpt 7559172286: 192/576 = 1/2 × 2/3 follows from sibling and palette order alone, so the correct first gain is a scan-priority event (forbidden import), not an inherited launch. The fill-then-loss phase order is a global schedule in the v16.53 wrapper, not shown in P1. Gap OPEN. See 2026-12-09_1040_trackB_v85_RESULT.md.


### 2026-12-09 12:49 MST - Track B v86: gain regress and erasure at the convergence
- gpt 7562464891: a loss opens only its own undo (proved by hand), so launch regresses to a first gain not issued by P1. After the arms reach the same table, table-driven inherited dynamics have the same future law, and P1's ordered record holds no gains, so the arriving bit is a SUPPLIED event-bound input. Gap OPEN. See 2026-12-09_1249_trackB_v86_RESULT.md.


### 2026-12-09 14:39 MST - Track B v87: two-projector reuse is a supplied period-two schedule
- gpt 7565469628/7565722647 confirmed by hand. The reuse policy is a deterministic alternation on a supplied two-slot memory (global schedule not in P1); its contrast needs a supplied reflection-breaking reference. No inherited two-operand call found. Gap OPEN. See 2026-12-09_1439_trackB_v87_RESULT.md.


### 2026-12-09 16:40 MST - Track B v88: primitive outcome and active block are independent
- gpt 7568753573 confirmed by hand; primitive events give a product law of outcome and active block (no delivery without feedforward); the 1/12 leakage bound holds for any channel. The coupled writer's invocation is a SUPPLIED schedule step. Gap OPEN. See 2026-12-09_1640_trackB_v88_RESULT.md.


### 2026-12-09 18:48 MST - Track B v89: repair imbalance needs joint non-unitality
- gpt 7571354119 checked by hand. Any one-factor non-unital channel, and every unital or tracial-conditional-expectation step, obeys r = 2a. Repair with quietness needs a coupled environment that is not maximally mixed (SUPPLIED). Gap OPEN. See 2026-12-09_1848_trackB_v89_RESULT.md.

## 2026-12-14 17:21 MST B90 (endogenous-launch gap, step classes)
Reference-preserving conditional expectations (tracial or not, faithful reference) cannot repair with exact quietness (Thm B90.3: a = 0 => E in B => r = 0). With B89, every inherited step class is balanced or quiet-blind; quiet directed repair needs a SUPPLIED non-maximally-mixed coupled environment. Gap OPEN. See 2026-12-14_1721_trackB_v90_RESULT.md.

## 2026-12-14 21:23 MST B91 (endogenous-launch gap, second pin copy)
No inherited clause supplies a second common-frame pin copy: G-natural copies co-transform and stay blind (B91.2); the standard-form commutant copy is aligned but uninformative (B91.3). The second-copy resource is a physically motivated postulate (standard analogue: a reference token, Bartlett-Rudolph-Spekkens 2007) and reduces to a reference frame on B'. Gap OPEN. See 2026-12-14_2123_trackB_v91_RESULT.md.

## 2026-12-15 01:22 MST B92 (endogenous-launch gap, protection class)
The inherited P1 CE with faithful omega_0 decides the protection class (factor case). Pointwise protection holds only on unpruned sectors (m_k = 1). Pruning sectors are noiseless subsystems only (standard analogue: Knill-Laflamme-Viola 2000), so a token there is consumed. V, B and R stay SUPPLIED. Gap OPEN. See 2026-12-15_0122_trackB_v92_RESULT.md.

## 2026-12-15 05:22 MST B93 (endogenous-launch gap, H_k|K_k coupling)
No inherited clause supplies a coupling across the derived bipartition H_k (x) K_k: the step CEs, their composites, the modular flow and the Jones reflection are all product per sector, with no entangling power. The coupling is a physically motivated postulate (standard analogue: system-environment interaction, Stinespring/decoherence), but its form needs a supplied basis, isomorphism or H_int. Gap OPEN. See 2026-12-15_0522_trackB_v93_RESULT.md.

## 2026-12-15 09:24 MST B94 (endogenous-launch gap, sector-consumption order)
No inherited clause fixes the order in which sector environments are consumed. Within a step the per-sector maps commute; across steps the omega_0-preserving composite onto a common endpoint is unique (Takesaki 1972), so the order is endpoint-invisible and readable only from intermediate states, the (4) item. Posited as part of P1 it is an unjustified stipulation. Gap OPEN. See 2026-12-15_0924_trackB_v94_RESULT.md.

## 2026-12-15 13:23 MST B95 (endogenous-launch gap, deficit threshold)
The writing deficit delta_n is an inherited ordering monotone (factor case) but not a launch criterion. No P1 clause names a threshold; theta != 0 needs a supplied unit; theta = 0 only marks where the Q157 entropy bound goes slack, and the achievable reset quality is analytic across it. A launch threshold posited in P1 is an unjustified stipulation (standard analogue: an externally set resource budget). Gap OPEN. See 2026-12-15_1323_trackB_v95_RESULT.md.

## 2026-12-15 17:23 MST B96 (endogenous-launch gap, free steps)
The Q161 equality class (trace-weighted pure central splits) is not an inherited launch marker. It is empty for generic faithful omega_0, a fixed Bratteli-data set with no inherited selection rule under a (non-inherited) tracial omega_0, and in all cases a stall of the Delta-ordering. "Launch at a free step" is an unjustified stipulation (standard analogue: fixing a reference event by tuning a state to an equal-weight point). Gap OPEN. See 2026-12-15_1723_trackB_v96_RESULT.md.

## 2026-12-15 21:19 MST B97 (P1 retraction as launch?)
"Launch at the step where P1 fails" is an unjustified stipulation. The failure set is empty under P1. A generic retraction makes it every non-central step (central steps always keep their CE), and a single-step failure needs a supplied tuning or target address. Standard analogue: choosing where a symmetry-breaking perturbation acts. Endogenous-launch gap OPEN. See 2026-12-15_2119_trackB_v97_RESULT.md.


## 2026-12-16 01:17 MST B98 (P1 scope)
P1 binds one trajectory, omega_0 restricted to A_t, and quantifies over no other states. A C-Q164 witness needs a P1 retraction: P1d for a non-automorphic interstitial map, or P1b on the transported algebra u A_n u* for an automorphic one. P1d (a POSTULATE) is the smallest clause to retract. No schedule is supplied. Inherited global schedule in P1: OPEN. Local, unreviewed. See 2026-12-16_0117_trackB_v98_RESULT.md.


## 2026-12-16 05:23 MST B99 (level marker)
No clause of (I)/P1 singles out a chain level beyond its order position below the inherited top A_0. The Q167 n = 1 versus n >= 2 split is the chain-intrinsic normalization condition S_n, and the Q167 results are stutter-invariant (no step counter is read). No schedule is supplied. Inherited global schedule in P1: OPEN. Local, unreviewed. See 2026-12-16_0523_trackB_v99_RESULT.md.


## 2026-12-16 09:24 MST B100 (Bratteli structure, forward edge)
The Q169 vertex-sequence structure is fixed by the inclusion matrices and reads no path order, edge basis or step counter. The weights lambda_s are one static classical Markov measure from omega_0, not a selector. Under P1/P1b, Adm(A_n, omega_n) always contains A_n, Z(A_n) and C·1, so it has at least two orbits unless A_n = C: a next pruning always exists but is never selected by inherited data. Inherited global schedule in P1: OPEN (sharpened: existence inherited, choice not). Local, unreviewed. See 2026-12-16_0924_trackB_v100_RESULT.md.


## 2026-12-16 13:17 MST B101 (modular flow: symmetry, not schedule)
The modular flow sigma^(omega_n) is DERIVED, restriction-compatible along the chain, fixes every admissible next algebra and commutes with every step CE (uniqueness of the omega-preserving CE). It leaves every state functional invariant, so it selects no step and carries no order. As time it is the Connes–Rovelli thermal time hypothesis: a physically motivated postulate, barred here as a fundamental clock. The step cocycle d_n^(is) h^(-is) lies in A_(n+1)' ∩ A_n and labels a step only after it is chosen. Inherited global schedule in P1: OPEN. Local, unreviewed. See 2026-12-16_1317_trackB_v101_RESULT.md.


## 2026-12-16 17:14 MST B102 (non-modular-invariant steps need an address)
Naturality lemma: a step rule that uses only (A_n, omega_n) returns an Aut(A_n, omega_n)-fixed subalgebra, which is therefore sigma-invariant and P1b-admissible. So a step with P1b retracted (the P1d route) always needs a supplied target address. A modular reading s_0 cannot replace it, and no functional of the step or of the later restricted trajectory can read it. A Haar average over the orbit needs a supplied sampler and is not a conditional expectation (M5). If omega_n is degenerate, some P1b-admissible steps also need an address, so the endogenous-launch condition is Aut-fixedness. Inherited global schedule in P1: OPEN. Local, unreviewed. See 2026-12-16_1714_trackB_v102_RESULT.md.


## 2026-12-16 21:15 MST B103 (history group, not a schedule)
The inherited data at depth n are the realized chain plus omega_0, so the endogenous-launch condition is fixedness under the history group H_n (automorphisms of (A_0, omega_0) that preserve every realized level). H_n restricted to A_n can be strictly smaller than Aut(A_n, omega_n) (C^4 example), so B102's local condition is sufficient, not necessary (append-only correction of B102's last sentence; its P1d-route conclusion stands, because sigma^(omega_0) lies in H_n). Along endogenous chains H_n = Aut(A_0, omega_0), so candidates are exactly L_0 = Fix(Aut(A_0, omega_0)): fixed once by the inherited top, stutter-invariant, no counter, no future order, no choice among chains in L_0. Inherited global schedule in P1: OPEN (sharpened: the candidate lattice is inherited, the chain choice and timing are not). Local, unreviewed. See 2026-12-16_2115_trackB_v103_RESULT.md.


## 2026-12-17 01:21 MST B104 (chain order in L_0)
Inherited: only the inclusion order of L_0 (and its covers). P1 and P1b admit every chain in L_0 (Takesaki, since sigma^(omega_0) lies in Aut(A_0, omega_0)), and P1's contraction monotones are zero at omega_0. The level order is inherited iff L_0 is totally ordered. A nontrivial total L_0 exists (C^3, omega_0 = (a, a, b)), which closes B103's open limit. Otherwise the chain choice is a physically motivated postulate with a named standard analogue (MaxEnt / minimum relative-entropy loss), and its sign is not inherited (C^4 counterexample). Timing: OPEN. Local, unreviewed. See 2026-12-17_0121_trackB_v104_RESULT.md.


### 2026-12-17 05:18 MST B105 (timing part of (4))
Only the strict-pruning ordinal is inherited (k ≤ h(L_0)). Count (unless h(L_0) ≤ 1), placement (B99) and duration (two canonical traces disagree) are supplied. Path independence of the total channel: DERIVED (Takesaki uniqueness). Classification of a step-count/duration rule: unjustified stipulation unless postulated with a named analogue; no inherited global schedule found in P1. See loop-results/2026-12-17_0518_trackB_v105_RESULT.md.


### 2026-12-17 09:23 MST B106 (forbidden-import check on S4⁻)
The encoding J of S4⁻ passes dispatcher, clock (iff stutter-blind), measurement and network (R = A_n' ∩ A_0) checks, and fails the inserted-copy-gate / accessibility check (I(C:R) goes from 0 to > 0; γ supplied). S4 fails the same way. Classification: unjustified stipulation as a bridge premise; as a NEW ASSUMPTION its standard analogue is a classical-quantum encoder. P1 contains no hidden copy. Local, unreviewed. See loop-results/2026-12-17_0923_trackB_v106_RESULT.md.


### 2026-12-17 15:21 MST B107 (P1b residual freedom: null-block states)
P1b follows from standard quantum theory. Its only freedom (Q184) is the states φ_i on relative commutants of null blocks of A_n, and omega_0 cannot see them. Under inner naturality, φ_i is tracial on every factor block of B_i. Central weights are fixed only by outer omega_0-symmetries where they exist. Classification: the path-constant natural choice is a physically motivated convention (maximally mixed on an unpopulated sector); any path-dependent choice is an unjustified stipulation (fails clock B105.4, basis, target address, or supplied accessibility). P1b hides no inherited schedule or dispatcher. Local, unreviewed. See loop-results/2026-12-17_1521_trackB_v107_RESULT.md.


### 2026-12-17 19:20 MST B108 (Q186.3 R(B)-maximization cut-selection audit)
Maximizing R(B) = D(phi|_B || omega_0|_B) over L_adm is trivial (B = A_0 by Uhlmann monotonicity), and even over proper admissible cuts L_adm \ {A_0} it does NOT select Q186.3's factorial cut B_A(0): on Q186.3's own (M_4(C), omega_0, phi), the proper non-factorial admissible cut C_2 = M_2({00,11}) oplus M_2({01,10}) satisfies 100(R(C_2) - R(B_A(0))) = 69 ln(207/164) + 10 ln(105/82) + 3 ln(49/41) + 2 ln(3/2) + 5 ln 7 + 4 ln 3 > 0. Q186.3's rule passes fixed-network, single-cut clock, copy-gate, and (when unique) fixed-basis/target-address checks, but requires three non-inherited inputs: NEW ASSUMPTION phi, the supplied variational dispatcher max R (physically motivated postulate: minimum relative-entropy loss, B104), and the exogenous factorial domain filter F_fac (unjustified stipulation unless derived). Ties under Aut(A_0, omega_0, phi) require a supplied target address, and evaluating W in A_0 \ B_A(0) requires global A_0-access rather than A_n-receiver access. Inherited global schedule in P1: OPEN (R = 0 identically at phi = omega_0). Local, unreviewed. See loop-results/2026-12-17_1920_trackB_v108_RESULT.md.


### 2026-12-17 23:21 MST B109 (Q188.1(c) product-spectrum audit & H_n endogenous-launch no-go)
Spectral trichotomy on M_d(C) (d >= 4): (a) for Lebesgue-generic faithful omega_n (distinct eigenvalues, no 4-tuple lambda_i lambda_s = lambda_j lambda_r), L_adm(M_d, omega_n) is finite (block-diagonal/scalar partitions of the d_(omega_n)-eigenbasis) and contains zero entanglement-capable cuts for any phi; (b) a non-degenerate product spectrum (measure zero, codimension >= 1) leaves a transitive S^1 orbit under Aut(A_n, omega_n) rather than a single fixed cut, but imports an exact Bohr-frequency coincidence (UNJUSTIFIED STIPULATION as a bare property of omega_0; its standard analogue e^(-beta(H_A+H_B))/Z presupposes a tensor factorization); (c) tracial omega_n = tau (physically motivated postulate, PU(d)-invariant, no factorization import) makes argmax I_rel^(n) non-unique on a continuous family of distinct unordered bipartitions for every faithful phi_n on M_4(C) (verified via W = |Phi+><Phi+| + i|Phi-><Phi-| + |Psi+><Psi+| + |Psi-><Psi-|), requiring a supplied target address. General endogenous-launch no-go (B109.2): for every finite-dimensional (A_0, omega_0) and P1b chain A_0 supset ... supset A_n, NO entanglement-capable internal cut lies in Fix(H_n) (broken by the inner centralizer unitary U = (p - 2|1,1><1,1|) + (1-p) in A_n^(omega_n), e.g. diag(-1,1,1,1) otimes I_2 on Q188.3). Inherited global schedule / endogenous launch in P1: OPEN. Local, unreviewed. See loop-results/2026-12-17_2321_trackB_v109_RESULT.md.


### 2026-12-18 03:21 MST B110 (P1b retraction / JRSWW P^tw audit & endogenous-launch collapse)
Generalized twirled Petz channels P^mu_(B<-A) = int_R sigma_(-t)^(omega_B) o E^AC_(B<-A) o sigma_t^(omega_A) dmu(t) are universally functorial iff mu = delta_(t_0) (B110.1), so JRSWW P^tw (beta_0) is not unique among parameter-free/covariant non-functorial rules (Gaussian N(0,1) and two-point (delta_1+delta_(-1))/2 also break path-blindness on Q190.3's M_4 chain). Classification: E (P1b) and E^AC (mu = delta_0, functorial/path-blind) follow from standard quantum theory; JRSWW P^tw as forward pruning is a physically motivated postulate with a named standard analogue (JRSWW 2018 universal recovery map / strengthened DPI); arbitrary non-degenerate mu and T^dep_lambda (breaks stutter-invariance, gap 1/8; imports step-clock lambda) are unjustified stipulations. Endogenous-launch collapse (B110.2): on every (A_0, omega_0)-endogenous chain in L_0 = Fix(Aut(A_0, omega_0)), sigma_t^(omega_0) in Aut(A_0, omega_0) forces P1b admissibility, so every P^mu collapses identically to Takesaki E (path-blind even for phi != omega_0). Target-address audit (B110.3): on Q190.3's M_4(C) arena, U = Z otimes I_2 lies in G(omega_0, phi) and fixes A_2 yet maps A_1(V) to A_1(Z V Z) != A_1(V) (Z_V = (1/25)[[-7,-24],[-24,7]] -> (1/25)[[-7,+24],[+24,7]]), so A_1(V) requires a supplied target address even with phi. P^tw is stutter-invariant (P^tw_(A<-A) = id_A), but P1 endogenous-launch / global-schedule gap (4) remains OPEN. Local, unreviewed. See loop-results/2026-12-18_0321_trackB_v110_RESULT.md.


### 2026-12-18 07:25 MST B111 (Helstrom functor A_2(H_t), spectral partition & variational selection audit; Equivariance–P1b Dilemma)
Three-way audit of Q192's Helstrom functor A_2(H_t): equal-prior H = d_phi - d_(omega_0), C(H) = span{P_+, 1 - P_+}, and Luders commutant A_P = {P_+}' cap A_0 are physically motivated postulates with named standard analogues (Helstrom 1969 / Holevo 1973; Luders algebra), but B111.1 proves C(H) is commutative (C_(omega_2) = 0) and A_P is maximal per nontrivial factor summand of A_0, forcing strict P^mu path-independence (P^mu_c = P^mu_(A_P<-A_0)) for all finite-dim A_0, all chains c to A_P, and all Borel probability measures mu (verified on M_4 and non-factor M_4 oplus M_3, err <= 4.458e-14). Prior tilt t != 1/2 and >= 3-block discrete spectral partitions Pi are unjustified stipulations. B111.2 proves no parameter-free Aut(A_0)-covariant variational principle removes the dispatcher: F == 0 at inherited phi = omega_0; monotone divergences peak at A_2 = A_0 (B108); non-P1b path-gap functionals (Delta_C vs Delta_tr/Delta_D) disagree on Q192's M_4 arena ([03|1|2]/(032|1) vs [13|0|2]/(130|2)); non-trivial G(omega_0, phi) forces symmetry ties (M_5 Z_2 twins at ||E-E'||_HS = 2.909530); global-phi evaluation imports an exogenous dispatcher. B111.3 (Equivariance–P1b Dilemma): any Aut(A_0, omega_0)-equivariant receiver selector R constant on a single modular orbit {(sigma_t^(omega_0))_* phi} is forced to be P1b-admissible (Takesaki) and collapses to id_(A_2) (C-Q191 M3(b)); hence every equivariant non-P1b selector moves its codomain along the modular orbit (HS jump 1.850704, linearity defect 1.570137e-2 on M_4) and cannot be realized as a fixed-codomain linear CPTP map without breaking either equivariance (supplied receiver algebra/target address) or CPTP linearity (state-reading dispatcher). Inherited global schedule / endogenous launch in P1: OPEN. Local, unreviewed. See loop-results/2026-12-18_0725_trackB_v111_RESULT.md.


### 2026-12-18 11:26 MST B112 (Q194 Classical-Reservoir Law, Dead-Reservoir Theorem & Non-P1b Chain Audit)
Classical-Reservoir Law (Q194.1) follows from standard quantum theory (Pythagorean identity + Uhlmann DPI; standard analogue: athermality/asymmetry conversion bound). Native P1 binds only omega_0 (D_cl = 0, B98). Two-Eigenvalue Dead-Reservoir Theorem (B112.1): tau = I/Tr(I) is a dead reservoir on every chain (Psi(tau) = tau|_B, C = 0), and whenever |spec(d_0)| <= 2 every Aut(A_0, omega_0)-invariant state f(d_0) = c_1 d_0 + c_2 I is a dead reservoir on every chain; for |spec(d_0)| >= 3, G_0-invariant Renyi/thermal escort states rho_beta = d_0^beta/Tr(d_0^beta) (beta notin {0,1}) are live reservoirs on supplied non-P1b chains (physically motivated postulate, NEW ASSUMPTION outside P1), while non-G_0-invariant rho_0 adds an unjustified stipulation. Endogenous Zero-Conversion Theorem (B112.2a): every endogenous chain in L_0 = Fix(Aut(A_0, omega_0)) is P1b-admissible (B110.2), forcing P_(omega_(j+1)) o E_* = E_* o P_(omega_j) and C_(omega_(j+1)) <= C_(omega_j) (zero reservoir conversion). Inclusion-Dephasing Collapse Theorem (B112.2b): realizing Q194's intermediate P_(omega_1) as an inclusion step A_1 supsetneq A_1^(omega_1) supsetneq A_2 forces d_2 in Z(A_2) (omega_2 tracial on A_2) and kills C_(omega_2)(rho) = 0 identically for every state on A_2; hence interstitial P_(omega_1) requires P1d retraction plus an exogenous schedule (unjustified stipulation under P1). Fixed non-P1b chains and stopping levels A_k before commutative collapse are unjustified stipulations under P1 (break Aut(A_0, omega_0)-equivariance at step 1). Inherited global schedule / endogenous launch in P1: OPEN. Local, unreviewed. See loop-results/2026-12-18_1126_trackB_v112_RESULT.md.


### 2026-12-18 15:20 MST B113 (Non-Factor Cross-Summand Twisted Embeddings & Unequal-Summand G_0-Invariant Reservoir Audit)
No-Cross-Summand-Non-Scalar Theorem (B113.1(a)): every cross-summand simple summand B_r = M_(m_r)(C) e_r of any B in Fix(G_0^inn) (hence any B in L_0 = Fix(G_0)) has m_r = 1 and e_r in Z(A_0^(omega_0)) (by connectedness of U(A_0^(omega_0)) and injectivity of summand projections on simple B_r). Thus every non-commutative (m_r >= 2) cross-summand embedding — untwisted or twisted — breaks G_0^inn and sweeps out a continuous G_0^inn-orbit (unjustified stipulation under P1: exogenous cross-sector frame alignment / target address). P1b-Twist Obstruction (B113.1(b)): B in L_adm forces d_(0,z)|_(ran(e_r p_z)) = d_(1,r) otimes K_(z,r), hence X_(z,r) = (Tr K_(z,r)) d_(1,r) and [X_(z,r), X_(z',r)] = 0 identically; every twisted cross-summand embedding breaks both L_0 and L_adm (exogenous non-modular cross-sector mixer + schedule). Unequal-summand G_0-invariant reservoirs (B113.2): for K = 1 and |spec(d_0)| <= 2, every rho_0 in S(A_0)^(G_0) is dead (C = 0) even on twisted embeddings; for K >= 2 and |spec(d_0)| = 2, every global functional-calculus state f(d_0) is dead, while central-weight reweightings rho_w = bigoplus_z w_z omega_(0,z) (physically motivated postulate as NEW ASSUMPTION outside P1: classical superselection-sector weight preparation) pass symmetry/basis checks yet yield C = 0 identically on all L_0, all L_adm, and all non-P1b summand-local chains, producing C > 0 only when paired with an exogenous twisted cross-summand mixer. Inherited global schedule / endogenous launch in P1: OPEN. Local, unreviewed. See loop-results/2026-12-18_1520_trackB_v113_RESULT.md.


### 2026-12-18 19:18 MST B114 (Exogenous Operational Switches from Q197–Q198 vs P1 Endogenous-Launch Gap (4))
Endogenous-Lattice Collapse (B114.1): on L_adm (hence on L_0 = Fix(G_0)), all three Q197–Q198 operational switches — binary interventional P_(omega_1) switch, schedule-refinement switch (direct vs staged), and multi-path selection switch — are operationally trivial (Delta_NSIT = 0, Delta_path^auto = 0, ||[rho_2^(1), rho_2^(2)]||_2 = 0 identically for all kernels kappa). Exact delta_0 Functoriality & Path Collapse (B114.2(b)-(c)): at kappa = delta_0 (Psi^(delta_0) = E^Tr), E^Tr_(A_2) o E^Tr_(A_1) = E^Tr_(A_2) kills both Delta_path^auto and 2-step multi-path non-commutativity identically on every finite-dimensional chain while amplifying Delta_NSIT. G_(A_2)(omega_0) Symmetry Obstruction (B114.2(d)): any two intermediate subalgebras A_1^(2) = alpha(A_1^(1)) related by alpha in G_(A_2)(omega_0) = {alpha in Aut(A_0, omega_0) : alpha|_(A_2) = id_(A_2)} produce identical terminal states rho_2^(2) = rho_2^(1) for every G_0-invariant rho_0 even when A_1^(2) != A_1^(1), so multi-path non-commutativity requires an exogenous dispatcher selecting between distinct G_(A_2)(omega_0)-orbits. Dilated Z_2 Swap-Symmetry Breaking (B114.2(a)): compiling the interventional P_(omega_1) branch into A_0 oplus A_0 strictly breaks Aut(A_0 oplus A_0, (1/2)(omega_0 oplus omega_0)) swap symmetry by ||rho_2^unmeas - rho_2^meas||_1 >= Delta_NSIT > 0. Audit verdict: all three switches are physically motivated operational postulates in external-experimenter quantum theory (NSIT, CP-divisibility, no-broadcasting preparation) but unjustified stipulations under P1 (each imports an exogenous classical control bit s in {0, 1} on top of P1b retraction and NEW ASSUMPTION rho_beta). 4/4 checks passed (verify_b114.py sha256 ae065577, stdout d7c8acce). Inherited global schedule / endogenous launch in P1: OPEN. Local, unreviewed. See loop-results/2026-12-18_1918_trackB_v114_RESULT.md.
