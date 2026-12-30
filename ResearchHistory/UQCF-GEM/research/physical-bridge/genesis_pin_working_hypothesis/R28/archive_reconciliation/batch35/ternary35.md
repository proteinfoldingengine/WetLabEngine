# Exact repair classes on nested binary and ternary trees

The archived [recursive interface](README.md#source-register) builds a route with total deviation at most one when every location is available. Here we classify which endpoints connect when any specified set of locations is available, including none. This extends the [binary recursion](../batch34/CONNECTIVITY.md) and [two-level omission argument](../batch34/OMISSIONS.md). The classification below is a deduction during reconciliation.

## Model

Fix a finite rooted tree with two or three children at each internal vertex. Give the root the fixed set P of k labels. Every other vertex carries a nonempty subset of its parent's set. A primitive move adds or removes one label at one nonroot vertex, preserving these conditions. Each internal vertex v has a target q(v) between 1 and its number of children. Its actual value is the fewest labels meeting every child set. A state is exact if all values equal their targets.

Fix any set D of internal vertices. A route between exact states may differ from the targets at only one vertex at a time, by one unit, and only at a vertex in D. Moving a label at a child can change its parent's value. D concerns the location of the value change. With D empty all states on the route must be exact. A class consists of all exact endpoints connected under these rules. Intermediate states need not all be exact. Reversal and concatenation at exact states make this an equivalence relation.

Compare labeled states on the same tree. Child positions are distinct for counting, even when their subtrees are isomorphic. No supplied order of labels or children is needed for the existence claims. They permit choosing a route using both endpoints and do not specify a deterministic choice from an initial state alone.

## Width and feasibility

The width w is 1 at a leaf. For child widths aᵢ, write S for their sum. Use the following recursion.

| Target | Width |
| --- | --- |
| 1 | max aᵢ |
| Number of children | S |
| 2 with three children | max(max aᵢ, ⌈S/2⌉) |

Exact states exist exactly when k ≥ w. For target 1 all the child palettes may contain a shared label. For the maximum target they must be pairwise disjoint, so use disjoint blocks. For target 2 at a ternary vertex there must be a pair of children sharing a label and no label in all three. This implies S ≤ 2k and each aᵢ ≤ k. Conversely, cycle through w distinct labels once or twice to fill three consecutive blocks of lengths aᵢ. No block repeats a label since aᵢ ≤ w. Since w < S ≤ 2w there is a repetition across two blocks and no triple occurrence. Recurse inside each child. These are the [archived width rules](README.md#source-register).

Widths are nondecreasing in each target and each child width. **A permitted reduction** inside a child means an internal vertex in that child, including its root, which belongs to D, has target at least 2, and would strictly lower the width of that child if its target alone were reduced by one. Test this by recomputing the widths up to that child root. The test depends only on the supplied targets and D.

## Class test and count

Apply the rules recursively to a subtree whose own root is held fixed at its palette P. In a child test use the permitted vertices inside that child. Resetting a child root to P means replacing its support by P while leaving every descendant unchanged, then treating that child as a separate fixed-root problem.

1. **Leaf or k > w.** One class.
2. **Target 1.** Compare all children independently with their roots reset to P. The count is the product of these child counts.
3. **Maximum target, k = S.** If the root belongs to D or any child admits a permitted reduction, there is one class. Otherwise require identical child palettes at both endpoints and compare each child on that fixed palette. Multiply the child counts by k! / ∏ aᵢ!.
4. **Ternary target 2.** If S < 2k, the root belongs to D, or any child admits a permitted reduction, compare only the children of width k on P. The count is the product of those child counts, with empty product 1. Otherwise S = 2k. Require identical child palettes at both endpoints and compare each child on its fixed palette. Multiply the child counts by k! / ∏ (k − aᵢ)!.

Only apply a later rule if an earlier rule did not settle the test. Palettes in the fixed-palette cases have sizes aᵢ. Counts are independent of the names of labels by relabeling. These formulas count classes of exact endpoints, not routes or the number of states within a class.

## Proof

Use induction on tree size. The leaf has no moves and one state. We first establish the statements for strict inequalities using only smaller trees. In particular, any child with more labels than its width can rearrange its interior exactly, by the induction hypothesis with no allowed deviations. It can place all proper descendants within any chosen width-sized subset of its palette. Feasibility on the subset gives the desired state after expanding only that child's root back to its current palette. Then any extra root labels can be removed one by one while keeping its interior exact. For a leaf simply choose a nonempty subset.

**Projection and target 1.** Along any permitted path, resetting a selected child root to P and ignoring moves outside its proper descendants gives a valid path inside that child. The child root contains all descendant labels, and its own value depends only on its immediate children. In particular, every child of width k has palette P at both exact endpoints, and its own restricted class is necessary even if its support temporarily shrinks.

At target 1 expand every child palette to P while retaining a shared label. Change each child interior in turn on P, then reverse the expansions of the second endpoint. This realizes all compatible child paths without stacking deviations. Any choices of child interiors on P give an exact state together. Hence the product formula holds. If k > w, every child has strict slack and this same construction is exact.

**Disjoint children with k > S.** Trim each child to its width as described above. Disjointness is preserved. There is now a spare label outside all child palettes. To replace one occupied label with a spare, first add the spare to all vertices in that child carrying the old label, parents before children. Then remove the old label, children before parents. Nesting and nonemptiness persist. During addition the set of children covered by the spare at any interior vertex is contained in that covered by the old label. During deletion the converse holds. Substitution in a minimum hitting set shows that no interior minimum changes. The top palettes stay disjoint.

These substitutions connect all allocations of the disjoint blocks. A label can move into an empty position and two occupied positions can be exchanged through an empty one in three moves of whole roles. Equivalently, permute the labels and empty positions in a list of slots, with a block of aᵢ slots for each child and k − S unused slots. Exchanging an occupied block slot with an unused label is precisely a substitution. Permutations within a block do not matter to the palette. Once two endpoints have the same blocks, lend the spare to each child in turn. The enlarged palette has size aᵢ + 1, so the interior can be joined exactly to its target by induction. Withdraw the spare after that child is finished.

**Ternary target 2 with S < 2k.** Write Aᵢ for the child palettes and Dᵢ = P ∖ Aᵢ for the sets of omitted labels. Each Dᵢ has capacity cᵢ = k − aᵢ. Total capacity 3k − S exceeds k. Every label is omitted at least once because there is no triple intersection. By adding labels at child roots erase duplicate omissions until the Dᵢ partition P. Keep at least one omission per label. A previously intersecting pair stays intersecting, so the root value stays exactly 2. The interiors are unchanged. In a partition every label occurs in two child palettes, so the root value is again 2.

In such a partition move an omission x from part i to a different part j with spare capacity. First arrange the interior of child j to avoid x. This is possible because its palette has more than aⱼ labels. Delete x from Aⱼ, then add x to Aᵢ. At the intermediate double omission every label is still omitted, and every label other than x still occurs in exactly two child roots. There is such a label since k ≥ 2. Thus the root stays at 2. These transfers connect all capacity-respecting partitions. Use the cᵢ slots of each part and a spare slot to realize transpositions, ignoring transfers within a single part.

Match the partitions at the two endpoints. Children of width k have no omission capacity and remain fixed at P. Their interiors can follow their allowed paths serially while the root stays exact. For a child of smaller width with a larger palette than required, induction gives exact connectivity. For one with palette size exactly aᵢ < k, move one of its omissions to a part with spare capacity. The child now has one extra label, so join its interior exactly to the desired one, then reverse the transfer. The desired interior fits the original palette. Any preparation of the helper child can be reversed once its palette is restored. Thus only width-k child classes matter. Every combination occurs, since at a feasible allocation their interiors can be chosen independently. If k > w then S < 2k and all child widths are smaller than k. This gives exact connectivity even with D empty.

**Creating a single departure.** In any exact state one can reduce the actual value at a chosen vertex of target at least 2 by one. At a disjoint split add a label from one child to a different child. At a ternary target of 2 add a label shared by two children to the third. Only the chosen vertex changes value. Lowering that target in the specification makes the new state exact for the modified profile. Connecting the two modified endpoints by a path exact for this profile and reversing the last addition costs one total unit. The rest of the proof uses only the strict cases just established for this same tree, or smaller subtrees.

**Disjoint children with k = S.** Lowering the maximum root target gives a strictly smaller width, since all child widths are positive and k ≥ 3 for three children. A permitted reduction in a child also lowers the sum. Either way the modified profile has strict slack, giving one class by the preceding construction. Otherwise the disjoint root is forbidden to depart, and no permitted single change can decrease any child width. At every state disjointness forces the child sizes to be exactly their original widths. No single insertion or deletion at those roots can change the allocation. On fixed palettes, projection and serial concatenation give the independent child tests. The ordered disjoint blocks account for the multinomial factor.

**Ternary target 2 with S = 2k.** If neither the root nor a permitted reduction is available, no child can have a smaller width along a permitted path. The root stays at 2. Each label occurs at most twice, so the child palettes must keep their sizes aᵢ, and every label occurs exactly twice. Their omissions form a partition of fixed sizes k − aᵢ that cannot change by a single edit. Projection and serial concatenation again give the child tests, and counting omission partitions gives the stated factor.

Otherwise the width-k child tests remain necessary by projection. There is at most one such child since all widths are positive. If this child's interior must be matched, do so first by its allowed path with root P held fixed. The top stays exact. If the top root is permitted, lower its target at both endpoints by the single addition above. At target 1, the width-k interiors already agree and the other children have exact connectivity when expanded to P. This gives an exact path for the modified profile. If a permitted reduction is used instead, make the corresponding addition inside the same child at each endpoint. Its reduced width gives a modified sum strictly below 2k. No new width-k child is created. Any remaining width-k child has identical interiors, so the strict ternary construction requires no other departure. Reverse the target addition to finish. This proves sufficiency and the count, including when the permitted reduction is inside the width-k child itself.

## Scope

The proof gives an endpoint classification and a path-existence test for finite trees of internal arities two and three. It does not assume that a choice of route must be made. It supplies no preferred ordering, endogenous launch, simultaneous operation, or conclusion about physical occurrence. The four-child interface has other intermediate targets and is outside this recursion.
