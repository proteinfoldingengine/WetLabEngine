# A single missed grade write identifies its receiver, site and amount

On the seven-site relay, the records immediately after one missed positive write suffice to locate and correct it. The calculation has no earlier table, edit log, source label, receiver index or proposed amount. It uses the tree and current graded views. The unchanged membership worker makes the same 13 edits for all seven point sources and never calls the grade reader. The correction below is executable as a separate calculation. The archive still needs an inherited operation that invokes a correction before the distinguishing records disappear.

[Registered relay test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7462993471) · [Registered current-record test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7463025308) · [Prior relay correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7462813192) · [Replay](p1_refusal_conditioned_relay.py) · [Exact counts](p1_refusal_conditioned_relay.json)

## Identification from the current records

Assume a rooted tree, ancestor-closed charts covering all sites, and chart grades initially equal to the P1 projections of one nonnegative global grade. A single primitive membership addition gives one chart a new site with a zero entry and leaves all its old entries and all other charts intact. These are the premises of the diagnosis. The calculation itself receives only the post-edit cover and grades.

In each chart that holds site v, sum the grade of v and its retained descendants. This is exactly the v component of the archived P1 projection onto the root-to-v chain. Before the edit, every holder of v has the same sum, since each is the projection of the same global grade. Let a be that sum at the gained site.

If a is positive, there is exactly one site where two holders disagree. The new holder reports zero there and all other holders report a. There is at least one other holder by pre-edit coverage. The gained site has no descendants in the receiver because its old chart was ancestor-closed. Adding a zero coefficient cannot change any previously retained site's subtree sum. Other charts have not changed. These facts prove both the unique site and the unique receiver. When a is zero the empty insertion is already faithful.

The old receiver grade placed this subtree's a at the gained site's parent, its nearest retained ancestor. Transfer exactly a from that parent coefficient to the new site. Nonnegativity guarantees sufficient mass at the parent. Every older subtree sum is preserved and the new sum is now correct. Equivalently, the original v16.23 two-chart gluer constructs the enlarged receiver grade from the old receiver and any donor's P1 projection onto the root-to-site chain. The fixed grade is the exact projection of the original global source, so every chart now agrees. This determines a unique faithful correction for this failure model. It does not imply a unique legal membership edit or a general decoder for arbitrary corruption.

The numerical amount matters. At the first gain, put a unit on the branch, divided between parent 1 and leaf 4. The receiver initially holds the whole unit at 1 for every split. An empty insertion is accepted at a=0. All four positive quarter-grid amounts give the identical refusal. Under the binary promise a is either zero or one, so a refusal plus the receiver's known unit suffices to determine the number. Moving the whole unit on refusal fails for a=1/4, 1/2 and 3/4. Reading the current holder's subtree amount gives the correct value in all cases. A separate nonleaf test has two donors whose raw coefficients at the gained site are 5/8 and 3/8; both supply the same correct subtree sum of 7/8. The address and correction follow the sites and roles under relabeling.

## Original relay and independent inverse check

Hold the complete tree, starting masks (95,47), rank targets (2,1), role order and stock call fixed. The verified 13-edit membership path first returns to the full starting table at edit 10. For every unit source on the seven-site quarter-grid, drive a separate grade calculation through those first ten edits. Each receiver input prior to a trial is faithful. Losses use the original P1 push. Gains are first tried empty. Test each grade calculation against the true source using the archived joint reader. The true source enters initialization and scoring only. The routine that identifies a faulty receiver sees only the current tree, views and numerical chart records.

| Current observation on the 210 sources | Cases | Result |
|---|---:|---|
| Missed positive write on gain | 531 | Exact receiver, site and amount in every case |
| Empty gain already faithful | 519 | No correction |
| Faithful loss | 1,050 | No correction |

For all 531 faults a second calculation separately undid **every** possible covered, zero-valued single-leaf insertion, in every role, and passed each predecessor to the original positive gluer. Exactly one predecessor was compatible, and its reconstructed global grade matched the initialization. This checks the address without relying on the disagreement calculation. The successful current-cover tests are conditional on a faithful predecessor and immediate observation. The full worker replay never installs the proposed observer or handler.

## When does the distinction expire?

Allow the analytical handler to act on any subset of the five gain opportunities. Count a schedule as successful only if all charts faithfully reconstruct the original source at every frame through the return. For a point source the following edits require a correction if gains default to zero.

| Initial point | Required gain edits |
|---|---|
| Root 0 or exterior 5 or 6 | None |
| Branch parent 1 | 6 |
| Leaf 2 | 6, 7 |
| Leaf 3 | 6, 8 |
| Leaf 4 | 1, 6, 9 |

A nonnegative mixture needs the union of the edits needed by its positive components. This follows from linearity of the subtree sums and absence of cancellation. All 32 schedules were replayed for each of 210 quarter-grid sources, stopping at the first loss of faithfulness. Of 6,720 schedules, 1,675 stayed faithful through the return. All other first-failure indices matched the predicted earliest skipped positive write. These are exact enumeration counts; they assign no probability to the admissions or schedules.

For the matched leaf-4 versus parent-1 sources, the first gain calls for different receiver grades. If the leaf write is missed, the full arrays still distinguish the original sources through edit 3. At edit 4 they become identical. The current-record calculation then sees no dispute and the positive joint reader accepts a unit at parent 1 in both runs. A later calculation given only these records cannot recover which source was prepared. Edit 6 requires the same branch amount in both arms, while edit 9 must again distinguish the leaf from its parent if prior writes were faithful.

## What is executable and what remains open

The new result removes the need to hand the grade calculation a repair address, a donor identity, a source label or a guessed amount. The experimenter still initiates the checks and applies the grade writes. The membership worker reads none of those grades and schedules no such feedback. The remaining causal question is whether an inherited operation makes these current subtree amounts available for comparison and enacts the indicated write while the fault is still visible. The current records cease to determine it after the demonstrated collision. This analysis makes no assumption about physical time or a quantum implementation.

Run `python p1_refusal_conditioned_relay.py` in this directory and compare stdout with the adjacent JSON. The imported harness pins the archived producer, verifier and grade-engine identities. Author replay and repeat complete. Independent scientific review pending.
