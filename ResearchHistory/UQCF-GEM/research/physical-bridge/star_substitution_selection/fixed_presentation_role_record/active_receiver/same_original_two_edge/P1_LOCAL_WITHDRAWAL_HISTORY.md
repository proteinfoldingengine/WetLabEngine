# Can local memory tell whether this withdrawal destroys recovery?

Two stock 39-site executions reach the same proposed withdrawal after 119 primitive membership edits. Through nine edges around the withdrawing site, the full ordered history of changes in the measured fields is identical. In one execution, a legal continuation can recover the original donor after the withdrawal. In the other, the withdrawal permanently rules out recovery under the verifier's budget of one rank deviation.

[Prospective comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7461193194) · [Earlier snapshot test and recovery bound](P1_LIVE_WITHDRAWAL_SCREEN.md) · [Replay](v1653_local_withdrawal_history.py) · [Exact observations](v1653_local_withdrawal_history.json)

## What the observer can remember

Use the same four-role v16.53 membership worker, original P1 grade transport and readback, target ranks, and role and child presentations as the earlier paired-fork test. Each pair shares the same tree and physical donor. The worker is invoked on the prepared masks, tree and rank targets. At every primitive frame from entry through the state immediately before the first withdrawal of role 2 at site 2, record each neighborhood site's membership flags, individual site grades and subtree totals for each role, current and target hitting rank, and the width computed by the stock worker. Site IDs and role ordering are fixed across each pair. These observations can give an observer more information than the withdrawing site actually reads.

At each radius, begin with the full tuple of these fields. Append a new tuple whenever any field in that neighborhood changes. Preserve order, all revisits and all simultaneous field changes. Only consecutive repeats are discarded. This models an observer driven by changes in those fields. It has no global tick announcing an edit elsewhere. Separately compare runs with global frame numbers.

## Registered comparisons

The archived one-fork and two-fork preparations both take the same withdrawal. The decision to preserve recovery would have to differ because exactly one of the withdrawals destroys every future faithful read under the one-unit rank bound. The replay reruns the earlier constructive controls and obstruction.

| Sites | Prior global edits, one / two forks | Largest radius with identical change histories | Ordered states at that radius in each run | First difference |
|---|---|---|---|---|
| 23 | 71 / 63 | 1 | 15 | At entry, 2 edges away |
| 27 | 83 / 75 | 3 | 68 | At entry, 4 edges away |
| 39 | 119 / 111 | 9 | 104 | At entry, 10 edges away |

In the 39-site case the positive control first distinguishes site 15. Its initial memberships, live rank, target rank and width differ. The histories at the withdrawing site itself contain the same four successive observations. For identical initialized memory, a deterministic update on each new local observation produces identical memory by induction through those observations. This holds for arbitrary memory size; it is a finite witness for the specified fields and runs.

## Exploratory equal-duration control

The registered pairs had different global prefix lengths. After seeing that result, we varied remote fork preparations and selected a pair with equal lengths. Keep the original one-fork run. In the two-fork run, reverse which child of each of the two remote binary forks initially holds role 0 and which holds role 2. Keep the tree, targets within each arm, donor at site 26, and worker unchanged. This adjustment changes remote starting memberships. Both executions now take the candidate as their 120th primitive edit. Their complete 104-observation histories still agree through radius nine, and the entry fields at radius ten distinguish them.

In the one-fork run the worker executes the withdrawal. A supplied continuation from the stock endpoint recovers the donor at frame 223 and the completed control passes the original verifier with peak deviation one. In the modified two-fork run a separate continuation *before* the cut recovers the donor at control frame 156, also within budget. Immediately after the stock cut only role 0 still holds positive subtree mass at site 2. Empty gains and upward pushes cannot recreate that mass there for another role. A faithful joint reconstruction therefore requires every descendant holder to use only role 0. The two descendant forks each require rank two, giving a total rank deficit of at least two. This rules out every faithful post-cut continuation within budget. These continuations establish recoverability; the stock worker does not choose them.

Giving the observer a global timestamp for each change alters the comparison. In the equal-duration pair the withdrawing site's fields first differ at global frame 37, and the radius-nine fields first differ at global frame 17. Comparing only the total elapsed edit count at decision time still gives 119 in both runs. The two original stock paths have peak rank deviations zero and one respectively, so an external monitor of global rank excursions can also distinguish them. No such monitor is passed to the withdrawing site in the test.

## Implication for a native repair

Remembering every observed local change cannot generate a distinction absent from that entire history. A deterministic repair rule that succeeds on both executions needs another distinguishing input, such as a record originating outside the tested neighborhood or a separately available timing signal. The test identifies where the chosen static fork data first distinguish these preparations. It does not establish that any message travels, that a native rule senses global ticks, or that a clock is necessary. The stock worker takes the same withdrawal in both cases. Whether another inherited operation conveys and consumes the missing distinction remains open.

Reproduce from this directory with `python v1653_local_withdrawal_history.py` and compare stdout with the adjacent JSON. The inherited modules check original Git blob identities and use SymPy. This follow-up is an author-side replay pending independent scientific review.
