# When the stock normalizer must generate a guarded exchange

The starting holdings can force a guarded transfer once normalization is invoked, even after forgetting the traversal and palette orders. There are also original executions in which the normalizer itself creates such a state. An independent question is whether the first physical sender can be recovered. The retained preparation and its archived construction tag suffice in an original campaign case.

## The program can enter the compulsory regime itself

Consider the four physical branches with holdings {0}, {1}, {1,2}, {3}. The stock normalizer's first edit adds 2 to branch 2. Immediately afterward the holdings are {0}, {1,2}, {1,2}, {3}. The measured cover number is three on both sides. Before this edit some presentations can normalize without any guarded exchange. Afterward every presentation needs at least one. In the uninterrupted reference run edit 8 releases label 0 at branch 3 and edit 9 installs it at branch 2. A fresh stock normalization from the post-edit state, using the reference order, reproduces every remaining frame of the uninterrupted run. The restart is a test.

The exhaustive screen covered all 2,952 ordered four-label, four-leaf rank-three starts. Under the default orders there were 72 paths with a transition from minimum zero to a positive minimum, with rank three on both sides and an actual later guarded transfer. In every one the crossing was the first edit, was an addition, and the reference restart reproduced the full remaining path. The test shows when every presentation of the new state requires a transfer; the original invocation and its traversal were already in place.

A separate intervention on {0}, {1}, {0,2,3}, {2,3} deletes 0 at the third branch. The original atomic verifier accepts the deletion. It reduces the number of transfer-free presentations from 12 of 576 to zero of 576. This deletion is supplied in the comparison.

## Exact minimum before running the transfer loop

Fix a branch order. For each label mark the first upper branch initially missing it. Let a_i count the marks at branch i. Do the same for the stock canonical target to get b_i. The target in positional palette coordinates depends on widths and rank. Permuting the actual palette labels does not change b_i. In the original complement planner one guarded transfer moves one absence mark from the physical receiver to the physical sender. Initial filling removes redundant absences and leaves the first mark in place. Final filling takes place after all marks have reached their goals.

The minimum number of guarded transfers over palette orders for this branch order is

$$
\frac12\sum_i |a_i-b_i|.
$$

At least this many marks must move. To attain it, assign as many labels as possible to target palette positions with the same missing owner. This matches min(a_i,b_i) at each branch. Assign the other labels from surplus branches to vacancies at deficit branches. Each unmatched label then moves once: no destination needs more space than its admitted final capacity, so no capacity detour occurs. Minimizing the expression over the 24 branch orders gives the order-free minimum for the planner. This calculation gives a lower bound for any completed full-tree run and attains the bound whenever the corresponding full presentation is admitted. The checker constructs minimum-attaining palettes and verifies complete runs for 48 unequal-width configurations as well.

For four width-one branches at rank three, the preferred label's canonical absence is at the third branch and all the others' are at the first. Let A be the first branch's initial holding. The minimum over both orders reduces to the smallest, over the four candidate first branches, of |A| minus one if A shares a label with another branch, or |A| otherwise. One can put a shared label first and its other holder second. A private preferred label in A must move as well. Equivalently, **some order avoids every exchange exactly when a singleton branch has a label also held by a peer**. This concerns guarded peer exchanges; ordinary additions and contractions may still occur.

All 132 three-label rank-three starts admit a transfer-free presentation. With four labels, 2,784 admit one, and 168 force at least one transfer. The test compared the predicted minima with the original worker's observed minima across the complete sets of physical label and branch permutations, grouping equivalent indexed inputs for replay.

## A transfer across a recognizable partition

Use six labels and the four upper holdings {0,1}, {0,1}, {2,3}, {4,5}. The equal pair defines a group G before any traversal. Across a completed transfer loop the signed number of guarded releases from G to its exterior minus releases back into G equals the sum of b_i minus a_i over G. This follows by counting the change in marks in G; transfers internal to either side cancel. For these holdings that sum is nonzero in every traversal. If a member of G comes first, it owns four initial marks, and its group ends with five or six. If both outside sites come first, G goes from zero marks to one. If an outside site comes first and G second, G goes from two marks to zero or one. In all 17,280 branch and palette presentations at least one actual guarded exchange crossed this same partition. The net magnitude was one or two, and its direction varied. This is a discrete balance inside this algorithm.

## Can the first sender be named?

At rank three no label initially covers three of the four branches; otherwise one further label would cover the remaining branch. This applies also to the exact target. Consequently neither the initial nor the goal owner of an absence is ever the fourth site. A capacity detour cannot recruit that site either: for k labels the sum of the four starting support sizes is at most 2k. Each child width is at most its starting support size. The first three missing-label capacities therefore sum to at least k plus the positive width of the fourth. Only k marks exist, so at least one of the first three sites has spare capacity. The stock planner always uses the first spare. Thus putting any given site last excludes it from all guarded exchanges at that parent. A physical sender cannot be forced under unrestricted traversal in this kernel.

Historical case 2786 supplies additional information. The campaign first applies its cyclic relabeling and inflated preparation, then normalizes using the same traversal and palette convention. The retained start masks are [23,23,43,71]. Erasing both orders and enumerating every presentation of the same physical tree leaves four ways to generate that start with the archived preparation tag. In all four the first guarded source is branch 4 and its receiver is branch 5. Two send label 0 and two send label 1. The archive sends 1 on edits 9 and 10. Allowing all historical relabeling modes gives twelve compatible presentations, including first transfers from branch 1 to branch 4. This is a prediction conditional on the recorded construction; the runtime still receives an ordered tree. For the preceding two-absence width-five panel, S fires first for the tested label exactly when W and S are respectively first and second in the upper traversal.

The original compressed certificate reproduced to Git blob 9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e. The script uses the original transfer worker, full normalizer and independent path verifier. The family of compulsory examples establishes a property of the pinned update law on supplied trees.

[Checker](compulsory_exchange.py) · [Counts, 72 native transition records, and archive witnesses](compulsory_exchange_results.json) · [Previous direct-pair result](SOURCE_ROUTE_SWITCH.md)

From the repository root run with Python assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/compulsory_exchange.py ResearchHistory/UQCF-GEM/demos
```
