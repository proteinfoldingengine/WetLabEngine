# Preregistered: smallest additive P1 source-custody certificate across actual q3 A18→19 gap
Date: 2026-12-06 America/Phoenix. PR #230, draft/unmerged. Committed **before implementation or execution**.

## Target and prior evidence

The 31-edit unmodified original v16.53 q3 A path has source-view original leaf amounts at sites6 and8 in role0 at A5 and receiving-view amounts in role1 at A24. Independently reviewed PR228 SOURCE_AMOUNT_CUSTODY_GAP (file `p1_q3_original_amount_custody_gap.py`) shows W1 unchanged full-role-chart grade, plus W2 simultaneous P1 overlap compatibility, do **not** force that correspondence. The sole uncovered edit in the relevant interval is A18→19: one original support mask changes `881→865` by deleting unrelated site4. The index-free support-type identity of this one transition is already independently reviewed in PR230 UNLABELED_CHART_EDIT_REVIEW.md, but no original grade constraint follows from that matching.

Grok Qv67 showed extra W3 *full edited-chart P1 restriction* would force both original leaf amounts. This test attempts a **strictly smaller grade locality obligation**, with a sharp rank proof and actual archived source.

## Frozen definitions and source

- Run exactly original verified A, B, N stock q3 paths from unchanged v16.53 producer/verifier; check independent original verifier as in `p1_q3_exterior_clearance_destination.run`. Reuse the precise independently reviewed W1/W2 checker `p1_q3_original_amount_custody_gap.py` Git blob `21835b7d0a5022b51c30e84fd0947b17e2a1cfa5`, no edits.
- All chart identities (masks) are actual original binary support sets. The observer can detect the **changed support TYPE** 881→865 index-free from the two given consecutive unordered tables; whether the before and after are the same grade-bearing physical carrier is NOT given.
- For a grade coordinate at a **terminal leaf** v∈{6,8}, at every time t and role j which retains v define `x_{t,j,v}` as the graded chart's leaf amount. By the original P1 retraction, this equals its subtree sum. Construct an exact equality graph G_v of these variables using ONLY:
  W1: same numerical role j's unchanged entire chart mask across consecutive original frames -> identical graded vector, hence same x at retained leaf.
  W2: two roles at SAME original frame both retain v -> their v-coordinate matches by P1 compatible overlap.
  No other edge, grade-transport law, source identity, global tick or action is inserted.
  The chosen numerical roles and frame order are for *diagnostic bookkeeping* only. The initial and final variables correspond to the same original q3 stock readouts as the reviewed earlier paper; keep them explicit.
- Additional **candidate** one-scalar locality constraints at A18→A19:
  C6: leaf amount `x_{18,3,6}=x_{19,3,6}`;
  C8: leaf amount `x_{18,3,8}=x_{19,3,8}`.
  These are explicitly *postulated* equations on the edited support; the initial amount is not shown to be delivered or carried by the stock worker. They are mathematically weaker than W3's entire chart P1 retraction.
- For signed/additive scalar grades, test rank of this two-leaf target under all combinations (none, C6 only, C8 only, both). Since x at terminal leaves can be varied by signed dipoles `(e6−e5)` and `(e8−e5)` against a sufficiently large strictly positive ambient BASE, witness a two-dimensional local nullspace under W1/W2, and rank 1 if only one C6/C8 is added. An arbitrary nonlinear or discontinuous exact-real encoder is NOT covered by this additive scalar rank claim.

## Prospectively frozen checks

T1. On full original A/B/N (A 31 edits, B 26, N 32), build two disjoint-set union graphs of x variables using only W1/W2, then assert:
  - A from A5 role0 to A24 role1 has two unprotected leaf coordinates without C6,C8;
  - Adding C6 alone connects only leaf6 original to receiver; adding C8 alone connects only leaf8; adding both connects both.
  - B from B6 role0 to B19 role1 already connects both without extra constraints; N has the analogous A-like one-step gap, and its own C6,C8 at N19→20 similarly fix both if run.
  - Check every actual gap frame and original verifier.
T2. Strictly positive counterfamily `G_{a,b}=BASE+a(e6−e5)+b(e8−e5)` for rational a,b in {−2,−1,0,1,2}, with BASE ten units on every site. Prepare BASE through A18, G_{a,b} on all frames A19 onward. All 25 pairs must pass unchanged original `W1/W2` checker across full A and original v16.23 positive gluing on the before/after frames, preserve exact total, and stay strictly positive. If any fails, report no-go.
T3. Under the extra candidate C6, only a=0 should be allowed, leaving 5 independent b values; under C8, only b=0; both require a=b=0. Thus rank2 minimality for two independent leaf source amounts under **linear additive leaf-equality constraints**, not for arbitrary real code.
T4. Full W3 retraction on A18→19 would constrain many more chart-grade coefficients (including the changed leaf4 mass pushed to its closest ancestor0); explicit original v16.25 `push_between` must confirm C6/C8 are strictly a projection of W3's requirements and don't otherwise fix root/other retained-coefficient changes. Provide a **positive counterexample** which satisfies W1/W2 + C6+C8 but violates W3: e.g. grade jump `BASE+a(e9−e0)` after the gap may fail because untouched roles at A18→19 see site9 — determine an actual allowed perturbation if one exists; otherwise explicitly leave strictness of W3 *unproven* and report constraints only at the leaf-coordinate level, not assert strict logical weakness for all full paths.
T5. Source grade continuity is **not** derivable: original `clear_role/normalize` has no grade operand or read. Any added C6,C8 or W3 is supplied and not an actual self-causing physical operation. The index-free support morphism being known is insufficient to make the candidate equalities physically true.

## Result interpretation

A PASS produces a scoped **minimal additive two-leaf custody witness** that keeps the origin amounts through the exact reviewed q3 A handoff, rather than a new physical memory mechanism. The protocol must retain all failed predictions and refuse to promote the support-type correspondence into a derived carrier. Grade amount continuity could be encoded in other ways with different axiom classes, and for a unit constrained *entirely* to leaves with total1 only one independent real fraction remains. No quantum or spacetime signal. Independently review and audit source-pinned CI before merging.

**Status:** PREEXECUTION, source-to-native-action `NOT_DERIVED`, scientific_breakthrough=false.
