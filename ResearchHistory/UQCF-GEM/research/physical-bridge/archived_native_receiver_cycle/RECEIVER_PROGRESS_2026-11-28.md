# From a source event to a receiver’s own record

**UQCF-GEM · Path A · Research checkpoint · November 28, 2026**

Can an interaction arise from the informational state, find its destination, and change what the receiver itself holds? The strongest result so far is a matched pair of runs of the original v16.53 program. Changing one outer leaf changed what 32 receivers stored. The program generated every local release and acquisition within a single invocation. The experiment still supplied the invocation, the ordered tree, and its starting holdings.

## What changed in the evidence

| Question | Result | Evidence |
|---|---|---|
| Where did the four original event receipts go? | The v16.27 campaign saved four receipts. Replay reproduced all 1,509 bytes of the log. Its file reader compared four totals. A separate historical verifier read individual fields from an in-memory witness and returned a global summary. | [Historical log](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v16.27-increment-attribution-closure/completion/evidence/historical-producer.log) · [Reader tests](https://github.com/proteinfoldingengine/WetLabEngine/blob/9538c0d3efe41e4b5cccae125659d176453e71d8/ResearchHistory/UQCF-GEM/research/physical-bridge/receipt_remote_withdrawals_reader/RESULT.md) |
| Did these events affect a particular other chart? | Yes. After chart 2 released site 1, chart 0 lost the ability to release it. Releasing site 2 instead constrained chart 1. Tests on the logged states identify the affected chart in all four events. Its holdings were identical immediately before and after the source release. | [Four-event replay and exact criterion](https://github.com/proteinfoldingengine/WetLabEngine/blob/bac17edd56686fdbe13ab4e2443d153ff27f881a/ResearchHistory/UQCF-GEM/research/physical-bridge/receipt_remote_withdrawals/RESULT.md) |
| Can a receiver’s own edit carry enough information to identify a source event? | In 58 of 226 guarded peer transfers from a separate v16.53 archive, the receiver’s address and before-and-after holdings, together with the ordered rule, sufficed to reconstruct the complete source-deletion record. This is a decoding result. An original operation that deposits a complete historical receipt at the receiver remains unverified. | [Reconstruction and limits](TWO_SITE_RECEIPT.md) |
| Can the program itself make an exchange compulsory? | Across 2,952 four-label starting states at rank three, 168 already required a guarded transfer under every branch and label order. In 72 additional runs the program’s first edit created that condition, and a transfer followed. From that intermediate state, continuing normalization requires a transfer. | [Criterion, exhaustive counts and replay](COMPULSORY_EXCHANGE.md) |
| Can a source distinction produce a receiver-owned record? | In a new pair of preparations for the original v16.53 code, a single outer choice changed the label written at each of 32 receivers. Both candidate labels entered every receiving cell in both runs. The local holdings distinguished the two histories for a measurable interval. | [Construction and verification](RECURSIVE_EXCHANGE.md) |

The first two rows trace the same four receipts. The later rows use a different historical program and, for the 32-receiver result, newly constructed inputs. No run traced one of the original four receipts through all five rows.

## What one receiver actually did

In the smaller 30-node replay, the two alternatives were labels 4 and 5. Both entered the first cell at edits 1 and 2. The outer leaf’s unique shared label determined which one the program placed first in the cell’s local ordering. The four forks of this cell were visited in the order A, B, C, F.

| Primitive edit | Observed change |
|---|---|
| 9, 13, 17 | B, C, then F acquired the selected label. At this point the prior edits identified both endpoints of the coming handoff. The second fork to gain the label, C, would release it. The only fork still missing it, A, would receive it. |
| 22–23 | C released the label and A acquired it. |
| 24–25 | A’s two leaves acquired the selected label. At local completion both held that label exclusively. |

The caller supplied no individual cut, destination address, or leaf write. The named route still depended on the traversal convention. In a 144-run comparison that varied presentation and selector, all 192 cells in the two selected arms transferred the chosen candidate. Changing the outer selector to 0 let both 4 and 5 reach every control cell’s root. Neither candidate then underwent a guarded transfer in any of the 96 control cells. [Control counts and per-cell evidence](recursive_exchange_results.json)

## How long the records lasted

In each 450-node reference run, the checker found a common interval from frame 1,899 through 2,272 inclusive. At any of those 374 whole-tree states, reading **one** of the 64 receiving leaves distinguished the two preparations. All 64 held only 4 in one run and only 5 in the other. By the final edit, 3,731, every measured receiving leaf held 0 in both runs. Frames count primitive edits in the program. The duration has no assigned physical time unit. The original path verifier accepted the full trajectories. [Proof, replay instructions and retention windows](RECURSIVE_EXCHANGE.md)

## What would meet the discovery standard

**Interaction.** The original rules generate the individual handoffs and the edits that make exchange compulsory. Deriving the onset of the enclosing operation from the retained state remains open.

**Destination.** Once a run is underway, the three prior gains predict a particular sender and receiver before release. Changing traversal can change which named forks serve those roles. A stronger result would derive the routing choice from the information available before traversal.

**Receiver.** The selected distinction resides in the receiver’s own holdings and survives other edits. The demonstration establishes access during an identified interval. A further test in this 32-receiver construction would show whether a receiver uses its locally held label to choose between subsequent actions without consulting the outer selector.

**Geometry.** On the prepared binary family, the rule reaches all $2^d$ terminal cells at finite depth $d$; direct replays cover depths one through five. The tree already contains those branches. The outstanding geometry question is whether an informational rule can generate the branching relation itself and yield a measurable scaling law. A connection to quantum fractals or spacetime curvature remains a research question.

[Executable reproduction](recursive_exchange.py) · [Earlier enclosing-selector experiment](PARENT_SELECTED_RELEASE.md) · [Agent review thread](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7244911282)
