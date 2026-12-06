# M2: a live vacancy routes the same existing symbol, without a prescribed buffer

## Same final target and identical initial receiving row

Use original v16.54 M2 `element` with four distinct elements, three block rows (R,A,B), capacities (1,2,2), width floors (0,0,0), and **the same** supplied final target ({0},{1,2},{3}). Both cases are present in the original generator's Cartesian product over valid starts and targets. The only changed starting affiliation is whether element 2 is held by A or B. R starts full at {1} in both, A holds incoming element 0 in both, and exactly one slot is vacant in both.

| Case | Start R,A,B | Unchanged stock emitted operations | Final R,A,B |
|---|---|---|---|
| 2 starts at A | {1}; {0,2}; {3} | move 1 R→B; move 0 A→R; move 1 B→A | {0}; {1,2}; {3} |
| 2 starts at B | {1}; {0}; {2,3} | move 1 R→A; move 0 A→R; move 2 B→A | {0}; {1,2}; {3} |

The buffer move is not prescribed by a separate field in the supplied target or in any caller-specified move list. In both, stock chooses out-of-place 0, is blocked because its target R is full, reads its resident 1, and sends 1 to the only row with space. In the first case B now holds **that same existing symbol 1** and the next iteration actually finds it there and forwards it to A; 1 in B is not a synthesized spare label or a post-run assignment. In the second case 1 is already in its desired final row at the same moment, so later stock action instead takes 2 from B. The witness changes both the buffer site and which symbol stock later takes from B, while the complete target and terminal states match.

Each operation is an actual add-before-delete pair. At the even-index event boundaries each symbol has one owner; at the odd midpoint the moved symbol is present in both old and new rows. The same symbol survives and is used in the stock code, but **no unique microstep custody channel**, P1 source-unit transport, or physical provenance is proved. The program reads the whole table and chooses misplacements relative to a supplied target.

## What removes row-order priority here

At every complete transfer boundary there are four uniquely held elements and five capacity units. Because no row overflows, vacancy counts are nonnegative integers summing to one. Thus a request to buffer from a full row has exactly one capacity-admissible receiver, even though the implementation uses `next`. Once a resident is buffered, the full row can receive the desired element. This uniqueness removes the buffer-destination tie only in this regime. It does not choose the prescribed final target or the initial out-of-place symbol, and does not imply this order is the only admissible abstract trajectory.

All six permutations of the three row slots replay both arms with the same structural itinerary and pass the original full verifier (12 runs). All 24 simultaneous label permutations per arm replay and pass (48 runs). The same translated three-move timelines occur in the eight label permutations where 0 stays below both 1 and 2 numerically. Adverse control: relabeling 0 and 2 reverses their priority, and in the second starting table stock transfers 2 to A first without buffering 1 at that step. It is the **buffer destination** that does not depend on slot presentation for these runs, not the whole M2 event order.

This extends the previous M7 result in one precise respect: local capacity fixes an intermediate recipient without a supplied intermediate destination or a row-order tie, and a stable existing symbol can pass through it and be consumed later. The final interactions remain partially prescribed by the supplied target and numeric priority, and no native availability read at a physical receiver is derived.
