# A temporary leaf record determines whether a later withdrawal requires repair

The unchanged v16.53 worker admits a pair of eleven-site preparations differing by just one exterior incidence. In each run a completely matched receiver acquires a role and writes it onto the same leaf. Each write has exactly one locally eligible role. Later, both workers face the same withdrawal with identical membership tables everywhere except that leaf. One must repair the leaf. The other can withdraw directly. This second difference is visible even with the identities of the acquired roles erased. The subsequent membership trajectories rejoin.

The [registration](https://github.com/proteinfoldingengine/WetLabEngine/blob/04925c5611ccf398193c444777aefc14376487c4/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/ORDER_FREE_RECEIVER_PLAN.md) covered the first clearance, singleton sets, provenance and capacity counterfactuals. The fixture was found by screening. The later-withdrawal and role-renaming checks are post-discovery follow-through on its stock trajectories. The preceding nine-site pair has a [separate accepted independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7440980724). The present pair has been checked with the original verifier and submitted for independent scientific review.

## Two stock executions

There are five roles. Q (site 0) has four children. In order they are an exterior binary peer B (1, leaves 2 and 3), the binary receiver R (4, leaves 5 and 6), a leaf (7), and a binary peer (8, leaves 9 and 10). Their widths are (2,2,1,2). Target profile in preorder is (3,2,2,2). All roles start at Q. Both runs use the archived normalizer's default order, planner and invocation.

| Location | B lacks role 3 | B holds role 3 |
|---|---|---|
| B, then its two leaves | {2,4}, {2}, {4} | {2,3,4}, {2}, {4} |
| R, then its two leaves | {0,1}, {0}, {1} | identical |
| Site 7, then site 8 and its leaves | {4}, then {2,3}, {2}, {3} | identical |
| Only R edit before its first leaf write | gains 3 (edit 1) | gains 2 (edit 15) |
| First leaf write during the same R−1 clearance | leaf 6 gains 3 (edit 11) | leaf 6 gains 2 (edit 16) |
| Only eligible spare at that write | {3} | {2} |
| Full path length and peak rank excursion | 38 edits, peak 1 | 39 edits, peak 1 |

Role 3 in the left arm comes from pruning a duplicate entry in the list of missing roles. B and R both initially lack 3. B keeps the first such entry, so R gains 3 at the first primitive edit. There is no previous peer loss. In the right arm B initially holds 3, so R keeps the first missing-role entry for 3. When the planner needs to withdraw role 1 at R, R is already at its minimum support of two. B clears its own role 2 from a leaf, then loses 2 at edit 14. R gains 2 at edit 15 and writes it at edit 16. The two original role-2 units at B (sites 1 and 2, bit mask 6) pass to Q. Both R gains have zero original units. A two-arm comparison with a positive peer release immediately preceding both gains remains open here.

## Same later withdrawal, different kind of local action

At left edit 22 and right edit 25, just after R gains role 4, R holds {0,2,3,4} and leaf 5 holds {0} in both runs. The entire membership-table XOR in role order is [0,0,64,64,0]. The only discrepancy is role 3 versus role 2 on leaf 6. The per-role original masks on every receiver site match. The remaining sequence of root-child membership edits is also identical and begins with R losing 3.

| Response to that same pending R−3 | B lacks role 3 | B holds role 3 |
|---|---|---|
| Leaf 6 just before the decision | {3} | {2} |
| Next primitive action in the full stock path | add 2 to leaf 6 | remove 3 at R |
| Edits needed to finish R−3 | leaf gains 2, leaf loses 3, R loses 3 | R loses 3 |
| Local scan-order control | all 120 require the leaf repair using 2 or 4 can be used | all 120 withdraw immediately |

This follows from the inherited lift. Removing an active role at R requires clearing it from proper descendants first. A role absent on all proper descendants can be withdrawn directly. The leaf records the result of the earlier write until this later native operation reads it. At the actual completed withdrawal (edits 25 and 26) the full membership tables rejoin. All 13 remaining primitive edits match. Final per-site original masks differ only at Q by the one initial role-3 bit added at B. The receiver has a usable temporary record and the final local states agree.

The first six receiver edits in the two trajectories can be matched by one renaming of the initially unseen roles, swapping 2 and 3 while fixing 0, 1 and 4. The seventh receiver edit is a leaf addition in the left arm and a receiver-root deletion in the right arm. No renaming of roles can identify these operations. A receiver would need an actual persistent record to distinguish them after the common suffix, where the local records agree.

## Which choices depend on ordering

For a fixed pending clearance let A and B be the nonempty sets of locally eligible replacements. The first element of their union under a shared scan order determines whether the two scans agree. Agreement occurs exactly when that element belongs to their intersection. Thus every local order gives different replacements exactly when A and B are disjoint. The fraction of all common orders producing a difference is the size of their symmetric difference divided by the size of their union. The formula describes a finite count, without any stochastic model of the worker.

On the earlier nine-site fixture A={1,3,4} and B={3,4}. Replaying the archived lift against both frozen decisions changes the write under 40 of 120 common local orders. For the new fixture A={3} and B={2}. All 120 orders reproduce each arm's exact three-edit clearance. Both the sole first replacement and the later repair-versus-withdraw response are independent of local scan priority at their respective boundaries.

Reordering the whole program also changes which boundary is reached. In a post-discovery audit of 24 root-child orders times 120 role orders (fixed physical identities and leaf orders), the independent verifier accepted all 5,760 stock paths. Among 2,880 paired presentations, 2,592 matched at the first receiver clearance on withdrawn role, leaf and proper-descendant holdings. Sixty-four switched the selected replacement. Sixteen had disjoint eligible sets, all distinct singletons. Four reproduced the specific first write at site 6, dropping 1 and writing 3 versus 2 with singleton choices. These counts concern the first clearance. The later detailed history above is established on the displayed presentation.

## What capacity forces in the earlier witness

In the nine-site pair, just after the common transfer of role 0, S holds {1,2} in the early arm and only {1} in the late arm. Every admitted trajectory that releases 1 from this latter boundary must first give S some other membership, because an empty leaf is inadmissible. This derives a precedence relation without choosing the role or which receiver acts. At the frozen full sender bin, the planner's goal-preserving eviction candidates are roles {2,3,4} and its possible spare bins are slots {0,1,3}. We tested all nine combinations while keeping the prior trajectory, next role-1 transfer and subsequent goal rule fixed. The stock choice (displace 2 into slot 0) exactly reproduces the late path. All eight other counterfactuals verify to the same canonical endpoint and deliver 1 before the first clearance at R. Only the stock choice makes the first leaf write use 3. These eight are interventions on the planner. The positive eleven-site pair above uses two untouched stock executions.

The evidence establishes a receiver-local dependence inside a prepared tree. The invocation, tree, target and upstream ordering remain supplied. The experiment derives neither a physical time order nor a geometry-generating mechanism.

## Reproduce

Run each script in this directory with Python 3. Compare its output to the JSON file with the same stem.

- `v1653_only_spare.py` replays both full paths, audits custody and permutes the first local clearance scan.
- `v1653_retained_leaf.py` verifies the exact whole-table discrepancy, the two later native responses, all 120 local orders, the role-renaming test and the common suffix.
- `v1653_only_spare_orders.py` audits 2,880 paired whole-program presentations.
- `v1653_capacity_precedence.py` reconstructs the earlier boundaries, enumerates nine full trajectories and counts the shared local scans.

The scripts reuse the pinned archive checks and the independent historical path verifier in `v1653_stock_arrival_pair.py`. The primary results use direct unmodified normalization. Alternative scans and counterfactual planners are confined to the indicated controls.
