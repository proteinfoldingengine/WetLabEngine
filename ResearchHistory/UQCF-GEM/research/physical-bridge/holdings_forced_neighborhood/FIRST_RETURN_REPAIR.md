# When two separate changes require a temporary link

Four leaves start with different labels. Exchange the labels of A and B, and exchange the labels of C and D. Eight single-membership edits suffice if the first swap may finish before the second begins. If the system must return to its original cover rank for the first time only at the end, ten edits are necessary and sufficient on the same four-label palette. Every such single excursion temporarily gives a leaf a label from the other pair. All eight possible directed cross-pair memberships occur in shortest witnesses. The requirement determines that the pairs must be linked during the history, while leaving the particular link open.

This result uses the v16.54 primitive that adds or removes one label at one nonroot site. Each row stays nonempty and contained in its parent's holding. Cover rank at a site is the smallest number of labels that together hit every child row. The sum of absolute deviations from the original rank targets may never exceed one. An excursion runs between consecutive frames where all targets are exact. The comparison conditions on the endpoints and the allowed number of excursions. The rule supplies no preference for fewer excursions or edits. [Original rule](../../../demos/v16.54-parent-support-connectivity/NATIVE_ADMISSIBILITY.md) · [Original verifier](../../../demos/v16.54-parent-support-connectivity/verifier.py)

## Sharp cost with a fixed palette

Let there be m nonempty sibling leaves and exactly m labels available at their parent, with cover target m. Other rows are held fixed here. Exact states are bijections from the leaves to the labels. A shared label would cover two leaves at once, and pairwise disjoint nonempty rows on this palette must be different singletons. Compare two different exact assignments. Let s be the number of leaves whose labels change and c the number of nontrivial cycles in their relative permutation.

| Allowed exact returns | Minimum primitive edits |
|---|---:|
| Unrestricted | 2s |
| At most t excursions, for 1 ≤ t ≤ c | 2s + 2(c−t) |
| A single excursion | 2s + 2(c−1) |

**Why a link is compulsory.** Draw a bipartite graph with a vertex for each leaf and label. Include every membership seen at any point of a proposed path. Initially and finally the edges are perfect matchings. Their union alone consists of c alternating change cycles and a separate edge for each unchanged leaf. Each connected component of the larger history graph still has equal numbers of leaves and labels, by the initial bijection. The cover rank adds across components because their palettes are disjoint. At full local rank a square component is a singleton assignment and has no primitive edit to another full-rank state inside it.

During the interior of an excursion exactly one history component is below full rank. A primitive affects the rank of at most one component; the deficient component cannot change without an intervening exact frame. All the other components remain fixed for that excursion. Thus t excursions can change at most t history components. To join c original change cycles into at most t such components takes at least c−t distinct cross-component incidences absent at both endpoints. Each costs an addition and a removal, beyond the 2s edits required by the endpoint difference. This incidence argument applies to all paths satisfying the conditions, including paths longer than the minimum.

**Construction attaining the bound.** Initially identify each label with the site that holds it. For one cycle, give its first site the next site's label and remove its old label. There is now one duplicated label and one unused label. Fill the vacancy successively around the cycle, always adding before deleting. To work on another cycle before closing the first, give its first site the unused label temporarily; fill the resulting vacancy around that cycle; then release the temporary label again. The original duplicate persists. Each extra cycle adds exactly two edits beyond its endpoint differences. Splitting the cycles into t groups and closing each group in turn attains the stated bound. All proper intermediate ranks in each group are m−1.

On an ordinary shortest path, each cycle executes in its own excursion. There is no budget for a transient membership. A single alternating cycle has only its initial and final perfect matchings on its endpoint edges, so it cannot split into two excursions on a path that toggles each changed entry just once. The cycles can execute in any order. The ordinary graph distance and the first-return cost have different meanings. The latter fails the triangle inequality. Two swaps cost four each, but accomplishing both in one excursion costs ten.

## Which assumption forces the link?

The controls use the four leaves of branch H on the exact terminal state of the earlier cut-of-1 experiment, on the original fixed tree. Both pairs start and end with their specified labels; all rows outside the leaves are returned to their original holdings. The stock nested verifier checks each full path in the 17-, 21-, and 25-site systems.

| Condition for the two swaps | Fewest edits | What happens |
|---|---:|---|
| One-unit guard, intermediate exact return allowed | 8 | The two pairs can act separately. |
| One-unit guard, first exact return at the end, parent palette fixed | 10 | At least one temporary membership joins the pairs. |
| Same first-return rule, cross-pair memberships forbidden, parent fixed | No path | Each pair would need its own interval below exact rank. |
| Cross-pair memberships forbidden, parent may borrow a label | 12 | H borrows a spare from P1 and one leaf uses it temporarily. |
| First return at the end, two units of rank deviation allowed | 8 | Both pairs can be below full rank at once. The original guard rejects this route. |

For the twelve-edit construction, open the first swap, leaving its pair one rank down. Add the spare label at H. It lets the second pair exchange its labels by using the spare as a temporary singleton while remaining disjoint throughout. Remove the spare at H and finish the first swap. To see minimality in the full network, suppose neither pair ever holds a label outside its own two labels. Each pair must pass through overlap to change, and each such overlap costs a unit at H. Between the two pairs' overlapping phases H has to become exact. A defect elsewhere cannot take over on the same edit because a primitive changes at most the rank of the edited site's parent. Thus a single excursion that forbids direct cross-pair holdings must use an outside label at a leaf. Containment requires that label to be introduced at H as well. Both memberships must later disappear. That is at least four extra edits beyond the eight endpoint changes.

The temporary link established here is a leaf holding a label from another change cycle. It need not mean that two leaves hold the label simultaneously. The underlying tree is fixed. What varies along the proof is the incidence between sites and labels.

## Rechecking the previously forced receiver

The preceding [loss-only experiment](EXCHANGE_BOUNDARY.md) interrupted a swap when Q5 and W both held {0,5}. Suppose Q5 now drops 0. Let both additions and withdrawals be legal and ask for the first subsequent restoration of the original full rank profile.

* **One edit.** In every tested network the only immediate restoration is W dropping 5. With later edits allowed, 35, 44 and 53 different next edits respectively are admissible. Every nonexact neighbor has a route back via the inverse edit and the known one-step repair.
* **Fixed parent.** When only H's four leaf rows may change, all 24 exact label assignments can be the first exact endpoint. From this interrupted state their shortest distances are 1, 3, 5, 7 and 9 edits, attained by 1, 1, 6, 9 and 7 assignments respectively. W has to change somewhere since an exact four-label assignment has singleton rows.
* **Parent allowed to change.** W can keep {0,5} throughout. A shortest repair needs three edits in a forced order. H acquires a spare label z from P1, Q5 acquires z, and Q5 drops 5. To keep W's two labels while all four children become disjoint, H must have a fifth label. Q5 cannot drop its last label before receiving a replacement. These requirements give the lower bound and the order for every three-edit repair. The 17-, 21-, and 25-site inputs allow respectively 5, 8 and 11 choices of z. Every ordering of the three required edits was tested for every candidate label. The earlier two-branch disagreement reading increases by one if z comes from P1's private-side labels and decreases by one if it was also at P2.

For a fixed palette L with at least m labels there is an exact criterion for which leaf rows can stay untouched. Fix any subset F of the m leaves in a state already within the one-unit band of full rank. Recovery preserving F is possible exactly when those fixed rows are pairwise disjoint and at least m−|F| labels of L lie outside their union. Necessity follows from disjointness at full rank. For sufficiency, shrink each movable row to one of its singletons. Withdrawals never decrease cover rank. While a free singleton overlaps a fixed row or repeats another free singleton, give it a currently unused label outside the fixed rows and remove its old label. The spare exists by the cardinality condition. Adding a previously unused label to one row cannot lower the cover rank because a cover using that label can substitute the old one. Each replacement increases the number of distinct free labels outside the fixed rows. The process reaches full rank and may stop on first reaching it.

In a square palette every assignment can also be the *first* exact endpoint from any one-below state. The full band is connected by the preceding repair and by swaps between exact assignments. To bypass a previously intermediate exact assignment, its one-edit neighbors have the form “leaf i also holds the label of leaf j.” Two such additions with the same receiving leaf can coexist one rank down. An addition from j to i and the reverse addition can likewise coexist. These two operations connect all the directed choices of (i,j) without passing through the exact assignment. Replacing each intermediate visit to an exact state by this bypass connects the entire one-below layer, including m=2.

## Verification and provenance

The exhaustive graphs for two, three and four siblings test first-return and ordinary distances from the identity to every named assignment. Simultaneous relabeling transports the check to any exact start. The four-sibling graph has 24 exact states, 2,952 one-below states and 10,464 undirected edges. The stock verifier separately accepted 1,230 constructed paths across all relative permutations and applicable excursion counts through six siblings. For three disjoint swaps, a separate bounded search rejected 14 edits in a single excursion and 12 edits in at most two. The general formula gives 16, 14 and 12 edits with at most one, two and three excursions. Independent graph searches checked the protected-row criterion on 62,680 table-and-frozen-subset cases. The five- and six-sibling tests extend the local mathematical model beyond the four-child anchored fixture. [Cycle proof replay](first_return_geometry.py) · [Distance results](first_return_geometry_expected.json) · [Whole-network and protected-row replay](protected_receiver_repair.py) · [Receiver results](protected_receiver_repair_expected.json)

The archive already treats exact-endpoint connectivity and singleton anchors. The calculation here concerns the first exact return, temporarily required memberships, and the cost of keeping a particular leaf untouched. Permutation factorizations with a fixed pivot are also established mathematics, with different primitive operations. No literature-priority claim is made. [Archived singleton argument](../../../demos/v16.54-parent-support-connectivity/SINGLETON_ANCHOR_REDUCTION.md) · [Irving and Rattan, 2009](https://doi.org/10.1016/j.disc.2008.02.018)

Exploratory continuation of 78f737802562782d10b51bac93974c9c4602525b. Independent scientific review is pending.

```sh
python -B first_return_geometry.py > first_return_geometry_replay.json
cmp first_return_geometry_replay.json first_return_geometry_expected.json
python -B protected_receiver_repair.py > protected_receiver_repair_replay.json
cmp protected_receiver_repair_replay.json protected_receiver_repair_expected.json
```
