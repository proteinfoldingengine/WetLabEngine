# Must a protected receiver eventually act if the system keeps moving?

No protected receiver loss was inevitable in the four registered state spaces of PR #242. The stronger positive finding concerns reachability. In 84 matched pair/label comparisons, changing one membership at the source changed whether the receiver could ever lose the protected label on any in-domain path. There was no step cutoff. The source can exclude every in-domain route on one side while leaving a route on the other. The rule still admits genuine avoiding executions on the enabled side.

## Counts and controls

From 17,460 one-bit source pairs with identical signed guard inputs at the receiver, 10,746 pair/label comparisons met the registered protection criterion (30, 168, 756 and 9,792 by size). The 84 reachability contrasts all occurred with four labels and four nonroot sites. All 84 blocked sides admit a boundary exit before the loss; the archive gives no continuation at a second full row. A claim about a proposed extension would require its rules.

Grouping #242's one-sided three-edit signatures by pair, side and protected label gives 552 starts. For every one the receiver loss is attainable, an infinite path of ordinary in-domain edits avoids it, and another avoiding path reaches a genuinely quiet state. These are alternatives from the same preparation, not claims about frequencies or about how the physical system chooses. Even ruling out doing nothing at a nonempty menu does not force release. In the published four-site example, the source can legally lose c and regain it forever, cycling between abc and ab with the receiver acd and protector a unchanged. Quiet-ending alternatives matter because a prohibition on cycles alone cannot eliminate those paths.

## A five-site reachability contrast

The full root holds abcd. The other holdings, listed as source, receiver, protector and fourth site, are (a, bc, b, ab) or (ab, bc, b, ab). The source is incomparable to the receiver in both preparations; the receiver's own, lower and upper guard inputs agree. A shortest path in the first preparation is: receiver gains d, fourth site gains c, protector gains c, protector loses b, receiver loses b. The witness path is chosen for demonstration. In the second preparation breadth-first exploration reaches ten in-domain states, no receiver loss of b, and five edges exit the domain.

An explanation found after the enumeration: the duplicate ab rows in the second preparation freeze each other. Equal rows forbid either gaining a label absent from the other or dropping one present in the other. The original inclusion of the protector in a frozen ab row persists, as does its inclusion in the receiver (PR #242's inclusion lemma). As long as the protector holds b, it is either the singleton b, which cannot empty, or ab, where equality with a frozen row blocks loss. It therefore always holds b, which prevents the receiver from losing b. Changing one bit at the source removes the duplicate. The two explicit experiments establish a difference in permission over arbitrary in-domain histories, with sites, access and the signed rule supplied.

## Reproduction and interpretation

The target is an event, specifically the receiver losing its initially held label. For each protected label construct every state and every archived signed move, removing target edges from the avoidance graph. Backward reachability from a state admitting a target edge detects possible release. Reachability of an empty original menu detects a quiet-ending avoidance path. Iterative sink deletion on the remaining internal edges detects paths reaching a cycle. Boundary exits are tracked separately. A second finite-rank calculation certifies eventual release only when all competing successors have smaller certified ranks and the state is neither quiet nor at risk of an immediate boundary exit. Its answers agree at every assessed graph state. Both methods use the same pinned transition function. The finite graph covers arbitrary execution lengths but only the four registered model sizes. No fairness, probability measure, scheduler, or no-return rule was added. Choosing a least path for reporting supplies no native priority.

Run Python 3.11+ with the matched_protector_gain_loss directory from PR #242, science commit 17803533dd551870d1355beae8023fb027b08e87:

```sh
python -B check_orders.py ../matched_protector_gain_loss 1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8 > actual.json
cmp result.json actual.json
```

The registered outputs distinguish possibility, infinite avoidance, quiet avoidance, boundary uncertainty and inevitability. The example's closure and shortest trace were extracted after observing the 84 contrasts. The separate P1 experiment (#243) identifies read pairs that can recover a distinction before edit four when invoked. Its original worker does not invoke that reader. Neither experiment supplies an internally selected physical launch.
