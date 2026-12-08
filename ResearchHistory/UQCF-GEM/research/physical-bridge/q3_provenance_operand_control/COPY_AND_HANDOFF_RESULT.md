# A received support copy does not determine conserved original-grade ownership

**Date:** 2026-12-06 America/Phoenix. **Scientific status:** author analytical theorems and prospectively registered exact original-code checks. [COPY_GRADE_CONTRACT.md](COPY_GRADE_CONTRACT.md) and [HANDOFF_AMBIGUITY_CONTRACT.md](HANDOFF_AMBIGUITY_CONTRACT.md) were committed before their respective executable implementations. Verification in [copy_grade_verify.py](copy_grade_verify.py) / [handoff_verify.py](handoff_verify.py) uses original source and verifier, plus exact rational arithmetic. **Independent whole-argument mathematical review pending**. Original native provenance/grade bridge NOT_DERIVED, scientific_breakthrough=false.

## 1. Same original q3 receiver, not a newly installed worker

The original v16.53 support worker and the independently accepted [fixed-cut consumer](https://github.com/proteinfoldingengine/WetLabEngine/blob/5dc686db57e2868a5482f82e1bea434502fd2154/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_Q3_FIXED_CUT_PAIR_CONSUMER_REVIEW.md) are the source. At the genuine original q3 A frame19, role masks `[539,551,673,865]` hold the proper leaf sites 6 and 8 exclusively in role3. The next *actual* stock `clear_role` executes four primitive membership toggles:

    frame 20: add (role1, site6)
    frame 21: add (role1, site8)
    frame 22: remove (role3, site8)
    frame 23: remove (role3, site6)

The completed A frame23 equals stock B frame18 `[539,871,673,545]`. The original pending role3 root deletion is a *given next event* from the outer planner; the four edits are needed to make that cut admissible. The separate independent reviewer has shown that four writes are required for that planned cut, but **which alternative receiving role gets them is not forced by width/cover constraints**. The original code uses a selected spare/order. Nothing in the present analysis claims a freely arising initial actor, time, quantum transport, or physical reason for that choice.

## 2. Theorem 1: naive membership-as-exclusive-custody duplicates grade

Treat a nonnegative unit of extensive **P1 site grade** `g_a=a e_6+(1−a)e_8`, 0<=a<=1. This g is a distinct diagnostic preparation on the same finite **site** carrier; it is NOT a role grade and it was not supplied to the original program. Let `I_{r,s}(t)` be its current binary membership incidence, and define an *incorrect if interpreted as exclusive ownership* ledger

    C_r(t,g) = sum_s I_{r,s}(t) g(s);
    M(t,g) = sum_r C_r(t,g).

**Exact theorem (for the four actual stock frames):**

    M(19,g)=1,
    M(20,g)=1+a,
    M(21,g)=2,
    M(22,g)=1+a,
    M(23,g)=1.

**Proof.** At frame19, each grade-bearing site 6,8 has exactly one holder (role3), hence M=a+(1−a)=1. Adding the role1 incidence at site6 raises its holder multiplicity 1→2, adding a. Adding site8 raises the second multiplicity 1→2, adding 1−a. Removing role3 incidence at site8 reduces the total by 1−a. Removing role3 at site6 reduces it by a. Each step is one exact original mask toggle, and no other role holds either grade-bearing site in these states. QED.

The real original **site-grade** g is still one unit on an unchanged site carrier throughout. The program performs no P1 site contraction in these four edits. Thus M>1 is a **double count of overlapping role claims** if one naively treats role membership as exclusive unit ownership. It is *not evidence of physical copying, a no-cloning violation, creation of material or quantum coherence*. Two overlapping observational views can legitimately report the same underlying global information, but their marginal totals must **not be summed** as if disjoint physical inventories.

Under W6=e6 the overcount first occurs at frame20; under W8=e8 at frame21. At frame21 every nonnegative unit g_a of total1 is counted as exactly **two** by this false role-inventory rule. The source-dependent overcount trace is externally computable given g, but **the stock q3 worker does not read it**.

## 3. Theorem 2: even imposing exact mass conservation does not force a handoff

If we wanted a different semantics in which roles are *exclusive owners* of portions of original grade, introduce for analysis only a nonnegative allocation `w_{r,s}(t)` such that

    (A) w_{r,s}(t)>0 only when I_{r,s}(t)=1;
    (B) sum_r w_{r,s}(t) = g(s), for every s and t.

This is a **counterfactual additional state**, not an archived grade-transfer operation, nor a claim of compatibility with a P1 *overlap view* (which is a different semantics).

At a frame where source and destination roles both hold site s, (A)–(B) allow every split

    w_{source,s}=g(s)−u_s,   w_{dest,s}=u_s,    0 <= u_s <= g(s).

Thus each source-bearing site has an interval of conservation-compatible allocations, not one forced ownership assignment.

There are in particular two endpoint-matched conservative handoff *histories* on the **exact same** four original stock membership edits:

- **Early:** when destination role1 acquires the site membership, the full source grade assigned to that role is reassigned immediately; the still-present source membership has zero assigned grade.
- **Late:** destination role1's initial acquisition carries zero assigned grade, and the full unit is reassigned only when its original source role3 membership is later removed.

At **every** original frame, each ledger has nonnegative grade supported on present memberships, exact total1, the same initial assignment (all at role3), and the same final assignment (all at role1). They disagree at intermediate frames whenever the relevant site has nonzero grade.

Consequently, **stock membership incidence + nonnegative extensive-grade conservation + matching endpoints do not determine a unique ownership-handoff event or its stage.** One would have to derive an ownership/coupling policy, receive an inherited grade-bearing record, or enrich the physically justified state. Supplying such a rule is not the goal of this test.

Exact quarter-grid check (u_s on 0,1/4,1/2,3/4,1) at simultaneous two-role overlap frame21, with g6=a and g8=1−a, finds

    number of distinct allocations = (4a+1)(4(1−a)+1)

for a in {0,1/4,1/2,3/4,1}: counts **5,8,9,8,5**. For real grade values the compatible set is a product of intervals (degenerating to a point on zero-weight sites). For a single integral unit, at the relevant overlap there are two different allowable owners. This counts *mathematical* allocations, not physical choices being made by the source worker.

## 4. Theorem 3: ancestry retraction erases which sibling originated the unit

In the actual nested q3 tree, leaves 6 and 8 are both children of site5 and have the same entire incoming role-membership pattern at frame19. Let Y retain site5 and all other sites except 6 and 8. The genuine P1 nearest-retained-ancestor pushforward satisfies

    P_XY(e6) = P_XY(e8) = e5;
    P_XY(g_a) = e5  for all 0<=a<=1.

Thus `e6−e8` is in the linear kernel of the retraction. No map of **only the coarsened e5 record and unchanged native role masks** can recover g_a uniquely for all a; it is a many-to-one information projection.

Under a hypothetical uncolored symmetry that exchanges leaf6 and leaf8 while treating their supplied original indices/leaf order as presentation, the input e5 is fixed but the two pure integral singleton lifts are exchanged. Therefore no deterministic **swap-equivariant** integral singleton section can choose one of them. A nonnegative real symmetric section e5 -> (e6+e8)/2 exists, but it cannot invert the pushforward simultaneously on pure e6 and pure e8; it produces a chosen split, not recovered history. If original site indices or leaf order are admitted as native asymmetric physical primitives, they can break that permutation, but importing them is exactly an assumption to document.

## 5. Validity and scope of the reproducible tests

- `copy_grade_verify.py` checks the **original pinned v16.53** source blobs, reruns the independently accepted q3 A/B witness with its **original independent verifier**, observes every real signed mask edit, and compares the two independent calculations of M (role-first and site-holder-first) for five exact rational original-grade preparations.
- `handoff_verify.py` re-runs that baseline, checks exact masks and source signed events, constructs both **explicitly non-stock** conservative role-ownership allocations at every actual primitive frame, enumerates all quarter-grid allocations at simultaneous overlap, and checks original P1 coarsening and source-swap constraints.
- The earlier grade-copy harness originally failed an incorrect test assertion about how long the pure W8 diagnostic overcount lasts, not a contradiction of the registered symbolic formula; it was corrected from frames21,22 to **frame21 only** before the successful scoped run. The failed run remains on GitHub with its original SHA.
- **Crucial restriction:** the original v16.53 program does not accept the constructed w or g as executable input, does not update them, and does not check mass conservation. **The two grade ledgers are countermodels to uniqueness under proposed conservation constraints**, not two actual validated stock trajectories and not P1 grade views accepted by stock `glue_many` across overlapping views.

## 6. The next actual physics-to-information target

A constructive breakthrough would name an **inherited**, physically justified state/operation that (i) relates original site-unit provenance to an owned receiver record, (ii) preserves the appropriate extensive grade across support changes or contractions, (iii) determines a subsequent *native* action/destination under fixed unrelated input, and (iv) does so without externally naming the event or importing ordering/identity as a primitive. The present result shows exactly why the tempting shortcut “the native role copies the membership, so it necessarily carries the P1 source unit” is mathematically unsupported.

No source-origin action, physical signal, quantum witness or emergent geometry is claimed. **native_bridge=NOT_DERIVED**.
