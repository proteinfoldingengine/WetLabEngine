# Where must a repair disturb the profile?

These deductions use the archived v16.40–45 rules. They were made during reconciliation. They are separate from the original six proofs and make no priority claim.

## Rules

Each vertex has a nonempty set of labels contained in its parent's set. The root has all k labels. A step adds or removes one label at one nonroot vertex and preserves these conditions. Write q at a vertex for the smallest number of labels meeting every child set and put q = 0 at leaves. The endpoints have the same vector of q values. A **location** here means a vertex where q departs from that vector. A membership edit may occur elsewhere. The peak cost is the largest sum of absolute departures in any state on the path. A unit path allows this sum to be at most one. Locations allowed to depart may be specified for the entire path.

Two facts will recur. For d nonempty sets, q = d exactly when they are pairwise disjoint. For a palette K of k labels, q = k exactly when every label occurs as a singleton child set. Indeed, if the other k−1 labels miss a nonempty set, that set consists only of the omitted label.

## One permitted location can cost arbitrarily much

For k ≥ 2 take a root R with k side leaves and one further child V. Give V exactly k leaves. Both endpoints have V = K, and both lists of leaves are singleton permutations of K. Require that each list changes between the endpoints. Both q values start and finish at k.

**Claim.** The minimum peak is 1 if the location can change. If all departures throughout the path must be confined to a single location chosen optimally, the minimum peak is k−1. The same two optima hold if cost is instead the maximum absolute departure. This distinction disappears for k = 2.

**Moving location.** Transpose two side singletons a and b by adding a on the b leaf, adding b on the a leaf, removing a on its old leaf and removing b on its old leaf. During the overlap the other k−2 singletons and one shared label suffice and are necessary. V = K places no extra demand. This changes only q(R) by one. Compose transpositions, then perform the inner permutation similarly while side singletons keep q(R) exact. A zero-cost path cannot change the inner bijection, by the singleton criterion.

**One location, lower bound.** Holding q(V) = k freezes all k inner singletons under primitive edits. Thus the only possible location is V. Look at the first side edit. It must add a label to a singleton {a}. No other side leaf then witnesses a as a singleton. With q(R) fixed at k, V itself must now be {a}. All its leaves must be {a}, so q(V) = 1. This necessity is independent of the route or its length.

**One location, matching construction.** With side singletons in place, turn all inner leaves into {a}, adding a before deleting other labels. Trim V to {a}. To swap side a and b, change a to b via {a,b}, then b to a via {a,b}. Throughout, V witnesses a and at least one side singleton witnesses b. All other singleton witnesses remain. Restore V to K. Repeat for the next side transposition and finally set the inner leaves to the desired singletons. Nonemptiness gives q(V) ≥ 1 throughout. Thus the cost k−1 is attained. This family differs from v16.40, where a single location can be impossible at *any* cost.

## Stars below a common root

Let a root have d ≥ 2 children, all centers of stars. Center i has mᵢ ≥ 2 leaves and support Aᵢ. Fix an attained profile with root value r and center values hᵢ. Write H = Σ hᵢ. An exact component is a connected component using only profile-preserving edits. The following classifies the two extreme root values. It covers every profile when d = 2. For larger d it leaves 1 < r < d open.

| Profile | What identifies each exact component | Which departures suffice for a unit path between different components? |
| --- | --- | --- |
| r = 1 | The ordered leaf bijections of centers with mᵢ = hᵢ = k | Every such center whose bijection changes is necessary. Those centers alone suffice. |
| r = d, H < k | One component | None needed |
| r = d, H = k | The ordered center palettes and the ordered singleton bijections at centers with mᵢ = hᵢ | The root alone suffices. Any one center with hᵢ ≥ 2 also suffices. No collection of centers with hᵢ = 1 alone can connect distinct components. |

**Common label.** When r = 1 a label belongs to all center supports. Expand each support to K without losing that label. Every globally packed star has k singleton leaves using every label, so its bijection is frozen while its q stays exact. The other stars are connected inside K by the [v16.43 star theorem](README.md#source-register). Normalize them without changing q. The expanded states with identical packed permutations therefore connect exactly, by reversing the normalization at the other end. Any differing packed bijections can be transposed in turn with unit departures at their own centers, leaving the root exact. With p globally packed centers the count is (k!)^p.

**Disjoint palettes with slack.** When r = d, center sets are pairwise disjoint and |Aᵢ| ≥ hᵢ. Contract the leaves of each center to singletons chosen from a minimum cover. Deletion cannot decrease the minimum and that cover still works. Every selected cover label is used, by minimality. Drop unused labels from the centers. The disjoint palettes now have sizes hᵢ. If H < k there is a free label. To replace a color x by a free color y, first add y at its center, clone it on all x leaves, remove x from those leaves, then remove x from the center. During the additions y covers a subset of x's leaves. During removals the converse holds. The local optimum stays fixed, as does disjointness. This frees x. One free color suffices to swap two occupied colors by three replacements, returning the free color. Together with direct replacements this realizes any target palette assignment. Finally lend the free label to one center at a time. In a palette of size hᵢ+1 its stars are exact-connected by v16.43, including hᵢ = 1. Reach a common singleton coloring on the desired palette and return the spare. Reverse at the other endpoint.

**Disjoint palettes without slack.** If H = k the sizes are forced and every label is used. No center edit can preserve the full profile. At fixed palettes v16.43 gives exactly the listed invariants. A singleton palette has only one configuration. The number of components is the multinomial coefficient k! / ∏ hᵢ! multiplied by hᵢ! for each center with mᵢ = hᵢ.

For root-only repair use a two-center exchange. Start with the contracted singleton colorings. Choose x and y in different centers. Add x to the y center and y to the x center. Clone x on the y leaves, then remove y there. Clone y on the original x leaves, then remove x there. Drop the old colors from the respective centers. At most those two center supports intersect, so r is d or d−1, and the clone argument keeps all hᵢ fixed. Cross-center transpositions generate all permutations of the occupied colors. A transposition inside one palette uses a third color from a different center as a pivot in three cross-center swaps. Match the desired palettes and any packed bijections this way, then normalize the remaining stars exactly at fixed palettes.

**A center as the sole location.** If hⱼ ≥ 2, contract to singleton colorings and merge one color into another at j. Recolor its occurrences via doubletons, one at a time, then drop the freed color from that center. The other hⱼ−1 colors retain singleton witnesses. The local minimum is hⱼ or hⱼ−1 throughout. We have entered the slack case for the reduced profile. Both endpoints can enter this same connected set. Connect there and reverse the second entry. Conversely if the root and all centers with hᵢ ≥ 2 are held exact, centers at value one cannot drop, and disjointness with H = k leaves no room to increase. This proves the allowed-location criterion. In particular a change of center palettes does not by itself force a root departure.

## A forced location can still leave the first edit undecided

Take k = d = 2 with two leaves at each center. Both centers carry both labels. Start each leaf pair at (a,b) and swap just the first pair in the target. The preceding classification forces the first center to deviate. Even if it is the sole permitted location and the destination is supplied, two opening edits remain. Add b on its a leaf or a on its b leaf. Either can be followed by the other addition and the two removals to complete the swap. The other center cannot change while packed, and the center supports cannot shrink initially.

Interchange the two labels and simultaneously interchange the two sibling leaves in **each** star. This fixes the ordered pair of endpoint states but exchanges the two viable first edits. A deterministic single-edit choice respecting these relabelings would have to be fixed by this symmetry. Neither edit is fixed. The obstruction concerns a choice equivariant under the stated permutations. If indices are given a preferred order, that supplies extra structure. A set of options, a randomized rule or a different primitive operation is outside the claim. No physical event or inevitability follows.
