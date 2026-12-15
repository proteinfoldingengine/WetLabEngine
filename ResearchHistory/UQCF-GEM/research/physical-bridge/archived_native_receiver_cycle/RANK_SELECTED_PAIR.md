# One native incidence gain changes what two peers write into a receiver

The [earlier selector comparison](PRUNED_PAIR_SELECTORS.md) left a choice between eligible overlapping branches. Here a measured rank determines whether the original v16.53 normalizer gives label 10 to the root of cell K. Calling the normalizer once suffices to produce this edit and the downstream exchanges. At entry to K, the two histories differ by precisely that one incidence. At completion of K, W's own subforks distinguish whether the gain occurred. The pair that makes the distinction contains 4 from S and 9 from L. The auxiliary 10 can remain outside W throughout the operation.

## The causal comparison

The parent J has three children. K initially holds 0 through 9, A holds {0,10}, and B holds either {10} or {0,10}. J's palette contains 0 through 10. The entire starting cell K, including S, L and W, agrees across the two arms. The checker independently measures the cover ranks of the input and passes them with the tree and palette into the historical normalizer. The code uses the smallest number of labels that meet all three child holdings as J's rank.

| Starting B | Rank at J | Original operation before entry to K | W at the end of K |
|---|---:|---|---|
| {10} | 2 | No change anywhere in K | Every child fork contains a label that W initially held |
| {0,10} | 1 | Add 10 at K's root | Exactly one child fork holds two labels new to W, 4 and 9, one in each leaf |

In the first arm K and B are disjoint. The pair chooser can pick K with A, sharing only 0, or A with B, sharing only 10. The former puts the already leading 0 first in K. The latter leaves K's label order alone. Both give the same computation inside K. In the second arm 0 meets all three holdings. The rank-one rule expands the children to their parent's palette. K alone lacks 10 among J's three children. This determines the destination of that gain from the input, across all child traversals. Other additions to A or B can occur in the same expansion.

The checker records the actual recursive input, the primitive gain in the enclosing path, and W's two leaf values. It independently restarts the archived cell on that input and matches its entire path to the enclosing trajectory. The two entering states are identical when the new root-only column for 10 is removed. The relative order of their ten common labels and all ranks inside K agree. This is the point where the preceding timing ambiguity is resolved. Removing the new root column and restricting the entering palette reproduces the quiet cell input. Running the original cell on it reproduces the quiet trajectory. The incoming write changes exactly the input the cell uses.

## Why the receiver distinguishes the histories

K has three disjoint branches of widths 6, 2 and 2. W initially holds {0,1,2,3,6,8}, S holds {4,7}, and L holds {5,9}. The source forks and W's three binary forks are prepared as in the [paired record](PAIRED_RECEIVER_RECORD.md). Fixed enclosing singleton overlaps give the following ordered pairs of slots in the stock disjoint transport. The numbering names the same physical labels in every run.

| K entry | Slots 0–1 | Slots 2–3 | Slots 4–5 | Slots 6–7 | Slots 8–9 |
|---|---|---|---|---|---|
| Ten labels | 0,1 | 2,9 | 4,6 | 5,8 | 7,3 |
| After the gain of 10 | 0,1 | 2,10 | 9,4 | 6,5 | 8,7 |

The entering order with the gain ends in 3 at position 10, outside the ten allocated slots. The six consecutive slots of W begin at 0, 2 or 4. Its three forks each take two consecutive slots. Positions 4 and 5 always land together in W. In the first row every slot pair intersects W's initial holding. In the second exactly one pair is disjoint from it. Comparing W's prior holding with its present three forks therefore reads one bit using only membership, independently of the starting palette permutation or physical identities of the three child forks. The enclosing hierarchy enforces the stated local priority. The local comparison is an analytical readout.

In every active central traversal the original worker's first physical exchange carrying 4 is S to W and its first carrying 9 is L to W. The checker pairs the actual replacements in each swap, inspects the primitive gains, and excludes standalone replacement of either selected label in the central transport. This is important because K has a spare role after it receives 10. Other roles can be removed or introduced individually. The six central visit orders exhaust the upper slot patterns. Reordering the source and receiver leaves affects where a role is held lower in the tree.

When W is visited last, label 10 is introduced into the second narrow branch at slot 3. The sorting loop fixes it there. Later swaps internal to W use a pivot in the first narrow branch. Label 10 never enters W during that cell call. In the S,L,W example the gain at K is edit 10 of the enclosing run. At central completion, frame 339, W's three physical forks hold {4,9}, {5,6} and {7,8}. The quiet run reaches central completion at frame 245. The comparison uses the operation's return in each run.

## Two deletions from exactly the same source state

Start with B holding {0,10}. Either of its two labels can be removed in one historical v16.26 same-union atomic deletion. These are alternatives from the very same full tree, at the same source B. Each leaves B with exactly one label. The checker verifies both original atomic receipts and passes the actual resulting holdings into v16.53.

| Deletion at B | B afterward | Endogenous input change at K | Fork with two labels new to W |
|---|---|---|---|
| Remove 0 | {10} | None | None |
| Remove 10 | {0} | K gains 10 | {4,9} |

Both atomic receipts have zero change in the global maximum rank. Removing 0 sets the v16.26 local trigger to true. Removing 10 leaves it false. The downstream pair appears in the latter arm. All twelve subsequent full calls, six presentations in each arm, reproduce this distinction. The full receipts for the reference presentation are included in the evidence. The receiver readout identifies which of these two tested deletions occurred, conditional on that common starting state and the local completion boundary. The historical normalizer reads the post-deletion holdings. The checker supplies the handoff from the atomic producer. The stock dynamics do not deposit the serialized atomic receipt in W.

## Controls on the mechanism

**Identical counts at J.** In another construction A holds {0,10}. B is {1,10} or {0,11}, and J retains all twelve labels in both. The child sizes are (10,2,2) in both states. All three pairwise intersection sizes are one in both. The quiet state has no three-way overlap and the active state has the common label 0. The child unions have sizes 11 and 12 respectively. In the active arm the stock expansion adds both 10 and 11 to K. Direct matched replays give the same four-way result in all six presentations. Adding 10 turns the joint record on. Adding 11 alone leaves it off. Adding or removing 11 at fixed 10 preserves every physical edit inside K. Equal input cardinalities or the number of root additions alone do not determine this record.

**Removing the enclosing priority structure.** Calling the bare three-child J on the same holdings preserves the conditional gain at K under ascending, descending and prepared palettes. Its downstream pairing changes with the convention. For example, in S,L,W order the ascending palette gives {4,5} in both arms and the descending palette gives no all-new pair in either. The specific pair record uses the supplied enclosing structure. The upstream gain and its destination survive removing it.

**Readout boundary.** In all six quiet runs the specific pair {4,9}, stored in distinct singleton leaves of one fork, occurs later in the full execution. It is absent over the quiet central call. In the active runs it appears within that call. W's complete final subtree agrees between the two arms of each matched presentation in the main on/off experiment. A reader that samples an arbitrary later occurrence or only the final state cannot use this comparison to identify the event.

## Selecting two components independently

In a further 73-site construction both previous ambiguous markers and all four potential physical payloads remain fixed. Two additional ternary branches each have a nested child containing the candidate payload b and the auxiliary 10, a peer holding {b,10}, and a spectator holding a private label with or without 10. Here b is 7 on the left and 9 on the right. When the spectator holds 10, the three-way overlap selects the rank-one rule, which preserves the relative priority of payloads. When the spectator lacks 10, the only overlapping pair is the nested child and the peer. The enclosing priority puts b before 10, so the original rank-two rule promotes b. Changing only the two spectator incidences of the same auxiliary label selects {4,5}, {7,5}, {4,9} or {7,9}. Traversal no longer chooses between the two components. This mechanism uses fixed candidate holdings, an ordered arrangement of enclosing overlaps, the computed rank profile and an outer invocation.

## Reproduction

The main panel contains 48 verified full calls across three constructions and six presentations. These include all six central branch orders, varying source and receiver leaf orders, enclosing sibling orders and global palettes. One construction switches between two different delivered pairs. The on/off construction above also distinguishes the histories under common relabeling by the existence of an all-new pair. The control panel adds 12 full equal-count calls, 36 bare calls and 24 local root interventions. The same-source receipt panel adds 12 full calls, including a quiet arm repeated from the main panel. These are deterministic counterfactuals and order tests. The work does not derive the initial tree, manufacture the fixed enclosing overlaps, or measure a physical fractal or spacetime quantity.

[Main checker](rank_selected_pair.py) · [Control checker](rank_pair_controls.py) · [Source receipt replay](rank_pair_receipts.py) · [Evidence with two central paths and two full source receipts](rank_selected_pair_results.json.gz) · [Historical normalizer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

From the repository root, run with assertions enabled. The final argument is the presentation index from 0 through 5. Each command emits the matching JSON entry for that presentation.

```sh
dir=ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle
demos=ResearchHistory/UQCF-GEM/demos
python "$dir/rank_selected_pair.py" "$demos" 0
python "$dir/rank_pair_controls.py" "$demos" 0
python "$dir/rank_pair_receipts.py" "$demos" 0
```
