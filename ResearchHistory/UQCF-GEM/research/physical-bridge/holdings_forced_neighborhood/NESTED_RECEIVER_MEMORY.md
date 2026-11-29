# A source loss leaves one bit in the parent's own holdings

A 14-site construction distinguishes two outcomes of an archived local withdrawal. At the end of the next successful call the parent itself carries the distinction. Count its labels: one if the source withdrawal left its local cover unchanged, two if the withdrawal raised it. This readout persists after every subsequent completed admissible call, even if sibling and label orders change. The decoder reads one site and uses no receipt, external counter, or comparison with the log.

The tree and its initial holdings were constructed for this test. The three workers and the nested-path bound come from the archive. The scope and predicted role of the three extra forks were [committed before the replay](NESTED_RECEIVER_MEMORY_SCOPE.md). The two-call classification from the common uncut input, the collisions with fewer forks, and the alternative-tree check below are further results. This is an exploratory construction awaiting independent review. [Previous single-star erasure result](FIRST_CALL_AND_SOURCE_MEMORY.md)

## Common initial state and allowed operations

The root has four children. One child, $P$, has three tips $S,W,V$. Each of the other three children has two tips holding opposite singleton labels. The root and every internal site hold both labels. At the active branch, $S$ holds both labels and $W,V$ each hold only 0. All three forks and their labels are prepared. The only change between the two withdrawal experiments is which label is removed at $S$.

At each call boundary we permit any successful v16.26 single withdrawal, a completed v16.53 normalization to the freshly measured profile, or a v16.54 M4 clone on either ordered pair of distinct labels. M4 uses unit row-width floors, includes the root row, and must pass both the stock flat record checker and the archived nested-path checker on this tree. The latter allows the sum of local cover deviations from entry to reach one, including at the endpoint. The flat M4 interface alone does not enforce this check. No exact-return-rank restriction was added. Normalize and clone may make elementary edits between call boundaries. Empty requests, interruptions, and uncalled operations cannot advance the call count. [Atomic loss](../../../demos/v16.26-consistency-increment-law/engine.py) · [Normalizer](../../../demos/v16.53-four-child-boundary/producer.py) · [M4](../../../demos/v16.54-parent-support-connectivity/mechanisms.py) · [Nested verifier](../../../demos/v16.54-parent-support-connectivity/verifier.py)

## The first two calls from a single input

These are all admissible first choices from the common state, with $S,W,V$ in that order and palette 0 first.

| First successful call | $S$ after first return | Labels at $P$ after first return | Count at $P$ after **any** successful second call | $W$ after second call |
|---|---|---|---:|---|
| Normalize | {0} | {0} | 1 | {0} |
| Withdraw 1 at $S$ | {0} | {0,1} | 1 | {0} |
| Withdraw 0 at $S$ | {1} | {0,1} | 2 | {1} |

Every successful first call removes one label from $S$. The intersection of the sites whose holdings change at first return consists of $S$ alone. For an atomic call, no other site can be addressed successfully. All singleton tips must stay nonempty. Every label at every nonroot internal site has a supporting child in that same view. For normalization, a canonical tip is a singleton in every presentation. Both clone directions are excluded by the three other forks, as proved below. The source site is therefore forced given this tree and the initial holdings. The two possible withdrawals remain genuinely admissible.

The two raw withdrawals leave $P$ with precisely the same holdings at first return. Two completed calls are both sufficient and necessary in the worst case for the parent alone to read the distinction. In the arm that removes 1 from $S$, the second call can either normalize or withdraw the now-unsupported 1 at $P$. Both give it one label. In the arm that removes 0 from $S$, the parent cover has risen from one to two. Nothing can be withdrawn, and normalization leaves $P$ holding both labels. The global maximum cover remains two in both arms and both source receipts report zero change in that maximum.

## Where the distinction goes

In the fixed presentation, start a fresh normalization immediately after either source withdrawal. **After exactly one elementary edit both executions have returned to the same complete uncut holdings at all 14 sites.** This includes the source and every possible receiver. The next elementary edit differs: the low-rank execution adds 1 at $W$, and the high-rank execution removes 1 at $S$. Completing those same calls leaves $S$ holding only 0 in both. The parent now holds one or two labels and the sibling $W$ holds 0 or 1, respectively.

The normalizer measured different entry profiles and retains their consequences inside the active call. Restarting both runs from the common frame with a fresh measurement gives the one-label parent in both. Flipping or deleting the Boolean in the source receipt while preserving its after-state leaves every downstream elementary frame unchanged. The stock withdrawal verifier rejects the falsified receipt. We also changed just the returned Boolean in the actual v16.27 caller on its archived two-order witness. Both withdrawal sequences, their subsequent after-states, and the caller's per-event attribution were unchanged. The archived caller carries the Boolean as evidence. In this construction the post-withdrawal holdings supply the rank that drives the later write. [v16.27 path consumer](../../../demos/v16.27-increment-attribution-closure/engine.py) · [Earlier within-call rank experiment](RETAINED_RANK_HISTORY.md)

## Why the parent can keep the distinction

With two labels, a directed M4 clone on these tables has one distinct replacement demand. It keeps the first eligible singleton of the source color and expands all other eligible singleton rows to both labels. Each of the three protective forks starts a call with two opposite singleton tips. At most one of the three forks can keep its source-color singleton. At least two fork covers would therefore fall from two to one. The endpoint alone exceeds the nested verifier's total deviation bound, whatever the slot order. Both flat M4 calls succeed, but neither can be a completed admissible nested operation. This argument also applies to the common prior and the states just after the cuts.

A withdrawal cannot remove anything from a fork: its tips are singletons and both parent labels have child support. A completed normalization at rank two leaves each protective fork with opposite singleton tips in any presentation. Consequently the fork argument applies again after every return. At $P$ the minimum width of three singleton tips is one for a rank-one cover and two for a rank-two cover. Normalization produces that minimum. Once it has done so, every parent label has child support and all tips are singletons. Any further successful call preserves the width of $P$ at return. At intermediate frames a repeated rank-one normalization can briefly give $P$ two labels again.

We tested every sibling and palette presentation on the 14-site tree: $4!\times3!\times2^3\times2=2{,}304$ for **each** source withdrawal. All produced the predicted parent width. The physical tip carrying the differing singleton was $S$ in 768 presentations, $W$ in 768, and $V$ in 768. A label count at $P$ is invariant to these choices. The argument above extends to successive calls making different presentation choices.

## Falsification controls

- **Allow interruption.** Restarting at the common frame erases the distinction. The permanence statement applies to completed calls and readings at their boundaries.
- **Remove forks.** With one protective fork, fixed presentation admits 33 reachable tables from the high-rank canonical return and one from the low-rank return. The parent and $W$ retain the bit throughout. One legal cycle expands a guard tip and then withdraws its added label. Moving the protective fork first in the M4 row order permits a two-call route from the high-rank return to the low-rank return. With two forks, a presentation change also permits a collision, this time from low to high. With no forks the three-tip star already has three shared reachable tables in fixed order. These witnesses establish that three forks are necessary for persistence under changing presentations **within this particular family**.
- **Remove only the one-unit bound.** With all three forks present, accept a flat-verified clone with $P$ ordered last. It passes the nesting and primitive-edit checks, but changes two guard ranks. Four legal withdrawals and a normalization then take the low arm to the high arm's exact canonical table. The bound does substantive work.
- **Withhold the tree.** Keep the named holdings at every site and keep the root fixed. Swap the tree roles of $S$ and another nonroot site that holds both labels. Each of five named sites can become the sole legal withdrawal source with those identical holdings. Every other nonroot site is a singleton. Thus the construction also exhibits why an origin for the neighborhood still matters.

## Reproduce

```sh
python nested_receiver_memory.py > /tmp/nested_receiver_memory.json
diff -u nested_receiver_memory_expected.json /tmp/nested_receiver_memory.json
```

The replay verifies every accepted source loss, normalization trace, and flat M4 record for the main construction, and records why the nested verifier excludes a clone. It also searches all reachable tables for the fixed orders used in the smaller-fork comparisons and executes the presentation-change collisions. The archived code is unmodified outside the isolated metadata intervention. [Replay script](nested_receiver_memory.py) · [Expected output, including counterexamples](nested_receiver_memory_expected.json)

For the Genesis Pin question, this supplies a finite example of a source site forced by a prepared neighborhood and a persistent receiver readout from completed operations. Activation, the tree, the prepared forks and the choice between the two admissible source losses remain inputs. A derivation of the tree or of the first firing would go beyond this result.
