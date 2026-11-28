# One received label, three possible continuations

In three new preparations for the original v16.53 program, fork A sends label 1 to fork B. The first 12 primitive edits agree at every physical site. B and its two leaves finish the first handoff holding only 1. One outer selector leaf is the sole difference anywhere in the tree throughout those 12 edits. Depending on that leaf, B keeps 1 for the remainder of its cell's call, sends it to C, or sends it to D. The normalizer receives no instructions for the individual exchanges. This resolves which pieces of state determine a second interaction in this family.

| Outer selector | Physical holdings at A, B, C, D after edit 12 | B's next exchange | Local result |
|---:|---|---|---|
| 1 | 0, 1, 2, 3 | None | The cell finishes at edit 12. |
| 2 | 0, 1, 2, 3 | B sends 1 to C and acquires 2 | C and both its leaves hold 1 at edit 24. |
| 3 | 0, 1, 2, 3 | B sends 1 to D and acquires 3 | D and both its leaves hold 1 at edit 24. A subsequent exchange moves 1 again. |

This extends the [earlier original-campaign relay](PEER_EXCHANGE.md), where a recipient became a sender. Here the entire receiving cell, its first exchange, and the physical record it produces can be held fixed while the next exchange takes three different courses.

## Where the decision comes from

The outer root J holds labels 0 through 5. Its three children are S (the selector holding t), H (holding 0 through 4), and U (holding 5). H has three children P (holding 0), K (holding 0 through 3), and T (holding 4). K has four binary forks A through D of width one. Each fork and both its leaves hold the same singleton. All physical inputs below S's parent are held fixed between the three selector arms except S itself.

Both ternary roots have rank two. At J the unique overlap binds t. At H the unique overlap binds 0. The historical ordering rule puts 0 first in K's palette and preserves t as the next label. The four disjoint forks in K have rank four. Their assigned roles follow that palette in fork order. The checker observes the actual recursive arguments, the original peer-exchange worker and its individual edits.

Initially B holds 0 and A holds a nonzero label a. The remaining two nonzero labels occur once each at C and D. To fill A's first role, the stock program exchanges A's label with B's. B and its leaves now hold a, while B's assigned role is t.

* If a equals t, B is already correct. Later swaps among the remaining forks cannot recruit B because each desired label has one holder.
* If a differs from t, B is the next mismatched fork in the inherited order. Its peer is the unique fork holding t. B releases a, acquires t, and the peer and both its leaves acquire a.

This separates three causal comparisons. With the received label and all physical cell holdings fixed, changing t changes the continuation. With t fixed, varying the received label and the complementary peer holdings gives both keeping and forwarding. With both a and t fixed and unequal, interchanging only the initial holdings of C and D interchanges the receiving peer. The program consults its enclosing role table and order to execute the exchanges. The formulas above recover the decisions from the effective role and the holdings at the handoff.

## Verification and scope

The checker covers all six permutations of the three nonzero labels at A, C and D, all three selector labels, and all six orders of H's children. Across 108 complete verified paths, B kept the label 36 times, forwarded it to C 36 times, and forwarded it to D 36 times. Each group of three matched runs has exactly the same first 13 physical states after masking the outer selector site, including the initial state. For each inner call the independent historical verifier also checked the entire cell path and a restart at the receipt boundary. A second restart used the same physical label encoding, varied only the effective palette order for each matched group, and reproduced every subsequent cell frame.

A prediction based only on B's acquired label, its leaves, or even the whole physical cell history through the receipt must give the same answer in these three runs. Exact prediction needs enough additional context to distinguish three alternatives. Here t is sufficient given the cell holdings and the ordered rule. The full enclosing state contains t before the exchange, so there is a constructive route from a single outer distinction to a specified local peer. The original invocation, the ordered topology and the normalization law are supplied. Autonomous initiation by the receiving fork remains open. All claims concern the new preparations and these aligned cell boundaries.

[Replay checker](relay_decision.py) · [Matched physical traces and all 108 outcomes](relay_decision_results.json) · [Earlier downstream read](RECEIVER_ADDRESS_READ.md)

Run from the repository root with assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/relay_decision.py ResearchHistory/UQCF-GEM/demos
```
