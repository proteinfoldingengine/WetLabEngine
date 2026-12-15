# A remote deletion switches on a relay by changing where the program writes 0

The previous [matched relay](RELAY_DECISION.md) started with its routing label at an outer selector leaf. In this construction the active routing label 0 starts only at the root. The original v16.53 program writes it into the tree, then reads the resulting overlap to decide whether a distant cell K begins exchanging labels. No input leaf holds 0. In matched runs K has the same starting state, undergoes the same sequence of physical edits, and reaches the same holdings before that decision.

## One cut and a same-leaf control

A leaf of a different branch N starts with labels {5,9}. The two other leaves of N hold {5} and {6}. Removing 5 at the first leaf raises the minimum number of labels needed to meet all three leaf holdings from two to three. Removing 9 instead leaves the minimum at two. Both are legal original v16.26 deletions. The original atomic verifier accepts both, and the global height increment is zero in both. The v16.53 run starts from the corresponding preparation, with its measured rank profile.

Let a be the cargo, tested at 1, 2 and 3. K contains four sites in traversal order A, B, C and D. In the deeper version each site also has two leaves. The following holdings are measured just before the second visit to K.

| Preparation | Holdings shared by K and N | First label in K's local ordering | Exchanges during K's second visit, for cargo 3 |
|---|---|---:|---|
| Keep {5,9} | {a} | a | None |
| Remove 9, leaving {5} | {a} | a | None |
| Remove 5, leaving {9} | {0,a} | 0 | A sends 3 to B, B sends it to C, and C sends it to D |

At the end of each active handoff the receiving site and both its leaves hold the cargo exclusively in the deeper construction. The three arms agree again on K's complete holdings at the global endpoint. The difference concerns actual intermediate traffic. A comparison of final states alone would miss it.

## How a write becomes a routing decision

1. K, N and a third branch T descend from J. J initially holds the cargo and labels 5 through 9. Its outer parent holds labels 0 through 9. An initial recursive pass puts J's five retained roles into compact form. The measured width of N is two in the base and control arms and three after deleting 5. J has width five in every arm. For its first three children of widths (4,2,3) or (4,3,3), the stock rank-two allocation gives N positional roles {4,0} or {4,0,1}, respectively, in zero-based coordinates.
2. Before the enclosing routine clears the old roles, J's five compact positions carry [a,5,6,7,8]. Its outer rank-one four-child pass expands and contracts the upper supports. When removing 5 from J it executes the same replacement of 5 by 0 in the proper descendants of J in every arm. Both K and N hold positional role 0 (cargo a). Both K and N hold positional role 1 (then label 5) only in the active arm. The existing writer therefore puts 0 at K in every arm and at N only in the active arm. The remaining clearances replace 6,7,8 with the remaining three low labels in increasing order.
3. On J's second visit, the incoming ordered palette is [0,1,2,3,4] in every arm. Its original ternary rule reads the overlap of K and N, the first pair in its traversal. It binds the first shared label and puts it first in K's palette. This selects a in the quiet arms and 0 in the active arm. The single retained incidence “N holds 0” now predicts whether the relay occurs for this family.
4. At that instant K's physical sites hold a, followed by the other three labels from 0 through 3 in increasing order. Putting a first gives exactly those holdings as the target. Putting 0 first gives the target [0,1,2,3]. The stock disjoint-exchange rule then passes a along the first a edges in the ordered list of sites. Each next site already holds the unique label due at the current one. This accounts for one, two or three consecutive peer exchanges without a supplied transfer list.

For cargo 3 with the four binary forks in reference order, K has undergone the same 56 physical edits before its second visit in all three arms. Its four fork roots then hold [3,0,1,2]. The active visit starts after global edit 163 and makes 36 primitive edits in the three handoffs. The uncut and alternate-cut visits start after global edits 159 and 158 and make zero edits inside that visit. Later enclosing operations can still edit K in the quiet arms.

## Checks and scope

The panel used both bare sites and binary forks, all 24 orders of the four physical sites in K, each cargo, and all three preparations. All 432 complete paths passed the independent historical verifier. All 144 active runs relayed the cargo, with 48 each at lengths one, two and three. The 144 uncut runs and 144 alternate-deletion controls had no peer exchanges during that visit. In each matched triple, projection onto K gave the same sequence of physical edits up to the decision. Separate restarts gave the very same encoded K state each of the two effective orders and reproduced the quiet or active local trajectory frame for frame. The earlier reference ordering of J's children is fixed throughout the panel. Changing K's traversal changes the physical addresses along the route.

The active source deletion is an experimentally selected preparation change. The verifier measures its rank profile and passes that profile to the normalizer. The model then generates the intervening write, reads the new overlap, and executes the entire relay in one invocation. This establishes onset inside a running computation. The mechanism that selects the original cut, starts normalization, or generates the ordered tree remains open. The new inputs test historical code and do not establish that this sequence occurred in the original campaign.

[Reproduction script](remote_relay_onset.py) · [Source receipts, reference traces and results for all 432 runs](remote_relay_onset_results.json) · [Original producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

From the repository root, run with assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/remote_relay_onset.py ResearchHistory/UQCF-GEM/demos
```
