# One outer choice produces locally stored exchanges across a binary tree

A new pair of inputs to the original v16.53 normalizer differs at one outer leaf. The same two labels, 4 and 5, enter every receiving cell in both runs. The outer leaf's label determines which one each cell releases, sends to a peer, and writes into both leaves of that peer. In the largest replay all 64 receiving leaves hold the selected label exclusively throughout the same 374 consecutive states of the whole tree. Later operations erase the distinction.

## The matched pair and its control

The outer ternary root has a singleton selector S, a binary subtree M holding labels 0 through 5, and a spectator holding only 6. The selector holds either 4 or 5. The unique overlap at this rank-two root is between S and M, and consists exactly of the selector label. M is the root of a complete binary tree of depth d. Below M every binary node and every terminal cell initially holds only labels 0 through 3. Each cell has four forks A, B, C, F holding {0}, {1}, {1,2}, {3}, respectively. Every fork has two leaves, each holding the smallest label of that fork. In particular both alternatives are initially absent everywhere within every receiving cell. A control sets S to 0 while keeping the entire receiving tree and the offer at M fixed.

Each trajectory uses one stock top-level invocation. The program reads ranks measured from the input. No lists of handoffs, destinations, preferred labels, writes or inner invocations are passed to it. The ordered tree, palette convention, starting incidences and invocation are supplied. The instruments record actual recursive inputs, physical edits, guarded transfer calls and endpoints. They do not edit any state or plan. The stock independent verifier checks both the complete trajectories and the extracted cell trajectories. The checker also matches every observed cell edit to the original whole-tree path.

## Why the selected label reaches every cell

Write x for the selected label and y for the other offered label. The historical ternary rule puts x first in M's local palette because M is a member of the unique overlapping pair and has width three, below the outer palette size seven. At a binary rank-one node the stock rule expands both children to its entire palette, visits both, and passes its relative label order into each call. Both children initially share the base labels. Once expanded they share x, including while an already visited child is compacted to its first three labels. Each new level thus presents the same six labels, x first, to both children. Induction gives one visit to each of the 2^d terminal cells, each with both x and y newly present at its root and absent throughout its proper descendants. This is a statement about the recursion on the specified family of finite ordered trees.

Inside a cell the original four-way rank-three planner uses complements. For each label it keeps one initial mark at the first fork missing the label. Both x and y get their initial mark at the first fork. The canonical width-one target repeats x at forks one and two, so its first missing site is fork three. All other labels have their target mark at fork one. Cleanup places x at the second, third and fourth forks in that order. The planner then moves the x mark to fork three, producing a physical release there followed by an acquisition at fork one. Fork three initially owns neither offered mark, so its load at this moment is at most k−2, below capacity k−1. The stock planner can take the direct move. Both offered marks now agree with their goals, and subsequent transfers and capacity detours only move marks away from incorrect sites. Thus exactly one guarded transfer carries x and none carries y in each cell. Each receiving fork finishes with the singleton {x}. Its two leaves are nonempty, and the stock writer puts x in both. In the control both offered labels already have their target marks after cleanup, and neither undergoes a guarded transfer.

The three direct-fork gains also predict the physical route *before the release*. The second fork to acquire x will release it. The unique fork absent from those three gains will receive it. This inference uses the ordered history of physical edits. Changing the supplied sibling order can change both named endpoints.

In reference order A, B, C, F, the first direct-fork gain changes B from {1} to {1,x}. The rank remains three. Before the gain the singleton B shares 1 with C. Afterward every singleton is private. By the [previous minimum-transfer criterion](COMPULSORY_EXCHANGE.md), this changes the minimum number of guarded transfers over all fresh branch and palette orders from zero to one. Here each reference cell crosses that threshold inside the same enclosing invocation.

## Simultaneous receiver memory

In the 30-node reference pair, the first cell's root gains the two candidates at edits 1 and 2. Forks B, C and F gain the chosen label at edits 9, 13 and 17. C releases it at edit 22 and A receives it at 23. A's leaves acquire it at edits 24 and 25. The corresponding five-depth results follow. Frame zero is the initial state. Each subsequent frame follows one primitive edit. The windows include both endpoints and demand that each receiving leaf hold exactly the chosen singleton.

| Binary depth | Cells | Tree nodes | Edits per reference run | Whole-tree frames with exclusive records at all receiving leaves, identical window in both arms |
|---:|---:|---:|---:|---|
| 1 | 2 | 30 | 221 | 81–138 |
| 2 | 4 | 58 | 455 | 200–281 |
| 3 | 8 | 114 | 923 | 441–566 |
| 4 | 16 | 226 | 1,859 | 926–1,135 |
| 5 | 32 | 450 | 3,731 | 1,899–2,272 |

The depth-one order panel used all 24 physical fork permutations, two joint settings of outer order, binary and leaf order, and palette direction, and all three selector values. In its 144 runs, all 192 selected cells transferred exactly the selected candidate and both receiving leaves recorded it. All 96 control cells received both candidates at their roots and transferred neither candidate. Across selected cells, 48 first gains raised the order-free minimum from zero to one with rank three on both sides. Two further depth-three replays mixed eight local fork orders in the same tree and reversed global presentation. All 16 selected cell transfers agreed with the predicted physical routes.

The global endpoint in each reference arm puts 0 at every measured receiving leaf. In the two mixed-order runs these leaves end at 6. The common interval in the reference pair shows that inspecting any receiving leaf there distinguishes the two preparations without a source log or knowledge of previous edits. The experimenter selected the readout interval. The demonstrated record is a source distinction carried by a label. The construction still requires an ordered topology and an initial invocation. No autonomous onset, generation of the branching geometry, or serialization of the historical receipt is established.

[Executable checker](recursive_exchange.py) · [Machine-readable cell records and retention windows](recursive_exchange_results.json) · [Prior enclosing release](PARENT_SELECTED_RELEASE.md) · [Original producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

Run from the repository root with assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/recursive_exchange.py ResearchHistory/UQCF-GEM/demos
```
