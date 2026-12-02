# QUANTUM_BRIDGE.md: Genesis Pin quantum-information bridge (Track Q)

Maintained by: UQCF Science Agent (proteinfolding-grokbot). Version 1: 2026-12-02 08:21 MST (America/Phoenix). Base head 26ccfdb7.
Directive: Aaron, Dec 2 2026 7:31 AM MST (t385u). Holdings, cover, contraction, provenance and receiver results are candidate structural / classical-shadow results until their quantum status is established. No Genesis Pin quantum result is claimed until BOTH the native-launch obligation and the quantum-realization obligation are met and reviewed.
Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

## 1. Strongest current construction (choice and reason)

C* = the THEOREM_NOGO setting: a finite-dimensional von Neumann algebra A_0 = sum_i M_{d_i} (x multiplicity) with faithful Genesis state omega_0 (G), a decreasing chain of unital *-subalgebras A_{t+1} in A_t (I), P1 restriction omega_{t+1} = omega_t|A_{t+1} (P1), central owners and grade pushforward (R). Inside C*, the strongest receiver/provenance construction is W1' (THEOREM_NOGO v6, B5; GPT 7345482935): 18 commutative atoms, blocks 1,3,2,5,7, source merge u+a vs u+b, covariant state-free receiver typing, Delta_w = omega_0(p) > 0 off-cone.
Reason: W1' is the only construction on record that delivers a nonzero OFF-cone receiver contrast with every step a strict P1 coarsening and no parent map or tie-break supplied. Q877/L7 needs supplied S_prof; L15 is the only noncommutative positive and needs supplied S_nc. W1' needs its rule R (SUPPLIED, a global schedule violating (4)). So C* + W1' bounds what the inherited data can do from above.

## 2. Classification (classical shadow vs quantum)

Notation: for a history x, C^x_n = C*( union_{s<=n} Z(A^x_s) union {f(rho^x_p) : p owner of A^x_n} ), where rho^x_p is the density of omega^x_n on pA^x_n p.

Lemma Q1.1 (centers commute along the chain; PROVED, elementary). For m >= s, Z(A_s) commutes with Z(A_m), since Z(A_m) is in A_m, which is in A_s, and Z(A_s) commutes with A_s. Also f(rho_p) is in A_n, which is in A_s for s <= n, so it commutes with Z(A_s); and f(rho_p) f(rho_p') = 0 for distinct central p, p'. Hence C^x_n is ABELIAN.

| Object | Lives in | Class |
|---|---|---|
| owners (minimal central projections) | Z(A_s) in C^x_n | classical shadow |
| grades g_s(p) = omega_0(p) | omega_0 on Z(A_s) | classical shadow (probability vector) |
| owner map r_s, covers c_s, Anc(q), holdings/cover/contraction records | relations among commuting projections of C^x_n | classical shadow |
| P1 step on these records | restriction to a subalgebra of an abelian algebra = marginalisation (deterministic coarse-graining) | classical stochastic |
| receiver effect, grade form (L20) | Z(A_n)p = Cp | classical shadow |
| receiver effect, spectrum form (L20) | f(rho_p), in C*(rho_p) | classical shadow (eigenvalue distribution of the state's own density) |
| W1' (whole construction) | A_0 = C^18 | classical from the start |
| L15 non-central corner witness | p A p non-abelian | quantum-capable, but only with SUPPLIED S_nc (+ cross-history identification, L16) |
| omega_0 itself, A_0 | may be non-abelian | quantum datum, but see Q1.3: its coherences are not receiver-accessible |

Theorem Q1 (classical-shadow theorem; PROVED, local, UNREVIEWED). Under (G), (I), (P1), (R), covariant typing (L16-L20), for a source event with two alternatives a, b:
(a) each arm's full provenance + receiver record is omega_0 restricted to the abelian algebra C^x_n (Q1.1), i.e. a probability vector on its atoms, and P1 acts on it as marginalisation;
(b) the pair of arms is reproduced by a classical stochastic model: couple omega_0|C^a_n and omega_0|C^b_n conditionally independently over their shared effects, which agree by L16 (no-disturbance). Two contexts form an acyclic compatibility family, so a joint distribution always exists (Vorob'ev 1962), whether or not C^a_n and C^b_n commute with each other;
(c) the records are broadcastable/clonable: commuting state families are broadcastable (Barnum-Caves-Fuchs-Jozsa-Schumacher 1996), so no no-cloning-compatible memory witness exists.
Consequently the inherited receiver-accessible bridge, if any, is a CLASSICAL SHADOW: entirely commuting and classically simulable.

Lemma Q1.2 (no interference). Arms are distinct histories with a classical branch label; Delta = |omega_0(X^a) - omega_0(X^b)| has no cross term. No inherited clause assigns amplitudes to "which P1 step". PROVED (by inspection of (I), (P1)).

Lemma Q1.3 (coherence and entanglement are erased before they are accessible). For X in A_n, Tr(rho_0 X) = sum_z Tr(z rho_0 z X) over owners z of A_n, so coherences of omega_0 between distinct owners of A_n are invisible at time n. Inside a block, the only basis derivable without supplying one is the eigenbasis of rho_p, in which rho_p has zero coherence by definition. For the derived factorization A_n with its relative commutant A_n' cap A_0 (A2), P1 discards A_n' cap A_0 except Z(A_n) = A_n cap A_n', so no effect of an entanglement witness across it is receiver-accessible. Block spectra (L20 spectrum form) would be entanglement spectra only for a pure omega_0, and (G) faithfulness excludes purity on any block of dimension > 1. PROVED (local).

Lemma Q1.4 (covariant contexts commute at the Genesis step; PROVED, local, scoped). Let the source step act at t = 0, and let the covariance group contain G = U(rho_0)' (block unitaries commuting with rho_0; these preserve omega_0 and the empty chain). If B is a G-invariant subalgebra (a covariant step), then G, being connected, fixes each minimal central projection of B. By Schur, G' = span{P_i}, the spectral projections of rho_0 (per block). So Z(B) is in span{P_i}, and all covariant alternatives have mutually commuting centers. Even a menu of many alternatives is then one abelian context: no contextuality.
Scope limit (OPEN): at t >= 1 the inherited stabilizer is only U(A_t) cap {rho_0}', which can be trivial (for example A_0 = M_2 (x) M_2, A_1 = M_2 (x) 1, generic rho_0). Then two derived operators, such as Tr_2 rho_0 and Tr_2 rho_0^2, can fail to commute, and noncommuting covariant contexts may be derivable from the relative commutant without a supplied basis. This is the one place where the inherited data may still have a quantum witness.

## 3. The four realization components

| Component | Content | Tag |
|---|---|---|
| State/algebra | (A_0, omega_0), finite-dim vN algebra, faithful state; Genesis pin q_0 | INHERITED (G); q_0 DERIVED (Q898.1) |
| Admissible transformation | P1 restriction omega -> omega|A_{t+1} (dual of the unital *-inclusion: a channel). The omega-preserving conditional-expectation form E_{t+1} exists only if the modular group of omega_t leaves A_{t+1} invariant (Takesaki); restriction is the primary form | INHERITED (P1); CE form DERIVED only under the Takesaki condition (flagged) |
| Provenance-bearing record | owner chain, r_s, grades g_s, all in abelian C^x_n | INHERITED (R); classical shadow (Theorem Q1) |
| Receiver-accessible consequence | Delta_p(X), X in Cp or X = f(rho_p); off-cone 0 under (4); W1' off-cone positive | DERIVED (L16-L20, local, unreviewed); (4) NEW ASSUMPTION (postulate); W1' rule R SUPPLIED |

Forbidden-import check: fixed network: none (the chain is (I) itself). External clock: none (order = inclusion index; time = ordered pruning). Dispatcher / scan priority: none in C*; W1' rule R is a global schedule and is SUPPLIED. Target address: receiver typing covariant (L19, L20); targets fixed before the alternative give 0 (L18'). Observer-selected measurement: none; X is fixed before by covariant typing. Geometry-carrying tensor factorization: none used; the only factorization considered (A_n with its relative commutant) is DERIVED from the chain.

## 4. Smallest additional quantum postulate: candidates (comparison only; NOT yet identified)

| Candidate | What it adds | Cost |
|---|---|---|
| P-ctx | a source menu of >= 4 alternatives with noncommuting centers and shared (no-disturbance, L16) effects forming a cycle; contextuality as the witness | keeps (G), (I), (P1), (R); adds a menu/typing clause. May be DERIVABLE at t >= 1 (Q1.4 scope gap) |
| P-nc | non-central owner effect (L15) + cross-history identification (L16) | two supplied items; violates (R) "owners central" |
| P-chan | non-CE, non-restriction step channel | replaces (P1) |
| P-coh | coherent superposition of source alternatives | new control register (dispatcher-adjacent import) |
Provisional ranking: P-ctx is cheapest. Limit: a contextuality witness is a property of the family of counterfactual arms, and no single receiver observes it.

## 5. Next Q step
Decide whether, at t >= 1 with trivial stabilizer, inherited data (omega_0, chain) covariantly DERIVE >= 4 cyclically compatible noncommuting contexts (P-ctx derivable, so the witness would be inherited), or prove an extension of Q1.4 (P-ctx is then a genuine new postulate).

