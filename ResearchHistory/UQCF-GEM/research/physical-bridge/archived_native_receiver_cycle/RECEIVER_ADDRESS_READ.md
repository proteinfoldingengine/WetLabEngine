# A later stock operation reads the distributed receiver records

The original v16.53 program uses the records from the [recursive exchange](RECURSIVE_EXCHANGE.md) to determine which descendants its next role replacement edits. The caller gives this operation the enclosing subtree M, an old label x, and the new label 0. The implementation enumerates the sites below and including M whose own holding contains x. It adds 0 at exactly those sites and then removes x there in reverse order. The old-label membership of each site determines whether that site participates. The enclosing transport routine chooses the replacement command. [Original worker and caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L108)

## Hold the command fixed and move the earlier receipt

Keep the outer selector at 4, all starting holdings fixed and the physical fork names fixed. Change the earlier presentation of just one cell from A,B,C,F to C,B,A,F. Its native guarded exchange now sends 4 to C instead of A. All other cells run in their original order. At entry to the later stock replacement of 4 with 0, aligning the physical names shows that only A, C and their four leaves in that cell differ. All holdings elsewhere, including at M, its ancestors and the selector, agree.

| Same later command on M | Earlier receiver A | Earlier receiver C |
|---|---|---|
| Holdings at A's leaves before the command | Both hold 4 | Both hold 2 |
| Holdings at C's leaves before the command | Both hold 2 | Both hold 4 |
| Change at A's leaves | Add 0, remove 4 | No edit |
| Change at C's leaves | No edit | Add 0, remove 4 |

This example uses the two-cell tree and switches its first cell. The historical routine enters the command after edit 135 in one trajectory and 133 in the other. The comparison aligns by program operation. In both runs there are 30 primitive edits in this replacement, including at other sites that hold 4. The same experiment works with selector 5 and the stock replacement of 5 with 0.

## Separate the local read from earlier traversal

Every input to the read was taken from an uninterrupted original trajectory. The test replays each naturally issued command on its captured input with the nodes mapped back to a single reference traversal. The replay and observed stock command have identical physical edit multisets and final states. Earlier traversal can affect the order in which edits are visited. With a fixed payload, switching any tested group of cells changes exactly six input sites per switched cell. The two leaves of its new guarded receiver participate in the later rewrite, and the two leaves of the displaced fork receive no edit. As a separate control, the checker issues the other candidate's replacement at the same checkpoint. That label is absent throughout M by then, and the historical worker emits zero edits. This last command was introduced by the test.

| Binary depth | Cells per run | Earlier order patterns tested | Complete original trajectories, both payloads |
|---:|---:|---:|---:|
| 1 | 2 | All 4 subsets of switched cells | 8 |
| 2 | 4 | All 16 subsets | 32 |
| 5 | 32 | Neither, alternating halves, all (4 patterns) | 8 |

All 48 complete paths passed the historical independent verifier against its canonical endpoint. Across the 400 cell instances the later native operation updated both leaves at every guarded receiver. Each of the eight 450-node runs contained 510 primitive edits in the observed replacement, distributed across 255 sites. These include sites outside the tracked receiver leaves. The segment replays were checked for admitted states, primitive edits, and rank excursions against the original profile. The matched replays also reproduced the naturally observed segment endpoints.

## What remains to derive

The finite record has a demonstrated downstream use. It determines participation in an actual update, and that update consumes the record. It is also read by an ancestor's traversal. The evidence leaves open whether a receiver's own holdings can initiate a subsequent interaction or choose its outgoing operation and peer. The earlier fork orders used to move the receipt were supplied. The initial invocation, the topology, and delivery of a complete historical campaign receipt remain open as described in the [November 28 checkpoint](RECEIVER_PROGRESS_2026-11-28.md).

[Reproduction script](receiver_address_read.py) · [Results for all 48 runs](receiver_address_read_results.json)

From the repository root, run with Python assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/receiver_address_read.py ResearchHistory/UQCF-GEM/demos
```
