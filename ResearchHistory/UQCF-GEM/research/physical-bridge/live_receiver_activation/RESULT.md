# A transient receiver state activates an inherited packet rule on a copy

A single change at a prepared source makes a different subtree briefly need two labels to cover its own rows. A second archived program, when given those rows, detects the rise and generates writes without a source flag, label pair, receiver address or edit index. One generated leg restores the preceding frame. The other writes to two previously untouched tips. The enclosing historical program does not dispatch that second program. Its invocation on a copy is supplied in this experiment.

## Construction and prediction

The full root holds {a,b,c}. Its children are S={a} or {c}, B={b}, and R={a,c}. Give R two children, each with two leaf children. All six proper descendants of R initially hold {a}. Thus the seven local rows at R agree exactly across sources. Start the unchanged v16.53 normalizer with its tree and measured cover profile. Independently submit the seven receiver rows from every frame to the unchanged v16.54 M1 layers worker. Its target of one is fixed to the common initial receiver cover. This flat cover is the minimum number of labels hitting every receiver row. It is distinct from the vector of covers of immediate children on the tree.

| Local result | Source {a} | Source {c} |
|---|---:|---:|
| Initial and terminal receiver cover | 1 and 1 | 1 and 1 |
| Largest cover during the run | 1 | 2 |
| Presentations with a generated packet | 0 / 288 | 288 / 288 |
| Frames at which the guard fired | 0 / 7,488 | 1,152 / 7,488 |

The 288 presentations exhaust outer sibling, binary sibling and palette orders. Frames are repeated measurements along exact finite paths. In all 288 paired presentations the complete terminal tables coincide. On the original six-site control the same guard stays quiet in all 72 presentations per arm. A label-free observation of the ten-site receiver at an active frame suffices without the earlier local edit history. An observer still needs access while that state exists.

## Why the packet responds

The unique outer overlap puts the source label first in R’s recursive palette. In the {c} arm, the first processed branch expands its tips to {a,c}, then one tip drops a. At that instant it is the sole c-only row. The two unvisited tips in the other branch are the only a-only rows. Every other local row holds both labels. The local cover is exactly two, with {a,c} the unique minimum pair. In the {a} arm compacting keeps a throughout the receiver. Any later uniform role change there adds its replacement throughout before removing the old role, preserving a one-label cover.

M1 recomputes this cover, enters its loop only above target, and constructs both directions of a packet from the pair. Adding a wherever c is held changes just the newly c-only tip, restoring the exact preceding receiver state. Adding c wherever a is held changes just the two unvisited tips. Reversing the packet palette exchanges the two leg orders in all 288 tests. Both generated legs start from copies of the observed state. The published M1 certificate connects the two resulting endpoints after replacing the maximum-cover portion of its path. Substituting false peak metadata left the producer’s generated paths identical and the verifier rejected the record in every presentation. [Original packet and loop](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3994af12cacde3921f88e935be995878a1c48d9/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L11) · [Packet semantics](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3994af12cacde3921f88e935be995878a1c48d9/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py#L75)

**Full-tree control.** Reattaching each leg to a copy of the unchanged exterior preserved every internal cover at every step. All 288 rollback gains and 576 gains at the other tips had legal, verified inverse withdrawals. Both legs cleared the local packet guard. A fresh normalization from either endpoint recovered the ordinary terminal table. The same two tip gains also occur consecutively in the ordinary normalizer in both source arms. Observing those writes alone cannot identify a previous packet activation. [Checked counts](full_tree.json)

## What initiates an action on the six-site precursor?

Give R just two leaf children holding {a}. At the input, R losing c is the sole legal atomic withdrawal in both arms. A completed normalization is also available and starts by adding c to a tip. When normalization runs first, its fourth tip edit leaves both tips holding the source label. The other label then becomes legally removable from R. This is the sole legal withdrawal anywhere, and the enclosing worker executes it next in all 72 presentations per arm. Swapping only the two singleton values together at a fixed source flips the sole permitted withdrawal. The parent's implementation takes the edit from its earlier ordered palette and width. Legality depends on the current tip holdings. Selection in this implementation uses saved arguments. [Producer at the child return](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3994af12cacde3921f88e935be995878a1c48d9/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L151)

At completed-call boundaries, exhaust all withdrawals and remeasured normalizations, allowing a fresh presentation every time. If the source holds c, withdrawal first reaches a closed six-state set of root cover three. Normalization first reaches an 18-state set of root cover two. If the source holds a, both orders lead to root cover two (18 reachable states from either start after the first call). All nonroot rows are then singletons, ruling out a further union-preserving withdrawal. Normalization preserves the measured root cover. An inverse gain can restore the starting holdings, so the closure depends on the declared menu. The first worker is consequential on this exact preparation, and the holdings admit both workers.

## Provenance and reproduction

The checkpoint test is a new composition of two pinned implementations. v16.53 obtains its campaign cases by enumeration and calls its own normalizer. v16.54 dispatches on the family in the supplied case identity. The inspected entry points provide no callback that sends v16.53’s receiver frames to M1. The target-one, three-label cases pass the full M1 per-record verifier. The original M1 layers campaign enumerates four to six labels and target three. The tree, source preparation, receiver-subtree projection, call timing and target convention are explicit inputs. No physical observer or autonomous scheduling law is inferred. [Normalizer campaign](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3994af12cacde3921f88e935be995878a1c48d9/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L299) · [M1 campaign domain](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3994af12cacde3921f88e935be995878a1c48d9/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/universe.py#L31) · [Archived dispatch](https://github.com/proteinfoldingengine/WetLabEngine/blob/d3994af12cacde3921f88e935be995878a1c48d9/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L325)

The [primary plan](PLAN.md), [leg prediction](FOLLOWUP.md), and [embedding prediction](FULL_TREE_PLAN.md) were committed before their respective tests. The known six-site receiver-history observation was disclosed in the primary plan. Run from this directory in a checkout containing the parent source tree. Python 3.10+ and its standard library suffice.

    python replay.py | diff - results.json
    python first_packet.py | diff - first_packet.json
    python full_tree.py | diff - full_tree.json
