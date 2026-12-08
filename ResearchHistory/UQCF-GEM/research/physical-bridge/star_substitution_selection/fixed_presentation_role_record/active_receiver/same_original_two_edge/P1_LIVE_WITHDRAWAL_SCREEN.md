# Can the records identify a destructive withdrawal before it occurs?

At frame 63 in the 23-site stock run, all 33 admissible primitive changes were tested. For a unit at donor 10, exactly one would destroy every remaining opportunity to reconstruct the original source within the one-unit rank budget. It is the move the worker takes next: withdrawing role 2 from site 2. Each of the other 32 has a verified continuation that recovers the donor. A calculation using only the present grades, the proposed change, the tree and its rank targets identified the destructive move before executing it.

This is an analytical test of the information available. The archived normalizer neither measures the grade inputs nor uses this calculation. Faithfulness below means recovering the original source at some future frame. The continuation can subsequently lose it before reaching the prescribed canonical endpoint.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7460819338) · [The preceding reachability result](P1_TERMINAL_SOURCE_REACHABILITY.md) · [Executable](v1653_live_withdrawal_screen.py) · [Results](v1653_live_withdrawal_screen.json).

## A sufficient test from the current records

Assume all initial grades are projections of one nonnegative source, losses push upward, gains are empty, holdings are ancestor-closed, and the tree and target ranks are fixed. For each role and site v, sum the current grade held in the subtree of v. Let c(v) count the roles with a positive sum there. Under the inherited continuous-occupancy formula a positive sum equals the original subtree total. At v, a zero sum in a role can never become positive by subsequent edits. Each positive role can lose that status only on withdrawal at v itself. Primitive withdrawal requires the role to be absent from the site's descendants, so the entire sum crosses the site's parent edge on that move.

For a proposed withdrawal decrement c(v) if the affected role has a positive sum at v. All other site counts stay the same. An empty gain changes none. A drop from one to zero permanently removes the ability to represent that positive subtree total. For a site with a positive count m after the move, any faithful later table can hold at most those m roles there. Nesting imposes the same cap throughout its subtree. At every internal vertex take the smallest applicable positive ancestor cap, including the vertex itself. If its required hitting rank (fewest roles covering its children) exceeds the cap, the excess is an unavoidable deficit. Sum these deficits once per vertex. A total above one rules out every faithful future within the verifier budget.

A count already zero need not distinguish an initially empty subtree from one whose last positive record vanished earlier. A bound within budget also need not provide a path. Exact classifications here require separate constructive checks. The test itself has no original-source label, frame number, stored history or future trajectory as an input.

## Full classification at frame 63

A unit at any site from 3 through 9 is already unrecoverable at the probe. The live bound registers a deficit of at least two. Each of the other 16 site sources is recoverable there. Crossing these 16 with all 33 admissible moves gives 528 cases. The calculation rules out 11. For each of the remaining 517 the original joint reader reconstructs the initial source along a control whose complete membership path passes the historical verifier.

| Initially positive point at | Single moves that destroy recoverability from this frame |
|---|---|
| Site 2 or sites 10–16 | Withdraw role 2 at site 2 |
| Exterior leaf 20, 21 or 22 | Withdraw role 0 at that particular leaf |
| Sites 0, 1 or 17–19 | None of the 33 |

For the exterior leaf case, the candidate removes its last positive holder. For the donor case the unit remains present in role 0, but two downstream forks would each have to fall one rank. These are distinct ways to lose joint recoverability.

The path witnesses are deliberately chosen after the candidate. Undo its membership change, retrace the stock memberships to the earlier frame 42, and propagate grades forward at every edit. For the withdrawal at site 1 in role 3, also clear the reopened role-3 slot at that site before the read. Complete the trajectory using the checked stock suffix. Undoing membership never rewinds grades. The same control for a given candidate works simultaneously for all the indicated recoverable sources. These controls establish existence; the worker does not choose them.

For nonnegative mixtures supported on the 16 initially recoverable sites, an edit is destructive precisely when it is destructive for at least one positive component. Necessity follows from the positive-subtree bounds above; other nonnegative components cannot cancel the disputed total. Sufficiency follows from the common control per candidate and linearity of each projection and grade update. Each protected combination therefore still reads back to the sum of its original components. All 16 subsets of the four possible destructive withdrawals were also explicitly realized with unit total mass by placing mass at any subset of sites 10, 20, 21 and 22 (using the root for the empty subset). Every one of the 33 controls was replayed for each such preparation. The roles, table and structural action list remain identical.

## A matched local view with opposite consequences

Construct a second pair on the same tree within each comparison. Both runs propose withdrawing role 2 at site 2. They have the same physical donor, role presentation and primitive rule. Farther down a side branch, one preparation requires rank two at one binary fork and the other at two. Its initial remote memberships are adjusted to realize the changed target. Extra intervening binary vertices each carry a side leaf. At the decision compare every site's role memberships, current grade vector, subtree totals for all four roles, live and target hitting ranks, and the stock producer's computed width. Tree adjacency and physical site identifiers are common. The joint reader refuses in both; the original v16.26 structural trigger is false and its local and global ranks agree across runs.

| Sites in each tree | All compared fields match through radius | Nearest differing field |
|---:|---:|---:|
| 23 | 1 edge | 2 edges away |
| 27 | 3 edges | 4 edges away |
| 39 | 9 edges | 10 edges away |

After the withdrawal in the one-fork run, continue to the stock endpoint, temporarily collapse that fork by one rank, and the original joint reader recovers the donor. The round trip passes the original verifier. In the two-fork run we verify an exact-rank recovery before the same proposed loss. Afterward the two-fork lower bound rules out any faithful continuation under budget. Thus a deterministic decision using just the listed current fields within nine edges must give the same answer in the 39-site pair, although the correct recoverability judgments differ. The whole target profile, initial remote state, and lengths of the histories differ. The test compares current observations; it does not rule out prior messages, a stored remote summary, or an observer with the full profile.

The local comparison and mixture census are extensions of the registered checkpoint test. The radius-nine claim is a checked finite witness. A prospective veto can use information about remote rank requirements, but no mechanism transmitting that information to the withdrawing site or acting on it has been established here.

Run python v1653_live_withdrawal_screen.py and compare stdout with its JSON. The screen is evaluated outside the stock worker. Grade inputs are obtained by the existing independent transport audit.
