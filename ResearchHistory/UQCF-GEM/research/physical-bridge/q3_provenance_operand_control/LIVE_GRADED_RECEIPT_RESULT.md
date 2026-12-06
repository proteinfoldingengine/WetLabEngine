# The q3 receiver has a unique P1-compatible grade at the actual first live support copies—but the worker never reads it

**Date:** 2026-12-06 America/Phoenix. **Status:** Scoped author mathematical derivation prospectively registered in [LIVE_GRADED_RECEIPT_CONTRACT.md](LIVE_GRADED_RECEIPT_CONTRACT.md). Exact original-code replay and original v16.23 grade reader test in [live_graded_receipt_verify.py](live_graded_receipt_verify.py) **PASSED** in [run 47671739801](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47671739801) and was independently reproduced as part of full [run 47672019942](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47672019942), with exact downloaded evidence in [CI_READBACK_47672019942.md](CI_READBACK_47672019942.md). Independent whole-argument scientific review is separate and pending. Draft PR #230; `native_bridge=NOT_DERIVED`, no physical/quantum/geometry claim.

## 1. Why this is not a repeat of the previous handoff result

The independently accepted original q3 [support consumer](https://github.com/proteinfoldingengine/WetLabEngine/blob/5dc686db57e2868a5482f82e1bea434502fd2154/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_Q3_FIXED_CUT_PAIR_CONSUMER_REVIEW.md) demonstrates an actual stock worker that responds to a previously relayed two-leaf support pair at the next planned root cut. The reviewed [COPY_AND_HANDOFF_RESULT.md](COPY_AND_HANDOFF_RESULT.md) shows that the naive `every role incidence is exclusive unit custody` rule double-counts the same original grade, and even imposing extensive-grade conservation on a newly introduced *exclusive-owner allocation* does not uniquely assign the handoff stage. This mathematical ambiguity is real **for that hypothetical ownership representation**.

But the *already inherited P1 grade type* in v16.23 is different: each retained role view is a **compatible observation of the same extensive site source**, and overlapping views may legitimately report the same unit without increasing its global inventory. The relevant question is therefore whether P1 compatibility uniquely fixes a valid *receiver-view* grade at the exact stock support addition, and whether original worker code ever computes it.

## 2. Source-pinned real q3 receipt and common original grade

Use the exact original verified A path's frame19 membership masks

    H19 = [539,551,673,865]

with root5 and both leaves6 and8 held by donor role3, while receiver role1 holds root5 but neither leaf. The next four **unmodified original v16.53 primitive membership edits** are

    H19 -> H20  + role1 at site6
    H20 -> H21  + role1 at site8
    H21 -> H22  - role3 at site8
    H22 -> H23  - role3 at site6.

No original site contracts: leaves6 and8 remain the same sites in the fixed 10-site tree and are children of site5. The role-edit order is **code-supplied**, not a physical clock. The q3 `normalize/clear_role/lift_root_path` functions have NO P1 grade operand.

Let the test externally prepare ONE common nonnegative P1 source on the unchanged site union

    g_a = a e6 + (1-a)e8,       0 <= a <= 1.

For each real current role view `V_r(t)`, define the mathematically compatible P1 view grade

    C_r(t,a)=P_{X,V_r(t)}(g_a),

where `P` is the exact original v16.25/v16.23 nearest-retained-ancestor pushforward. All roles are thus views of **one** original unit, rather than independently owned inventories. When all 10 sites are covered, original `glue_many` should reconstruct exactly g_a from the compatible family.

## 3. Theorem: unique donor-constrained receiver-grade lift at the first and second actual additions

**First addition at frame20.** Receiver role1's prior grade was `e5`, independent of a. After role1 gains site6, its P1 view contains 6 but still not 8. The donor role3 still contains **both** 6 and 8. A candidate receiving grade that preserves the old receiving marginal is

    R20(b) = b e6 + (1-b)e5,      0<=b<=1.

Under the original P1 retraction back to the frame19 receiving view, `P_{V1(20),V1(19)} R20(b)=e5` for **all** b. Thus receiver-side marginal preservation alone cannot choose b. But in the actual shared-view intersection, site6 is held by both donor and receiver, and its original donor subtree grade is a. P1 overlap compatibility therefore demands b=a. The **unique** compatible grade is

    R20 = a e6 + (1-a)e5.

This is the earliest source-sensitive grade *that would be available* to a compatibly graded receiver on the real stock trace, if the joint source were accessible. It is a **constraint-derived candidate**, not a stock writer's grade output.

**Second addition at frame21.** Receiver role1 gains site8 while role3 still holds both leaves. An old-marginal-preserving candidate is

    R21(b,c)=b e6 + c e8 + (1-b-c)e5,
    b>=0,c>=0,b+c<=1.

Donor compatibility on the shared leaves requires b=a and c=1-a; the unique receiver grade is

    R21 = a e6 + (1-a)e8 = g_a.

The receiver would now contain the entire source distinction before the donor relinquishes the sites. The mathematically compatible receiver grade remains g_a through frame22 and frame23. These scalar uniqueness statements follow from existing P1 compatibility, **conditional on donor grade availability and demanded cross-view consistency**, and instantiate the previously reviewed compatible-lift theory at this actual original q3 support-copy boundary.

## 4. The precise negative control and last chance to retain origin

Now run a different, **grade-blind, externally composed** candidate update along the SAME actual q3 mask edits, without calling `glue_many` to supply grade data:

- On a membership gain, use the inherited empty/zero-extension section (newly held site receives source grade 0);
- On a membership loss, use exact original P1 upward pushforward into the retained view.

At H19, initialize every role's grade as the true `C_r(19,a)`. For each H20–H23, update only the edited role by the described grade-blind rule. Since role1 gains 6 and8 with zero grade, its grade remains e5 for all a and all stages. Donor role3 still has the source in its own record until its two losses.

**Predicted exact original v16.23 joint-reader results:**

| State | Zero-extension read compatible? | Reason |
|---|---|---|
| H19 | YES | All four input views share the common original source |
| H20 | YES iff a=0 | Donor requires a at site6, receiver has 0 |
| H21 | NO for every a with total1 | Donor still has both sites, receiver sees them as zero |
| H22 | YES iff a=0 | Donor retains original amount a at site6 |
| H23 | YES, but reconstructs e5 for all a | Donor has pushed both source leaves upward; receiver never acquired their original amounts |

Thus an operation that checks compatibility **only after** the donor has relinquished its original site holdings may see a perfectly compatible grade cover while the receiver has already lost the original provenance distinction. This is a genuine mathematical **source-retention deadline conditional on the tested grade-blind policy**, not a clock time or a statement about an original grade-bearing stock trajectory.

## 5. Reproducibility and falsifiers

The [preregistered test](LIVE_GRADED_RECEIPT_CONTRACT.md) performed and PASSED:
- Original pinned v16.53 q3 A/B replay plus unchanged independent verifier, exact original signed edit list and prefix-closed role views;
- Original pinned v16.23 `push/glue_many` and v16.25 `push_between`, without inventing a new grading rule;
- Five exact fractional original sources a=0,1/4,1/2,3/4,1 and **all** receiver grade candidates b in that grid at frame20;
- All 15 nonnegative quarter-grid triples (b,c,1-b-c) at frame21, proving a unique archived-reader acceptance in each source trial;
- Compatible positive reconstruction at every true-projection state;
- Explicit grade-blind empty-gain/P1-loss evolution and all five accepted/refused readouts and reconstructed source identities;
- Boundary controls a=0 and a=1, exact old receiver grade and original sender source changes.

**Reject** this note's numerical predictions if any original worker edit, original verifier, grade push, candidate gluing verdict or final identity differs. An independently rejected incomplete test must remain in history and be corrected with its reason.

## 6. Scientific consequence and missing native arrow

This test isolates *two distinct mathematical structures*:

1. **Receiver grade if compatible joint access is assumed:** uniquely determined at each real support addition; the first amount a is already fixed at H20 and full split at H21. There is no additional exclusive-owner handoff ambiguity in this overlapping-view representation.
2. **Existing executable native worker:** actually copies only the binary support masks and never invokes the original graded overlap reader or stores the calculated receiver grade; its next action does not depend on a. Without that cross-view grade access, the grade-blind evolution may erase original identity by the time the current mask state becomes compatible again.

The next first-principles obligation is therefore not to invent an abstract handoff policy, but to **derive a native same-provenance-object access/constraint-enforcement operation** that supplies the unique compatible grade to the receiver *during* the actual source-preserving overlap and makes a subsequent action depend on it, without importing a reader call, invented information packet, externally selected role, ordering or schedule. The old `glue_many` is an existing function that can mathematically **check** the grade, but the q3 membership worker does not use it; the test invokes it externally.

**Status:** mathematical conditional derivation, no physical claim; live source-to-action bridge NOT_DERIVED; keep PR #230 DRAFT and seek independent scientific review before promotion.
