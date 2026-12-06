# The source-grade compatibility window closes one donor leaf at a time

**Date:** 2026-12-06 America/Phoenix. **Scientific status:** Author-side theorem prospectively registered in [LIVE_GRADE_FIBER_CONTRACT.md](LIVE_GRADE_FIBER_CONTRACT.md), with exact archived v16.23 candidate-grid script [live_grade_fiber_verify.py](live_grade_fiber_verify.py). The original source-pinned first-live-receipt test was VERIFIED in [run 47671739801](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47671739801). The new fiber script **also PASSED** in [run 47672019942](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47672019942), all 225 exact archived P1 gluing calls, with downloaded evidence independently SHA-256 read back in [CI_READBACK_47672019942.md](CI_READBACK_47672019942.md). Independent whole-argument review pending. No original-grade native coupling or physical Genesis Pin signal is established.

## 1. Actual q3 membership event and source-grade typing

In one original v16.53 q3 A call, starting at real frame19 [539,551,673,865], the source role3 exclusively holds the pair of proper leaves6/8, while recipient role1 holds parent5. The original worker performs four **real support edits**: +role1@6, +role1@8, −role3@8, −role3@6, at frames20–23. This is the previously independently reviewed native support consumer, with a supplied planner/caller. None of these edits is a P1 **site contraction**; the grade is an external diagnostic.

Let `g_a=a e6+(1-a)e8`, 0<=a<=1, be a single fixed nonnegative extensive P1 grade on the site carrier. On each current role view V_r(t), let `C_r=P_{X,V_r(t)}g_a` be its **true compatible projection**. Only role1's grade is allowed to vary in the fiber test. Every other role uses its exact original v16.23/v16.25 projection of g_a on the actual current view. The receiver candidate, after both support gains, is

    R(b,c)=b e6+c e8+(1-b-c)e5,
       b>=0,c>=0,b+c<=1.

Every such candidate pushes back to the **same** prior role1 grade e5. This is a receiver *view grade*, not an exclusive-owner role allocation from the earlier PR #230 handoff test.

## 2. General three-frame compatibility-fiber theorem

Denote by `A_t(a)` the set of `(b,c)` such that the four-role graded cover, with role1 grade replaced by R(b,c) and the others fixed to C_r(t,a), is accepted by the **original archived v16.23 joint reader** `glue_many(...,positive=True)`.

The following sets are predicted by the exact P1 overlap constraints:

    A_21(a) = {(a,1-a)};
    A_22(a) = {(a,c): 0<=c<=1-a};
    A_23(a) = {(b,c): b>=0,c>=0,b+c<=1}.

**Proof.**

At frame21 the source donor role3 and recipient role1 both hold leaf6 **and** leaf8. The original positive source has rooted subtree sums a at leaf6 and 1-a at leaf8. Exact compatibility on the two shared retained coordinates forces receiver b=a and c=1-a. The prior receiver parent5 marginal forces residual grade at parent5 to zero. That single candidate is compatible by projection of the common original g_a.

At frame22 the donor has removed site8 and P1 upward-pushed its amount to parent5. The donor still holds site6, so the shared retained coordinate at6 forces b=a. But recipient site8 now has **no other current grade-bearing holder**. P1 gluing at the shared parent5 checks only the **total** 1. Any nonnegative c in [0,1-a], with residual 1-a-c at site5, preserves the receiver's old parent marginal and all other overlaps. Its joint reconstruction is `a e6+c e8+(1-a-c)e5`. This need not equal the prior original g_a unless c=1-a. The fact that a correct receiver *could have kept* the source amount from frame21 is a **different premise** from compatibility of the current graded cover alone.

At frame23 the donor has removed site6 as well. No current role other than role1 retains either leaf6 or leaf8; the other roles hold only their ancestors and see total e5 (or its further ancestor). Thus current compatibility constrains **only the common parent total**. Every nonnegative R(b,c) with b+c<=1 is compatible, and the joint reconstruction equals R(b,c), which may be displaced from the original g_a. No source grade in the remaining other roles can recover the lost split. QED.

This is a **progressive loss of source-identifying constraints**, not a claim that original information must physically disappear: a receiver that already stored the correct P1 grade at frame21 can preserve it, and additional bona fide source records could change the domain.

## 3. Exact finite candidate predictions and rejecting controls

Using quarter fractions b,c∈{0,1/4,1/2,3/4,1} with b+c<=1 (15 receiver candidates per trial), and each fixed original source a in the same set, `live_grade_fiber_verify.py` calls the *actual original archived grade reader* on 5×3×15=**225** exact covers, plus the exact original path replay. Counts predicted:

| Original fraction a at leaf6 | Frame21 | Frame22 | Frame23 |
|---:|---:|---:|---:|
| 0 | 1 | 5 | 15 |
| 1/4 | 1 | 4 | 15 |
| 1/2 | 1 | 3 | 15 |
| 3/4 | 1 | 2 | 15 |
| 1 | 1 | 1 | 15 |

The zero-extension candidate `R(0,0)=e5` is refused at frame21 for every unit g_a, accepted at frame22 iff a=0, and accepted at frame23 for all a—even though its reconstructed source e5 differs from the pure original e6/e8 sources. The new script **PASSED** assertions for each accepted pair and the full reconstructed grade, not merely these numerical counts. The earlier unrelated initial import-path failures and their correction are preserved in the CI readback.

## 4. The nonrecovery claim is now exact and conditional

Under these specified present role views, compatibility alone is a time-dependent constraint. The compatible-grading fiber expands as the original donor releases individually retained source coordinates, from a singleton to a line interval to a triangle/simplex. A rule attempting to reconstruct the original from the **current** compatible cover has an increasing source-identity ambiguity unless a recipient has already acquired the grade or another authorized record persists.

This is mathematically more precise than a generic "information transfer needs a carrier" statement: on the current real q3 support path the relevant data are two **rooted subtree sums** at leaves6 and8, and source-role release first eliminates one independent constraint, then the other. The existing v16.23 `glue_many` supplies a valid *mathematical consistency check*. The q3 `normalize/clear_role` still has no grade operand, never invokes the reader and does not choose among the compatible receiver grades. The test invokes the reader externally. The old W1/W2 [PR #228 amount custody gap](https://github.com/proteinfoldingengine/WetLabEngine/blob/524cb42148533cd42775fe56a7b1f724c98827ac/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_Q3_ORIGINAL_AMOUNT_CUSTODY_GAP_REVIEW.md) also shows that nothing here proves the A19 grade equals its earlier A5 amount across an unrelated exterior cut.

## 5. Next real derived-operation obligation

A Genesis Pin-level contribution would derive, from independently justified state/operation axioms, an **intrinsically accessible donor-to-receiver grade relation during the overlap** and a native consumer whose subsequent action depends on the source-constrained grade, without a supplied reader invocation, actor, recipient, numerical priority or clock. This theorem neither establishes quantum state conservation nor derives emergent spacetime.

**Disposition:** conditional exact finite mathematics, original-code CI and artifact SHA review COMPLETE; no new physical law. Native grade handoff, graded source-trigger and geometry NOT_DERIVED. Independent whole-argument reviewer still PENDING.
