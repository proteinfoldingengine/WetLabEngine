# One outer leaf switches a later receiver call from zero edits to six

In a two-cell preparation of the original v16.53 normalizer, changing a single outer leaf from 0 to 3 changed what happened on the second visit to each wide receiver. Under the forward presentation, the receiver had identical holdings at every site immediately before that visit. Both calls had the same five labels and requested ranks. The enclosing recursion delivered those labels in different orders. Applying either incoming order to either saved receiver reproduced the edit sequence for that order.

This is a positive result about how the old rule uses upstream information. The stronger test in the [protocol](PROTOCOL.md) asked whether a source could leave a distinction inside a receiver that would change its later action once the exterior and incoming order agreed. The predeclared screen found zero such pairs.

## Predeclared single-cell test

The only change to the named starting state was the set of labels at S. For each of 24 orders of the four branches, the screen considered all 255 nonempty subsets of eight labels and kept the original legal rank profile. Comparisons were within each order at the actual second call to A. The exterior included the root of A and every site outside A. A match also required identical ordered incoming labels and requested ranks.

| Varied site | Scope | Verified paths | Pairs matching at the call | Different receiver interiors | Different edit sequences |
|---|---|---:|---:|---:|---:|
| S, a leaf | Predeclared | 72 | 72 | 0 | 0 |
| U, a leaf | Additional control | 24 | 0 | — | — |
| B, a peer root | Additional control | 3,072 | 195,072 | 0 | 0 |

Every rank-admitted path completed. All matched S pairs had already converged throughout A when the call began. The number of pairs counts unordered comparisons within a preparation. They share paths. The conclusions concern these fixtures and this boundary.

## Exploratory enclosing construction

We joined two copies of the historical wide-receiver fixture to a binary root and supplied five ternary wrappers. Their selector labels, from inner to outer, were 0, 1, 2, x, 4. Only the current value at the fourth marker leaf, site 11M, differed within a pair. Both A receivers started identical across arms. We tested all 24 orders of the two cells' four branches, with the same order in both cells. We used two presentations, the original global label and wrapper-child orders and their simultaneous reversal. The trees and initial invocation were supplied.

We first compared x = 3 with x = 6. Across all 96 second-visit comparisons (24 orders × two cells × two presentations), both receivers made six edits. Swapping 3 and 6 in one sequence reproduced the other exactly, including node names and edit directions. This control detects a change of payload alone.

An exploratory scan of marker values identified x = 0 versus x = 3 as an on/off comparison. We then checked that pair across the same panel. All 96 first visits made zero edits in both arms. On every second visit the 0 arm made zero and the 3 arm made six. The controls identify two distinct cases.

| Presentation | Second-visit comparisons | Receiver holdings identical | Incoming labels for x = 0 / x = 3 | Edits |
|---|---:|---:|---|---|
| Forward | 48 | 48 | (0,1,2,4,3) / (0,1,2,3,4) | 0 / 6 |
| Reversed | 48 | 0 | (0,1,2,4,7) / (0,1,2,3,4) | 0 / 6 |

For the forward case we performed four restarts at each boundary, crossing the two saved receiver states with the two observed orders. Ranks were (2,4) throughout. Both copies returned zero edits under (0,1,2,4,3). Both produced the identical six physical edits under (0,1,2,3,4). Diagonal restarts matched the native enclosing runs. The original verifier checked all four local paths. In the reversed presentation both the holdings and the incoming label set differed, so those cases do not isolate order.

For example, the first forward receiver in branch order SABU entered its second call at frame 95 in each arm. The six edits added 3 at AQ and A3, removed 4 at A3 and AQ, added 4 at AL, then removed 3 at AL. Leaves A3 and AL exchanged which label they held. Every edit was inside A. Frames count program edits.

## What selected the action

The ternary rule promotes a shared label in the priority inherited by a child. The four-child routine filters the inherited list to the labels held at the child root and visits each child again after the root operations. In the forward example this changes the relative priority of 3 and 4. The original program makes the six local edits. The parent's fixed second sweep initiates the call in both arms. The source marker is still different outside A at every paired boundary in the enclosing test.

A companion [relay experiment](https://github.com/proteinfoldingengine/WetLabEngine/blob/1b4d689ebe117b75154fa4af01f7cbec39b6a0a5/ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/RELAY_DECISION.md) tests the outgoing destination in a separate construction. With the same first physical handoff, its recipient keeps the label or sends it to C or D depending on the enclosing selector. We reran that checker at the cited revision. Its 108 paths split 36/36/36 and reproduced the archived JSON byte for byte. The six local edits above and the relay belong to different runs.

The open receiver-memory test requires two source histories that produce different holdings inside a receiver before a later stock call with the same exterior and the same incoming arguments. Observing different local actions at that call would link the divergence to a stored distinction. Whether the state can also initiate the call is a separate question.

## Reproduction

Use CPython with assertions enabled and run these commands in this directory. The recorders observe the historical normalizer at its actual calls. The original path checker verifies each full trajectory. The recursive checker projects every local frame back onto the full trajectory and compares the reference branch order to an uninstrumented full replay in both presentations. Compressed files contain the per-order results, including the actual incoming orders, frame offsets, exterior differences and crossed controls for the recursive cases.

```bash
set -eo pipefail
python replay.py | cmp - <(gzip -dc flat.jsonl.gz)
python recursive.py 3 6 | cmp - <(gzip -dc recursive.jsonl.gz)
python recursive.py 0 3 | cmp - <(gzip -dc on_off.jsonl.gz)
```

[Original v16.53 producer](../../../../demos/v16.53-four-child-boundary/producer.py) · [Source-only scan](replay.py) · [Enclosing replay and crossed controls](recursive.py) · [Earlier guarded-width construction](../GUARDED_WIDTH_RECORD.md)
