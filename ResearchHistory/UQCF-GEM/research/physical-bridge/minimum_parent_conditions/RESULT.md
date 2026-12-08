# Which parent relationships force the two gains?

For the #251 source-detour holdings, the normalizer's first two effective edits must be site 10 gaining b and then site 6 gaining a. For permission alone, zero parent assignments need to be supplied: both edits pass the universal signed guard in that order. Guaranteeing that the normalizer actually issues them is a stronger test. The following counts concern direct parent assignments. We use child → parent and root 11.

## A fixed child traversal

Of 7,313 compatible bounded trees, exactly 27 issue the ordered gains with descending child traversal and the default palette. The same 27 succeed for every one of the 120 top-level palette orders. The minimum sufficient conjunction has three edges. Four triples tie: combine 1→11 with one edge from {2→1, 5→1} and one from {3→5, 4→5}. Each triple has exactly one compatible full tree. For example, 1→11, 2→1, 3→5 suffice. No satisfiable zero-, one- or two-edge condition guarantees the output. Among conditions occurring in a successful tree, the search checks respectively 1, 28 and 262 conditions at those sizes; every other condition has no successful extension. The minimum is a compact way of identifying a particular tree given the domain constraints.

If the condition must hold on the originally reported #251 witness tree, the minimum is four edges. One example is 0→6, 1→7, 2→1, 5→11. Four witness-specific conditions tie, and each uniquely fixes the tree. The entire list and failing extension after dropping each edge of the representative are in result.json.

If at least two compatible completions must remain, the global minimum rises to four. For example, 0→10, 1→7, 4→1, 5→11 leaves two trees and both succeed. Four such minimum quadruples tie. Across all sufficient conjunctions of any size, at most four full trees can be left open. On the original witness there is no sufficient conjunction that leaves even two distinct trees open.

## What the memberships force

The only immediate parent common to all 7,313 trees is 7→11. Site 7 holds a,x,b,z and its only other containing row is the full root, so this edge also follows from inclusion alone without child-count constraints. Every other proposed parent is absent in at least one valid bounded tree, which is also a counterexample to necessity under bare inclusion. None of the representative minimum conditions is forced by the memberships.

All 27 successes share 6→7, 7→11, 8→11, 9→11 and 10→7. These five are necessary for this fixed-traversal outcome, but all five occur together in 693 compatible trees: 666 still fail. The three-edge minimum is one sufficient condition among several; its edges are not individually required for every success.

## Removing the traversal assumption

Every one of the 27 palette-robust trees fails with ascending child traversal and the default palette. Each of the other 7,286 already fails with descending traversal and the default palette. Thus every compatible tree has an explicit failing presentation. No satisfiable set of parent assignments, even a full tree, guarantees the two gains for arbitrary child order. This is an exhaustive negative result for the pinned producer and starting holdings. It does not establish a lower bound for a different rule.

## Replay

Run minimum.py with four directories as arguments: the pinned #251 native_preparation_entry study, #242 matched_protector_gain_loss, the historical holdings_only_causal_pair module, and v16.53-four-child-boundary. The checker pins its imported #251 code by hash and uses the original normalizer, integer-coordinate ranks derived from each tree, and archived nested palette behavior. It indexes the completions of each edge as a bitset, intersects these to find the extensions of each conjunction, and rejects empty support. It enumerates all subsets of successful trees when assessing partial-tree guarantees. The indexed holding masks and machine-readable tie lists, extension counts and deletion controls accompany the output.
