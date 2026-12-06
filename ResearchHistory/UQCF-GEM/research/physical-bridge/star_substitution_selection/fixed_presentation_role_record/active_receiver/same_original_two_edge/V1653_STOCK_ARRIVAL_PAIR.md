# One exterior membership determines whether the receiver can use an arrival at its first leaf write

Two complete executions of the original v16.53 normalizer start with identical receiver holdings and differ by a single exterior membership. The same peer eventually releases the same role and original in both. In the first execution the receiver gains the role just before clearing its second leaf and uses it on that leaf. In the second the stock planner makes the same gain after the first clearance, and the receiver writes a different role to the same leaf. Both paths pass the historical verifier and reach the same canonical state.

## Preparation and prediction

The [initial prediction](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3640f341cc65afbee868c8eb71939262490b6e4/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/STOCK_ARRIVAL_PAIR_PLAN.md) and the [wider-exterior extension](https://github.com/proteinfoldingengine/WetLabEngine/blob/d5e0b4d8c56c252c4895283443c8a908e286086d/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/STOCK_ARRIVAL_WIDTH_PLAN.md) were recorded before their respective searches. The witness is from the width extension. The exact fixture and edit indices were selected after screening. The sibling and role order audit is a post-discovery control.

There are five roles and nine sites. Root Q (0) initially holds all five. Its four children in order are binary receiver R (1; leaves 2 and 3), binary peer B (4; leaves 5 and 6), and leaves S (7) and T (8). S is the later sender in both arms. The difference in preparation is at B, a third party. All three internal hitting ranks start at (3,2,2) in preorder. Both calls use the default ordered palette (0,1,2,3,4). Neither execution changes the worker, calls an intermediate phase directly, edits a plan, or injects a receipt.

| Site | Early arrival | Late arrival |
|---|---|---|
| R and its first and second leaves | {0,2,3,4}, {0}, {2} | identical |
| B and its first and second leaves | {3,4}, {3}, {4} | {2,3,4}, {3}, {4} |
| S and T | {1}, {0} | identical |

## First local write

Indices count primitive membership edits from one. The records contain the complete ordered edit lists.

| Event | Early arrival | Late arrival |
|---|---:|---:|
| S loses role 1 | 10 | 17 |
| R gains role 1 | 11 | 18 |
| First write to either leaf of R | 12, add 1 at leaf 3 | 13, add 3 at leaf 3 |
| Leaf 3 loses role 2 | 13 | 14 |
| R loses role 2 | 14 | 15 |
| Leaf 3 first gains role 1 | 12 | 19 |
| Complete path length | 32 | 37 |

Before the first leaf write, the only difference anywhere within R and its descendants is the role-1 membership at R. The full tables outside R can differ. The two proper-descendant supports are still {0} and {2}. R has had exactly one prior local edit in the early arm, the gain of role 1, and zero in the late arm. Its original-unit masks on every role and site of the subtree agree at the comparison. The inherited clearance rule selects the first held role unused on the descendants. Its available choices are {1,3,4} in the early arm and {3,4} in the late arm. The respective writes are therefore forced under the fixed role order. This establishes receiver use of a gained membership under two stock continuations. Both receive role 1 eventually. The relative order of receipt and clearance carries the distinction.

## Why the exterior bit changes the order

The rank-three planner works on missing roles in the four child supports. After it removes duplicate missing-role entries and finishes its first transfer of role 0, the missing-role set at S is {0,3,4} in the early arm and {0,2,3,4} in the late arm. S has capacity four. In the early arm S can take missing role 1 immediately, so S loses its role-1 membership and R gains it. In the late arm S is full. The stock rule first moves its misplaced missing role 2 into the first available bin, R. That movement requires withdrawing role 2 at R and hence clearing its descendant first. S then has room for missing role 1 and the same S-to-R membership change follows. No branch-specific priority or command was supplied. The archived priority and supplied call apply to both arms.

## Provenance and order dependence

Both source losses send the same positive original (site bit 128, role 1) to Q. The role-1 gain at R carries zero originals in the P1 accounting. The first replacement for the late arm, role 3, was already held at R. Both paths finish at role masks [55,91,129,257,1], with maximum total departure of one from the requested hitting ranks.

Separately we permuted the four root children and five global roles, keeping the identity of each physical site and role fixed when comparing outputs. Each pair shared its presentation. The order of the two leaves within each binary child was held fixed. The archived verifier accepted all 5,760 complete trajectories. Of 2,880 paired presentations, 1,776 yielded a first receiver clearance in both arms, with the same withdrawn role, same physical leaf and same proper-descendant supports in each comparison. Twelve yielded different replacement roles. One reproduced the specific early role-1 / late role-3 witness at leaf 3 with the one-bit local difference, immediate early use, and later receipt from S. The stock conditional effect is presentation-sensitive.

The demonstration supplies an initial tree, a target, ordered scans and invocation. It resolves the two-stock-arm question for a fixed ordered program. Deriving the launch, order and geometry from the informational state remains open.

## Reproduction

Run `python v1653_stock_arrival_pair.py` and `python v1653_stock_arrival_orders.py` in this directory. The scripts use the historical tree producer, complementary-cover planner and independently implemented verifier. They verify five archive blob identities and emit the two committed JSON files. The first script also verifies the entire receiver prior, original-unit custody, exact edits and endpoint. Independent scientific review of this new pair is requested separately.
