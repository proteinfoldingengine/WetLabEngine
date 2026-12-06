# The graded records identify a unique corrective edit after membership returns

At one fixed complete membership table, positive mass on the left or right of a prepared tree requires a different single withdrawal to restore joint grade compatibility. The receiver's entire role-2 input can be matched from the original call entry. The existing joint reader reports the same overlap error for both placements. The existing normalizer takes the same action in both. The unique corrective address is a consequence of the records, allowed primitive edits and the stipulated objective of restoring agreement.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7460409020) · [Earlier exact-return reader and mixed-site criterion](P1_EXACT_RETURN_JOINT_READER.md).

## First test on the original 29-site donor

At frame 69 the whole table equals frames 21 and 37. All 23 structurally admissible one-incidence changes satisfy the unit-excursion bound and 21 preserve the exact ranks. For each of the 17 point sources in the donor subtree, the joint reader refuses at frame 69. Of all 23 edits, only withdrawing role 2 at site 6 restores compatibility; it also recovers the original point source. The actual worker makes that cut next. The 12 other point sources are already compatible there. A single agreement between the derived address and the worker's choice cannot identify what drove its choice.

## Two candidate branches in one complete stock call

Use two narrow binary donors (sites 6 and 9), each with two leaves. Their parent is site 2. Its other child, site 3, has two leaves and rank two. Site 2 is the first of four children of site 1, which is the first of four children of the root. The remaining children at sites 0 and 1 are single leaves. The rank profile is (1,1,1,2,1,1) in preorder. Roles and child order are fixed. Initialize memberships as [262111,1,623,3]. The original v16.53 producer makes 93 primitive edits and passes the archived verifier with zero excursion. The complete input table repeats at frames 4, 26 and 30.

Initialize each role's grade as the projection of the same nonnegative joint source in that trial. Carry grades along actual edits with the inherited P1 loss rule and empty gains. At frame 30 both donors have lost and regained role 2. Role 0 retains both throughout, including their children. The joint reader sees a disagreement at precisely those donor sites whose subtree has nonzero mass. The admissible moves and pending stock continuation are identical across all source settings. The enumeration checks all 26 one-incidence changes satisfying root, nonempty-site and nesting conditions. All 26 satisfy the stock unit-excursion bound; 24 have exact ranks.

| Source | Current joint verdict | Single edit restoring joint compatibility | What the stock worker does |
|---|---|---|---|
| Unit at 6, 7 or 8 | Refuses | Withdraw role 2 at 6 | Withdraws at 6. Immediate recovery. |
| Unit at 9, 10 or 11 | Refuses | Withdraw role 2 at 9 | Withdraws at 6. Recovery comes at the later cut at 9. |
| Unit at any other site | Accepts original | Already compatible | Withdraws at 6. |
| One unit at each donor root | Refuses | None | Cuts 6, then later 9. Both are necessary for faithful recovery. |

For two positive donor roots, both orders of the two indicated cuts recover the original grade in the fewest possible edits. Each order joins the original suffix at frame 36 and the complete alternative path passes the archived verifier at zero excursion. These alternatives are controls. Only the published stock order occurred.

## Fixed receiver from the original entry

A separate 95-edit full stock call starts from [262111,1,47,3] with both role-2 donor memberships initially absent. The producer opens both itself. At frame 32 its full table equals earlier frames 2, 6 and 28. For a unit at donor 6 versus donor 9, all memberships agree throughout and all graded inputs except role 0 agree at every frame from entry through frame 32. Role 2 holds exactly one unit at site 2 in both trials for that entire interval. At entry the joint reader accepts both sources; at frame 32 it issues the identical refusal for both. The unique compatible one-edit options are again the two different physical cuts in the table. The stock code chooses site 6 in both runs. By frame 38 the initial membership table has returned and both sources are again reconstructible.

Thus even the receiver's complete role-2 input history from entry, together with the current binary verdict, cannot distinguish the corrective addresses. The two preparations differ in an input grade held by role 0. No delivery of role 0's grade to role 2 is assumed or observed.

## Necessity, including delayed repairs

Fix a site d with positive initial subtree mass. In these comparisons exactly two roles currently hold d. One continuously held it and records the positive subtree sum. The other lost it and now records zero there. Moving an incidence strictly above, below, or outside d, while keeping both memberships at d, cannot equalize their subtree sums. An edit above d cannot cut through a held descendant. A transfer below d stays inside its subtree. A gain opens an empty slot and cannot change a previously retained local sum. Therefore any one-edit repair must remove one of the two memberships at d. The continuously held role has descendants under d and cannot legally withdraw there in one primitive move. The stale role has no such descendants and can withdraw while the other role preserves coverage. With just one positive mixed site this restores agreement on every overlap. The fixed reconstruction equals the original source since a continuous holder remains everywhere in these frames.

Even allowing arbitrary later legal primitive edits, faithfully reconstructing that original positive subtree mass requires the stale role to be absent at d at the time of reconstruction. Once this role has lost d, later empty gains and upward-only transport never restore a positive subtree sum there in that role. The other continuously holding role must also keep d when it is the last remaining continuous holder if faithful recovery is to stay possible. These are statements about recovering the original source under these grade laws. Simply obtaining some compatible, possibly displaced source is a weaker objective. No upper time limit or obligation to repair is entailed by membership legality. In the right-hand stock control the program actually postpones the unique one-edit repair.

Run python v1653_unique_grade_repair.py to reproduce v1653_unique_grade_repair.json. The test uses the pinned stock normalizer, verifier, exact push and original joint reader from the preceding replay. Grades and counterfactual successors are evaluated by the experiment. The tree, initial memberships, initial grades and invocation are supplied; functional control of the normalizer by the reader's verdict or by the full grade disagreement has not been demonstrated.
