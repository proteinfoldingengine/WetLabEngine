# A receiver's two child branches distinguish either incoming loss

The previous construction left an ambiguity at P1. In the 25-site example a drop in P1's own count from 16 to 15 identified one source cut. Seeing 16 could mean the other cut had occurred or the first cut had yet to reach P1. The same preparation already has a two-sided record in its adjacent branches. At the moment a loss reaches P2, the two branches disagree on **14 labels** for a loss of 0 and **12 labels** for a loss of 1. They disagreed on **13 labels** up to that point. P1 itself still holds 16 labels in both cases at that moment. [Original construction](FORCED_WITHDRAWAL.md) · [Replay](two_sided_receiver.py) · [Exact output](two_sided_receiver_expected.json)

## What is observed

The prior is the unchanged anchored family of depth d ≥ 2. The initial rows and the inherited child bound determine its tree. P1 is the root's only internal child. Exactly two of P1's four children have children of their own. Call the holdings of those two sites A and B. Their symmetric difference counts labels held by exactly one of the two. This readout is invariant under renaming every label and interchanging the two branches. All admissible trees for each tested complete state agree on the two internal children. It needs access to their holdings, in addition to the structural information identifying which sites are internal. P1's own stored row and the software's returned receipt are separate observables.

| Depth | Sites | Initial disagreement | After loss of 0 reaches P2 | After loss of 1 reaches P2 | P1's own count at either arrival |
|---:|---:|---:|---:|---:|---:|
| 2 | 17 | 7 | 8 | 6 | 10 |
| 3 | 21 | 10 | 11 | 9 | 13 |
| 4 | 25 | 13 | 14 | 12 | 16 |

**Reason for the sign.** H holds 0 and three private labels. P2 initially holds both signal labels and the 3(d−1) private labels below it. Their only shared label is 0. Thus the initial disagreement is 3d+1. Removing a shared member from P2 moves it from both branches to just H, increasing disagreement by one. Removing a member present only in P2 moves it from one branch to neither, decreasing disagreement by one. Until P2's withdrawal the branches have their original rows. Afterward they retain those two rows throughout every remaining completed move in this experiment. The terminal time is unnecessary for decoding either sign. Reaching the changed reading is conditional on the required withdrawals actually being taken.

This is an elementary set identity. The constructive point is that the inherited moves deliver precisely the two changes to the same structurally identified pair. The earlier preparation and the old rules suffice. The analysis introduces the symmetric-difference readout. It does not implement a read or a new memory field inside P1. If only one site's anonymous row is observable, every cardinality between its initial count and its lowest reachable count occurs along some path of single withdrawals. Those intervals from a common prior are nested. The smaller interval has no count exclusive to its arm. On these withdrawal paths a single row changes by nested deletions, so its local history without repetitions also has no further anonymous distinction at a common count. Both arms must be readable even on histories with zero exchanges if a guarantee is to hold under the joint rule. In this sense there is an exact observation boundary at P1: its own anonymous holdings are insufficient, and two sets one edge away suffice.

## Adding reversible exchanges

Consider the exchange-and-loss rule also used in the parallel intrinsic-exchange experiments. Fix an admissible tree throughout a history. Offer every legal v16.26 withdrawal and every effective v16.54 exchange of two whole rows. Accept an exchange when each primitive addition and deletion respects containment, nonempty rows, and the full root. A completed exchange is one move. Choosing this set of operations and the completion convention are assumptions. [Original withdrawal worker](../../../demos/v16.26-consistency-increment-law/engine.py) · [Original exchange worker](../../../demos/v16.54-parent-support-connectivity/model.py)

In this family, all effective exchanges at a reachable move boundary exchange two sibling leaves. Every such exchange is admitted. In particular they can move the initial two-label source row to another physical tip before its first withdrawal. Once the cut is taken, they cannot change either of the two observed branches, even transiently inside a complete exchange. After collapsing sibling permutations the two irreversible paths are exactly the earlier withdrawal paths. Cycles of exchanges can postpone a withdrawal indefinitely.

**Proof.** First consider a state on the original withdrawal paths. Exchanging unequal comparable rows violates containment at the endpoint. No internal row can exchange with a leaf because its children still require at least three distinct supported labels and every leaf holds at most two. The only incomparable internal rows are H and rows in the deeper trunk. The private labels required by their respective children rule out exchanging them. For an exchange between two leaves with different parents, pull the fixed parent map back by the transposition of those leaves. Admissibility of the exchanged endpoint would give another compatible parent map for the original holdings. The parent construction proves the only such alternative exchanges the parents of two *equal* singleton rows at T and W. Consequently a cross-parent exchange of unequal leaf rows is impossible. Conversely, the common parent of two sibling leaves contains both holdings. Every primitive frame of their exchange is valid. These swaps permute leaf holdings within sibling groups. Conjugating the withdrawal rule by such permutations gives exactly the same irreversible continuations with renamed tip sites. This proves the claim at every reachable boundary by induction. The argument uses the four-child bound when inferring compatible trees.

The stock replay tests every site and label and every pair of sites at each representative withdrawal stage, on every compatible tree, at depths 2, 3 and 4. It verifies all successful withdrawal receipts and examines every frame of each admitted exchange. Reversing the nonroot site presentation and all label indices gives the same table.

A second computation at depth two enumerates **41,472 distinct named states**, **663,552 directed exchange edges**, and **34,560 directed withdrawal edges** on the uniquely determined initial tree. Six stages each have 6,912 different arrangements of leaves. The exact exchange test used by this second calculation follows from the worker's additions-before-deletions order. For two incomparable sites each parent must admit the incoming row and the incoming row must contain every unchanged child holding. These conditions are necessary at the endpoint and sufficient throughout the worker path. The enumeration tests this independently of the stock producer and checks each admitted endpoint against the corresponding stage. The larger depths use the general argument and a representative from each stage.

## Counterexamples if an exchange may be interrupted

A completed-exchange boundary is scientifically consequential. Change the rule to permit a proper prefix of an exchange followed by withdrawals with no obligation to finish that exchange. The 17-site prior now gives **both apparent messages while T still holds {0,1}**.

| First incomplete exchange | Subsequent loss | P1 branch disagreement | Source holding |
|---|---|---:|---|
| Two private leaves below P2 | Withdraw the original private label of the leaf that just acquired its sibling's label. Withdraw that now-unsupported private label at P2. | 6 | {0,1} |
| The 0 leaf W and a private leaf under H | W first acquires the private label. Withdraw 0 from W and then H. | 8 | {0,1} |

Both prefixes belong to otherwise valid stock exchanges. Each subsequent loss passes the unchanged atomic verifier on the original fixed tree. The code repeats both controls at all three depths. Each control also preserves the historical global cover height of four at the observed prefix and all subsequent withdrawals. At the arrival event under P1 the returned local cover fields agree between each false and genuine message: rank 3 to 4 with a true trigger for the increasing sign, and rank 3 to 3 with a false trigger for the decreasing sign. Those fields alone do not recover provenance. Observing the correct sign identifies the source choice under the completed-move semantics. Under this wider transition rule the same sign alone cannot establish the source of the loss.

The decreasing-sign counterexample is stronger. The private label removed below P2 and the genuine signal label 1 have identical initial membership across P1 and its four immediate children. Exchange those two label names throughout the *observation*. For the genuine cut and for the control, the entire row-by-row history of that five-site neighborhood is identical after consecutive repetitions are removed, including P1's final write. There are three locally distinct frames in both histories. Yet T ends with {0} in the genuine path and still holds {0,1} throughout the control. This gives an obstruction for any reader using just that neighborhood's relabeling-invariant history, without a clock or outside reference. The positive-sign control establishes a collision for the scalar readout alone.

## Reproduction and status

This is an exploratory continuation of commit 32531ea84453b0468abc6bb74a30cde0b63aba8b. Independent scientific review is pending. The present results do not establish a native obligation to start a cut, finish an exchange, continue withdrawing, or grant P1 access to its neighboring rows.

```sh
python -B two_sided_receiver.py > two_sided_replay.json
cmp two_sided_replay.json two_sided_receiver_expected.json
```
