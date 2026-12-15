# The receiving branch can be fixed before the first move

A retained-width inequality determines the branch that stores a transferred label at the completion of a stock v16.53 disjoint normalization. The proof does not require a sibling order. Two candidate branches have the same topology and unchanged root holdings across preparations. Modifying only their leaves exchanges their widths and reverses the destination of the same label from the same source. In a second experiment another retained overlap selects which of two source labels is carried. The writer gets neither a receiving address nor a per-transfer instruction.

## Derivation

At a binary or ternary node whose child supports are disjoint and whose rank equals its arity, the historical normalizer packs the children's retained roles into consecutive blocks of the local palette. Let W be the sum of the child widths. A particular child of width w occupies positions s through s+w−1, using zero-based indexing. Its offset s is the sum of the widths of the children preceding it. The smallest possible offset is 0 and the largest is W−w. Both occur. The positions allocated to this physical child under **every** sibling order therefore form exactly the integer interval

$$
W-w \le j < w.
$$

The interval is nonempty precisely when the child has more than half the total width. This follows from the stock canonical allocation. The stock disjoint transport is the operation that realizes it on the physical tree. The proof predicts the receiving subtree at this call's exit. It makes a distinct prediction from identifying the first peer to gain the label, the exact receiving leaf, or a state after an enclosing call returns.

## Switching the destination with fixed source and root holdings

The central node has three disjoint children. Source S holds 0. Fork A holds {1,2,3} and fork B holds {4,5,6}. Both forks have three leaves. In the wide fork the leaves hold the three different labels singly, requiring three labels to cover them. In the narrow fork all three hold its first label, requiring one. The source width is one. Thus W=5, and the middle position j=2 belongs to the width-three fork under all six sibling orders. Swapping which leaves have distinct holdings changes the destination even though all three child roots and the entire topology agree. The receiving fork initially lacks 0 entirely.

Three enclosing ternary parents give priority successively to 0, 1 and 4. Each parent has one singleton selector, the nested subtree containing its label, and a disjoint spectator. Only one pair overlaps, in exactly one label. The historical ternary rule moves that label to the front. The resulting local palette begins [4,1,0] for any order of the original labels or those outer siblings. The original kernel then determines where 0 is written and stores it in one of the wide fork's leaves.

| Width-three fork | First peer to gain 0 | Runs | Fork and one leaf holding 0 at central exit |
|---|---|---:|---|
| A | A | 3,456 | A |
| A | B | 1,728 | A |
| B | B | 5,184 | B |

The 10,368 runs exhaust the six central child traversals, both forks' six leaf orders independently, and all 24 orders of the remaining local palette for both preparations. Six complete enclosing calls additionally reproduce their predicted local trajectories frame for frame. Some executions add the label at the receiver before clearing it at the source. The endpoint proof alone establishes no release-before-reception requirement.

## Independent selection of payload and destination

Give the common source both 0 and 7. Five enclosing unique overlaps set the local prefix [4,1,x,2,5], with x chosen by a singleton holding either 0 or 7. These are prepared initial incidences and all child visits and movements occur within the original recursion. The physical source, both receiver roots and the tree shape agree between all four arms. The width-one source keeps x in its initial local compression. At central completion x belongs to the wide fork and exactly one of its leaves. The other source label is absent everywhere below the central root.

All four choices (x=0 or 7, A or B wide) were verified under all 1,296 local orders per choice. Eight complete enclosing runs, including reversed initial palette and enclosing sibling orders, reproduced the entire predicted central subpath. This gives operationally distinguishable writes at the two possible receivers. Their individual leaf addresses can still depend on traversal. Enclosing role transport can move or clear the distinction later. In two one-payload reference runs label 0 ends the enclosing call back at S. Initial tree construction, normalizer invocation, and the historical packing and priority rules remain inputs.

## Why the preceding four-child release has a different result

With four nonempty upper branches and hitting number three, any label is absent from at least two initial branches. Otherwise it and a label from the remaining branch form a cover of size at most two. The complement planner preserves the first initial absence of a label during cleanup. Any initial nonholder can be placed first. The first preferred label belongs to the first branch in the stock canonical target: relabeling a first-row member to position zero would otherwise improve its lexicographic key. Therefore a candidate placed first must subsequently acquire that label in the complement transfer, provided the normalization succeeds. The first transfer of that preferred label starts with the initial missing owner; any capacity detour preceding it moves a different label. This precludes a universal physical first recipient in this kernel when all candidate-first orders are admitted.

In a new four-branch control one candidate is a width-two binary fork and the others are leaves. Over 24 orders, the preferred transfer reached A eight times, B six times, C six times, and was already at its missing-owner goal four times. The positive width result uses the original disjoint transport at a different node. It leaves the preceding complement transfer's order dependence intact.

[Runnable checker](width_selected_destination.py) · [Paths and results](width_selected_destination_results.json) · [Previous parent-selected release](PARENT_SELECTED_RELEASE.md) · [Historical producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

From the repository root run with assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/width_selected_destination.py ResearchHistory/UQCF-GEM/demos
```
