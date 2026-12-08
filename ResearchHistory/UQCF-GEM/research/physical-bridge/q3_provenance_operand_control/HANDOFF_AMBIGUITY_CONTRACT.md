# Prospective conservative ownership-handoff ambiguity during actual q3 copy

Date: 2026-12-06 America/Phoenix. Part of PR #230. This is *new mathematical analysis* of the EXACT original four membership edits and P1 grades; no new operation is added to the archived v16.53 worker. The earlier COPY_GRADE_CONTRACT.md was registered before the original-unit multiplicity ledger test.

## Frozen objects

The previously verified A cut has role3 the sole holder of proper sites6,8. The four actual stock `clear_role` primitive actions, in order, are (add role1 at site6), (add role1 at site8), (remove role3 at site8), (remove role3 at site6). Grade vector `g=a e6+(1-a)e8` for a∈{0,1/4,1/2,3/4,1}, original extensive site total 1. The stock mask path is fixed and the grade is external diagnostic only.

Define a **hypothetical conserved role allocation** as a map `w_{r,s}(t)≥0` only for active binary role/site incidences, such that for each site s, `sum_{r active at s} w_{r,s}(t)=g_s`. It is NOT the naive `R_r=sum_{s active}g_s`, which may double count. This definition does not assert that historical M5/M9/P1 implements any such w.

## Prospective hypotheses and rejecting controls

H1. On the real interval when each grade-bearing site is held by two roles, conservative allocations form a full interval `(w_source,w_dest)=(g_s−t,t)`, t∈[0,g_s]. For an integral single unit at site6 or8 exactly two extreme binary assignments are permitted at the overlap. The current membership table alone cannot select the original owner if one treats the two role incidences as unmarked equivalent claims; supplied role labels/priority or a history-dependent handoff policy would break that symmetry.

H2. Construct **early** and **late** P1 grade-on-role *counterfactual ledgers* both consistent with the SAME stock primitive support trace, fixed true site-grade, exact per-site nonnegative conservation, and same initial and final single-role allocations:
- early handoff moves g_s to destination role upon adding its incidence; source role is left with 0 while its membership persists, then source removal has 0 grade;
- late handoff leaves g_s at source when destination incidence is added, then transfers g_s to destination only when source incidence is removed.
Both pass all allocation constraints and match at final membership/ownership, but differ at one or more actual stock intermediate frames for every g_s>0. Thus source-grade conservation and stock supports do not select a unique internal handoff stage or event semantics. Do not represent either as stock-executed grade transfer.

H3. At frame21 (after both add steps, before any erase), any split t6∈[0,g6], t8∈[0,g8] satisfies all conserved ownership constraints. For nonzero g6,g8 the compatible assignment set has two continuous degrees of freedom. Over rational grid fractions {0,1/4,1/2,3/4,1}, enumerate the entire feasible set and count choices, no heuristic sampling. Distinguish this ambiguity from source identification (which grade is at which *site* is fixed externally).

H4. Under leaf swap 6↔8 (the two proper-leaf sites have identical **uncolored** role support at frame19) and no intrinsic leaf names, an equivariant **integral singleton** lift of the merged e5 cannot choose one child: the two options are interchanged by the symmetry and neither is fixed. An equivariant nonnegative real-valued lift *can* split e5 into 1/2+1/2; it fails to invert P1 on the pure e6 and e8 sources. Do not claim this obstruction if the literal supplied site index is admitted as a primitive physical label.

H5. Any purported **native grade transfer** must name an inherited stock executable w-update and an owned record that a native consumer actually reads. The original `clear_role` edits site membership masks only, with no grade parameter, so H1–H4 are mathematical requirements/counterexamples, not a solved original P1 coupling.

## Verification

Register before new code; pin original stock blobs and original accepted A/B full q3 replay. Use exact Fraction rational arithmetic and assert both ledgers conservatively allocate and differ at intermediate states while sharing endpoints. Enforce support and role visibility constraints at EVERY actual primitive frame, use source units e6/e8 plus a 1/2+1/2 split, include malformed control (naive copy double counts and must be rejected by the conservation condition). Emit exact deterministic JSON and freeze stdout under scoped GitHub Actions. Report any failing hypothesis without retrospective replacement. Seek agent adversarial review. No physical no-cloning theorem or quantum model asserted.

**Status:** preregistered, not yet executed. native_bridge=NOT_DERIVED.
