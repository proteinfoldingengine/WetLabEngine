# A legal withdrawal can close every remaining route to faithful joint reconstruction

In the 23-site example, the worker reaches frame 63 with disagreement. A legal 21-edit continuation from there restores the original donor unit to the joint reader at exact target ranks. The stock worker instead withdraws role 2 at site 2 on edit 64. From that edit onward, no path of any length using the inherited grade updates and the permitted one-unit rank excursion can restore the original joint answer. Role 0 continues to record the original unit at the correct donor throughout the entire stock call. The obstruction concerns agreement among the records.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7460637045) · [Prior stopped-worker result](P1_DISAGREEMENT_TRIGGER_TEST.md) · [Executable](v1653_terminal_source_reachability.py) · [Counts and order census](v1653_terminal_source_reachability.json).

## Why the obstruction persists

Fix a common initial nonnegative source. Suppose the source has positive total in the subtree of v. A currently held role that lost v, or first acquired v after entry, has zero current subtree sum there under upward-only transfers on losses and empty gains. Further applications of these rules cannot restore a positive subtree sum in that role at v. An original cannot return from an ancestor. This is the [continuous-occupancy rule](P1_EXACT_RETURN_JOINT_READER.md).

Consequently, at any future frame that reconstructs the original source, every role then holding v must belong to the set of roles that have continuously held v through the present. That set can only shrink. Suppose it has m members. By ancestor closure all sites below v then draw from at most m roles. At every internal vertex u in that subtree its hitting rank (the fewest roles needed to cover its children) is at most m. The sum over those internal vertices of max(0, target_rank(u)−m) is therefore a lower bound on the total rank excursion of any faithful future frame. A bound exceeding the verifier's budget of one excludes all admissible faithful continuations. This argument applies to controls as well as scheduled stock moves. It presumes the fixed tree, rank targets and grade laws.

## The exact edit

Start with the previous binary-first 19-site tree. Its wide branch contains a rank-two binary fork, while its two narrow donors have two and three children. For the 23-site tree replace the wide fork by two such forks under a rank-one parent. Both forks lie below site 2, as does the tested source at the binary donor, site 10. The two forks themselves carry zero source mass. The first four-role masks are [8388031,1,735,3]. The 109-edit full call passes the stock verifier with zero rank excursion.

At frame 63 the continuous roles at site 2 are 0 and 2. Following the previous 21 membership edits in reverse returns the support table to frame 42. Grades are updated forward under P1 throughout this alternative. The original reader reconstructs the site-10 source. Following the old suffix from the revisited table completes a path that verifies at zero excursion. This proves **some** faithful frame remains reachable; the control does not preserve the faithful answer all the way to the canonical endpoint.

Stock edit 64 withdraws role 2 from site 2. Only role 0 has held that ancestor continuously afterward. Faithful reconstruction would now require both rank-two forks to use only role 0. Each would have rank one, forcing total excursion at least two. All earlier stock frames can follow the prefix to frame 63 and take the tested recovery. Thus edit 64 is the first edit that makes reaching **any** faithful frame impossible within budget. The joint reader refuses immediately before and immediately after this edit. The archived v16.26 structural trigger is false; its local and global cover ranks stay 1 and 2, respectively.

Under the default role order there is a stronger requirement that was already infeasible at input: faithful recovery specifically at the designated canonical endpoint. That endpoint requires role 1 at site 1, above the donor, but role 1 was absent there initially. It can never carry the positive original subtree sum there. The frame-64 boundary concerns the loss of temporary faithful recovery anywhere.

## Sharp costs from the stopped state

Repeat the construction with one, two, four, or eight disjoint rank-two forks. At the canonical endpoint only role 0 has continuously held site 1. For a donor unit, faithfulness requires every descendant of site 1 to hold only role 0. Each right-hand fork leaf presently holds only role 1. Add role 0 at each such leaf, then withdraw role 1 in reverse preorder from every site below and including 1 where it remains. The replay verifies nesting and independently measures the rank at every step. At the end the old joint reader returns the exact donor. The k gains and 3k+1 withdrawals are all necessary membership differences, and the achieved peak k meets the rank lower bound. For k greater than one this is an explicitly over-budget comparison.

| Sites | Rank-two forks | First irreversible edit under budget one | Minimum edits from terminal state for faithful donor | Minimum peak excursion |
|---:|---:|---:|---:|---:|
| 19 | 1 | No such loss on this stock path | 5 | 1 |
| 23 | 2 | 64 | 9 | 2 |
| 31 | 4 | 76 | 17 | 4 |
| 47 | 8 | 100 | 33 | 8 |

The 19-site five-edit control actually recovers the donor within budget; the worker had stopped without taking it. Reversing the control returns to the designated canonical endpoint, where disagreement returns. For all four fixtures we tested every initial point source. The root and its three exterior leaves are already faithfully reconstructible at the endpoint. Inside the site-1 subtree the original source can be reconstructed at peak k except at the k right-hand fork leaves, which lost their last continuously holding role and cannot recover their original unit even if the rank bound is relaxed.

## Agreement on a different source and dependence on presentation

Starting at each stopped table, we supplied a second full normalization with reversed role order and a third with the default order. Both are unmodified calls. The concatenated path passes the original verifier at peak one and returns to the identical terminal membership table. The joint reader now accepts a unit at the root instead of the prepared donor. This resolves disagreement by changing the reconstructed source. The two calls and their orders were supplied by the experiment.

In a separate control, we fixed the 23-site initial physical memberships, tree, target ranks and original source, and varied the role order of the original invocation across all 24 permutations. Two orders, (0,2,1,3) and (0,2,3,1), finish faithfully at their order-specific canonical endpoint. Two orders beginning with (2,0) reconstruct site 2. Twenty end in refusal. Each full path was independently checked in its own role presentation. No operation choosing an order from the graded records was introduced or observed.

Run python v1653_terminal_source_reachability.py and compare stdout with its JSON. It uses the pinned stock normalizer, independent rank verifier, scalar push, original joint-reader function bodies and structural atomic verifier. The experiment supplies the graded evaluation; the worker still selects its edits from memberships and ordering. This result identifies where an admissible scheduled edit can destroy recoverability without triggering a repair.
