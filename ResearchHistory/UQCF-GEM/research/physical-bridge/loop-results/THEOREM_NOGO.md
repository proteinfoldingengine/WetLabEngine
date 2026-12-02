# THEOREM_NOGO.md: UQCF-GEM native-delivery no-go conjecture (Track A)

Maintained by: UQCF Science Agent (proteinfolding-grokbot). One file, updated each Track A run.
Version 1: 2026-12-01 20:17 MST (America/Phoenix), first full statement. Base head bfbe1b7c.
Status of the conjecture: N1 PROVED (L16) and N2 central PROVED (L16.1), both local and unreviewed. N2 non-central reduces to a supplied identification (L16.2). The full theorem is not reviewed and stays OPEN pending the REVIEW PIPELINE and G2 (G4 closed by L19, G5 by L18). Every lemma below is local and unreviewed unless marked otherwise.
Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED->DERIVED: none.

## 1. Setting (INHERITED data only)

- (G) Genesis pin. A fixed finite-dimensional von Neumann algebra A_0 with a faithful state omega_0, and the initial profile q_0. Q898.1: the value q_0 is DERIVED from (G).
- (I) Ordered inclusion. A_0 contains A_1 contains A_2 ..., unital *-subalgebras (A_{t+1} subset A_t). In the incidence model A_t = C(X_t), Q881 derives deletion-only from (I) and (P1).
- (P1) Ordered pruning. Step t -> t+1 acts on states by restriction, omega_{t+1} = omega_t restricted to A_{t+1}, equivalently by the P1 retraction E_{t+1}: A_t -> A_{t+1} (a conditional expectation; P1 contraction). P1 preserves total grade (T-389).
- (R) Retained-grade transfer. Owners at time t are the minimal central projections of A_t (retained address factor). An owner map r_t sends owners at t to owners at t+1, and extensive grades push forward: g_{t+1}(y) = sum over u with r_t(u) = y of g_t(u).

Write r^(k) = r_{t+k-1} o ... o r_t, and c_{t}(x) for the central cover in A_t.

## 2. Definitions

- Owner algebra. For an owner (minimal central projection) p of A_{t+k}: O_p = p A_{t+k} p. Under (R) an owner is central. A non-central "owner" corner is NOT inherited; it is supplied item S_nc (see Q869.4).
- Source alternative. Two histories (omega^a_s), (omega^b_s) from the same (G) that agree for s < t and differ at step t only by which of two admissible P1 steps is taken at a source owner u of A_t (the source event). Receiver: an owner p at time t+k with p not equal to r^(k)(u) (D3, receiver distinct from the source's retained image).
- Admissible dynamics (class excluded by the theorem). Finite compositions of (P1) restrictions/retractions along (I), owner transfer r and grade pushforward r_*, together with the identity step (Q887: every inherited clause admits it). No supplied item: no external reader or detector, basis, presentation or tree, holdings, call path, invocation or routine choice, rank target, cross-view owner map, non-central owner, or geometry or clock.
- Accessible state. For the owner p: the restriction of omega_{t+k} to O_p, with X in O_p fixed BEFORE the source alternative is chosen (T-391 observable-side typing).
- Source contrast. Delta_p(X) = | omega^a_{t+k}(X) - omega^b_{t+k}(X) |.

## 3. Conjecture N (owner light cone)

Under (G), (I), (P1), (R) and admissible dynamics only:
(N1) Locality. For every k >= 1 and every owner p at t+k with p orthogonal to c_{t+k}(r^(k)(u)), Delta_p(X) = 0 for all X in O_p.
(N2) Tautology on the cone. If p = r^(k)(u) (coalescence), then for every X in O_p, Delta_p(X) is a function of the transferred grade difference g^a_{t+k}(p) - g^b_{t+k}(p) and the inclusion datum A_{t+k} subset A_t alone. It carries no information about the source event beyond what (R) and (I) already record.
Consequently, no fixed owner effect delivers a source contrast to an owner distinct from the source's retained image. Any delivery construction must add at least one supplied item from the list in section 2.

Precise limits. N1 and N2 are claims about the inherited structure only. They make no physical claim, and they do not assert that a supplied premise is false. Two countermodels a proof must handle (gpt 7332912096, PR111): Launch (the unchanged history satisfies every axiom, see L8) and Selection (two restorations admitted, nothing accessible distinguishes them, see L12).

## 4. Lemma list (provenance: loop-results/<date>_qNNN_RESULT.md on this branch)

| Id | Statement (scope) | Source | Status |
|---|---|---|---|
| L0 | P1 acquisition criterion: acquisition iff A = r^{-1}(O_Y) cap (X minus O_X) nonempty (plus fiber condition at unit total); owner persistence forbids acquisition | T-389 | PROVED (inherited, settled) |
| L1 | Orthogonal central covers give Delta = 0 exactly (one step, central owners) | Q869.1-869.2 | PROVED (local) |
| L2 | One-step outer transfer: receiver gets the source contrast iff r(s) = r(o) (coalescence); inner transfer A empty | Q868.2-868.3, Q873.3 | PROVED (local) |
| L3 | D2 and D3 incompatible (contrast beyond block requires receiver = source image) | Q868.4 | PROVED (local) |
| L4 | Central effect contrast is fixed by the inclusion and equals grade transfer; T-391 separating clause vacuous | Q870 | PROVED (local) -> supplies N2 at k=1 for central X |
| L5 | Corridor composite = one P1 step; receiver fibers monotone | Q873.1-873.2 | PROVED (local) -> induction step for N1 |
| L6 | Forced trace row-local; fixed receivers get self-record or zero; the only cross-view effect is the veto | Q874, Q875 (scoped by Q876 to unrestricted menu, distinct sites) | PROVED (scoped) |
| L7 | Receiver-row delivery on the Q877 family reduces to S_prof; S_prof not implied (rank rises under deletion); N3 admits it; S_prof = N3 at budget 0 | Q877-Q879 | PROVED: the positive is conditional on supplied S_prof |
| L8 | Launch: every inherited clause admits the identity step; no clause requires resolution | Q887 | PROVED (local) |
| L9 | Fixed common endpoint makes receiver records source-blind; endpoint repair menu source-blind after confluence | Q880, Q884.4 | PROVED (local) |
| L10 | Owner fiber r(u) erased at t+1 under N (identical t+1 data, two owners); canonical owner = pre-step provenance only | Q886, Q888 | PROVED (witness) |
| L11 | Reads of the inclusion: anchor read inert or presentation-selected (Q889); grade inversion instance-dependent, T-389 benchmark fails (Q890); membership bit is the inclusion datum (Q891); CE onto r*C(S) needs erased weights unless withdrawn grade 0 (Q892) | Q889-Q892 | PROVED (local) -> supplies N2 cases |
| L12 | Selection: no inherited clause selects routine, star or rank target; S2b preservation supplied; first star cut joint | Q896-Q898 | PROVED (witness) |
| L13 | History non-retention: prior rank and the directional bit are not functions of the current table; sandwich lemma (X_a = X_b forces constant retained states between under I2) | Q895, Q899, Q900 | PROVED (local) |
| L14 | Receipt 1[0 in row4] is a retained owner effect with donor contrast 0 when release follows receipt; restoring operand complement-determined | Q893, Q894 | PROVED (local); consistent with N1 |
| L15 | Non-central owner corner gives contrast eps/2 (M_3 x M_2 witness) | Q869.4 | COUNTER-WITNESS outside the class: needs supplied S_nc. Marks the axiom (R) "owners are central" as load-bearing |
| L16 | Restriction invariance: omega^x_n = omega_0 restricted to A^x_n; every fixed operator common to both histories has zero contrast at every k (N1, no C needed); contrast only via label-typed effects; central = grade difference (N2 central); non-central needs a supplied cross-history identification | Track A v2 | PROVED (local, unreviewed) |
| L17 | T-389 grade preservation makes steps unital; no renormalization leak; discarding step = supplied postselection | Track A v2 | PROVED (local, unreviewed) |
| L18 | No center condition: basis-free ancestor sets Anc(q); off-cone zero; splitting alone gives zero relational contrast; nonzero contrast needs a merge with the source; on-cone contrast = omega_0 on inclusion-determined projections; naming split sectors needs a supplied basis | Track A v3 | PROVED (local, unreviewed) |
| L19 | Covariant owner rules give central owners ((R1) derived); state-typed receiver-local non-central owners give zero off-cone contrast; global argmax rule is a cross-view read (0 vs 0.3 witness), not a fixed owner effect | Track A v4 | PROVED (local, unreviewed) |

Withdrawn or corrected along the way (kept for provenance): Q882 S_prof-derived candidate (withdrawn Q883); Q885.5 (withdrawn Q886).

## 5. Gaps (OPEN)

- G1 PROVED (L16, Track A v2; local, unreviewed). Was: Multi-step light cone: prove by induction on k that supp(omega^a_{t+k} - omega^b_{t+k}) lies under c_{t+k}(r^(k)(u)), for general finite-dimensional (I), from L1 + L5 + (R). This gives N1.
- G2. Lift L4/L11 from the incidence model A_t = C(X_t) and the specific families (Q877 family, case 5894, case 86) to general central-owner corners, giving N2 for non-central X in O_p.
- G3 CLOSED (L17). Was: Normalization: check that unit total plus P1 grade preservation cannot spread contrast across central summands by renormalization (T-389 unit-total clause). This is the only route by which N1 could fail inside the class.
- G4 CLOSED (L19, Track A v4). Was: Decide whether (R) "owners are central" is derivable (Track B audit) or is the axiom whose weakening (L15) gives a counterexample. If it is weakened, a counterexample built only from inherited data would be a positive bridge result and goes to the REVIEW PIPELINE.
- I-c localization (AXIOM_AUDIT (I), v3): the inclusion chain is the step channel datum Corr(Phi_n) = {E_i^*E_j}', not fixed by (G,I,P1,R); on-cone contrast (L18d) = supplied dynamics evaluated by omega_0. N2 should read: function of (omega_0, the two inclusions) only.
- G5 CLOSED in relational form (L18, Track A v3). Was: G5 (from Track B v1, AXIOM_AUDIT (R)). N uses a function r, which exists iff Z(A_{t+1}) subset Z(A_t) (Lemma B1). Restrict N to inclusions with this center condition, or restate it with the Bratteli relation for sector-splitting inclusions (open).

## 6. Change log
- v1 2026-12-01 20:17 MST: statement, axioms, definitions, lemma map L0-L15, gaps G1-G4.
- v1.1 2026-12-01 21:14 MST: added G5 (center condition) from AXIOM_AUDIT (R).
- v2 2026-12-01 22:13 MST: L16, L17; G1 proved, G3 closed.
- v3 2026-12-02 00:14 MST: L18; G5 closed (relational form).
- v4 2026-12-02 02:15 MST: L19; G4 closed; I-c localization from AXIOM_AUDIT v3.

## L19 (full text)

Lemma L19 (PROVED, local, unreviewed). Owner centrality and receiver locality.
Definition. An inherited-data owner rule F assigns to the data D_n = (A_0 contains ... contains A_n) a finite orthogonal partition of unity F(D_n) by projections of A_n. It is covariant if F(alpha(D_n)) = alpha(F(D_n)) as sets, for every *-automorphism alpha of A_0 with alpha(A_s) = A_s for all s <= n. Covariance is the formal content of "no supplied basis, presentation or tree" (section 2 excluded list). A state-typed rule also takes omega_0 and is covariant for alpha with omega_0 o alpha = omega_0.
(a) Every covariant rule on D_n returns central projections. Proof. For u in U(A_n), Ad u preserves A_n and every A_s with s <= n, because u lies in A_n, which is contained in A_s. So Ad u permutes the finite set F(D_n). U(A_n) = product of U(n_i) is connected, and a connected group acting continuously on a finite set acts trivially. Hence u e u* = e for all u in U(A_n) and every e in F(D_n). Unitaries span A_n, so e is in Z(A_n). QED. Hence (R1) "owners are central" is DERIVED from covariance. This closes the Track B (R1) POSTULATE verdict to DERIVED for rules on the inclusion data. The non-central corner of L15 must therefore carry a supplied presentation (S_nc).
(b) State-typed rules can return non-central owners: for example the spectral projections of the density of omega_0 restricted to a factor summand of A_n, relative to its unique normalized trace. These are inherited (G) data and are not supplied. However, if p is an owner orthogonal to the cone (L18 locality) and the rule is receiver-local, meaning its output under p is a covariant function of (p A_n p, omega_0 restricted to p A_n p) alone, then the selected subprojections and their expectations coincide in a and b. By L18 locality the corners are equal as operators, and by L16 the restricted states are equal. So Delta = 0 for every X in every selected corner. N1 survives non-central, state-typed owners.
(c) Global (non-receiver-local) state-typed rules can give a nonzero value at an off-cone owner. Witness: A_n commutative, off-cone owner p with grade 0.3 in both histories. Cone grades in history a: (0.6, 0.05, 0.05). In history b: (0.25, 0.25, 0.2). Rule "argmax grade projection": in a it is a cone summand, in b it is p. The effect 1[p = argmax] p has value 0 in a and 0.3 in b. This effect is not a fixed X in O_p (T-391 typing fails). Its value is a function of the cone's state outside p. p's own accessible state is identical in both histories. It is therefore a cross-view read of the source cone (the L6 veto class, the L12 rank/selection class), not a record held by p. Under N's definitions it is excluded. Under a weakened definition that admits global label rules, it is a reader-type counterexample whose reader is the comparison with the cone: SUPPLIED cross-view read, not a bridge.
Consequence. G4 CLOSED: centrality is derived from covariance (a). Non-central owners enter either through a supplied presentation (L15, S_nc) or through omega_0 spectral typing, where receiver-local rules give zero contrast (b) and global rules are cross-view reads (c). No counterexample from inherited data only. Nothing goes to the REVIEW PIPELINE.
Localization (from AXIOM_AUDIT (I), I-c). The inclusion chain itself is the step channel's datum, Corr(Phi_n) = {E_i^*E_j}', which is not fixed by (G, I, P1, R). L18(d) says on-cone contrast is omega_0 on inclusion-determined projections. So the cone value is the supplied dynamics evaluated by the Genesis state.
