# An unchanged pair must participate in every exact-cover route

Consider the stock v16.43 four-leaf star with palette {a,b,c}. Its original normalization record 1161 exchanges the middle two labels:

| | L | X | Y | R |
|---|---|---|---|---|
| Start | a | c | b | a |
| Target | a | b | c | a |

Each entry is initially or finally a singleton. The root is full. A primitive step adds or removes one incidence at a nonempty leaf. At every step the minimum number of labels covering all leaves must stay exactly three.

**Before specifying any endpoint**, every permissible first edit at this start is an addition at L or R. A three-label cover in a three-label palette is necessary exactly when each label has a singleton witness: otherwise omit that label and the others cover every row. Adding a label at X or Y would destroy the only singleton witness for c or b. A deletion from any starting row would empty it. Each a leaf can instead gain either b or c because its twin continues to witness a. These are the four legal first edits. This determines a pair of physical sites from holdings alone, conditional on taking a step.

Every route to the displayed target must therefore disturb at least one leaf that later returns to its initial holding. The stock record uses R and takes eight edits. Exhaustive shortest-path checks give eight even with L frozen, and eight with R frozen. Keeping both frozen disconnects the endpoints. With a fourth, initially unused label both can stay frozen and six edits suffice. Alternatively, with the original palette and a one-unit cover tolerance, four edits suffice with neither changed. No shortest-route assumption enters the impossibility.

## Which sets of common singleton leaves can stay fixed?

Take any star with m leaves, k palette labels, and two all-singleton endpoints that use the same q distinct labels. Both have cover q. Select any subset F of leaves whose singleton holdings agree at the endpoints and require those rows to stay fixed along the entire path. Let u=m−|F| be the number of free leaves, and let r be the number of the q active colors absent from F. Necessarily u≥r.

For **distinct endpoints**, an exact-cover primitive path preserving F exists if and only if **u>r or k>q**. Identical endpoints are connected by the empty path.

* **Necessity in the tight case.** If u=r and k=q, every free leaf is the sole witness for its own color. None can gain a label while preserving q; none can lose one while staying nonempty. Holding F fixed isolates that start.
* **Construction with a free leaf to spare.** Use only the q active labels. Select one free target position for each color absent from F. Secure those target positions one at a time. To change a singleton y into x, add x then remove y. This preserves every required singleton witness if y has another copy. If y is unique, first make a second copy of y on a free site whose color already has another witness. Such a site exists outside secured positions: reserve one witness for each of the r colors absent from F, keeping every secured position among the reserved sites. There are u>r free leaves. The spare cannot be the site holding the unique y. After securing these positions, all colors have a witness in F or at a secured site. Every remaining free leaf can be set to its target.
* **Construction with an unused label in the tight case.** When u=r, the free sites are distinct singletons at both ends, carrying a permutation of the r unsecured colors. Use a label outside the q active ones to rotate the permutation cycles. Replace a singleton by an unused label by first adding the unused label there, then removing the old one. The free rows stay mutually disjoint and disjoint from F, so each requires its own covering label during both edits. The vacated label becomes available for the next replacement, and the temporary label is released at the end of the cycle.

Thus, in the tight saturated case, releasing just one fixed site makes rearrangement possible exactly when its color has another fixed witness. Releasing a sole witness raises u and r together and preserves the obstruction. This identifies the eligible helpers without a priority rule. If F is empty in the tight saturated case, distinct singleton permutations can be disconnected outright; a claim about mandatory participation requires a path with the freezes lifted, as checked for record 1161.

## Symmetry of the first move

Exchanging L and R preserves every start and target holding. No primitive first edit preserves that exchange. More strongly, any exact-cover state with L and R equal has at most three different rows, and the rows must cover all three singleton witnesses. Hence L and R share a singleton, while X and Y hold the other two singletons. There are six such named symmetric states. No two are separated by a single incidence edit. The symmetric endpoints can be connected, but every primitive path between distinct ones leaves this symmetric subset. A simultaneous permutation of labels is a different operation. Neither the static symmetry nor the exact-cover constraint supplies a first firing.

## Verification

The [independent graph search](required_spare.py) enumerates nonempty leaf subsets and both primitive toggle directions, computing cover by direct subset tests. It checks graph connectivity of every singleton start and endpoint in each tested context. By permutation of leaves it suffices to freeze a prefix with its labels sorted, and by palette relabeling the active set can be the first q labels. The five domains (m,k)=(3,2),(3,3),(4,3),(4,4),(5,3) give 187 such contexts. The original record was separately checked against its pinned archive graph and canonical endpoint using the stock path verifier. The [recorded output](required_spare_expected.json) includes the exact first choices and path lengths. This is a statement about stars, exact cover, and the indicated primitive alphabet. It does not derive a distinguished member of the pair, an operation trigger or a physical time ordering. [Prospective scope](REQUIRED_SPARE_SCOPE.md). The symmetry classification and relaxed-cover shortest-path control extend the prospective connectivity test.
