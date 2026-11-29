# One of 28 first edits enables exactly one new move at a different site

At the marked state of PR #189, U losing label 6 is the **only** legal first edit that enables exactly one previously illegal edit at a different site. The newly enabled edit is H losing label 6. We found this pair by testing both gains and losses from the current holdings, with no supplied destination, retained target, site priority or previous edit. The rule used to identify it asks for exactly one new different-site action. Whether the structure itself requires this rule, or either action to occur, remains open.

The example also separates two meanings of continuing the interaction. Under the inherited deletion-only rule the structure fixes both edits and then admits no more deletions. If the one-new-response test is reapplied as a first-edit selector, it selects U's loss and then stops. H's loss is available, and performing it changes the root's minimum cover from 2 to 3. The global maximum cover stays 3 throughout.

## The measured pair

An event is a **signed** primitive change at one site to one label. Write E(S) for all admissible gains and losses from holdings S. After an edit e, compare E(eS) to E(S) and retain only newly admitted events at a site different from that of e. Site and label names identify the measured events after the comparison.

| Number of newly enabled different-site events | Initial edits with that result |
|---:|---:|
| 0 | 10 |
| 1 | 1 |
| 2 | 6 |
| 3 | 9 |
| 4 | 2 |

U is a child of H. Before the first loss, H must retain label 6 because U holds it. U can remove 6 because U also holds 0 and none of U's children holds 6. Once U removes it, none of H's children holds 6, and H still has another label. H can now drop 6. The other 27 first moves are gains. Their response counts are zero or at least two.

| State | Legal gains | Legal losses | Edits with exactly one different-site response |
|---|---:|---:|---:|
| Initial holdings | 27 | 1 | 1 |
| After U loses 6 | 24 | 1 | 0 |
| After H loses 6 | 22 | 0 | 0 |

The first deletion leaves H's local cover at 1. The second raises G's local cover from 2 to 3 and has a positive trigger in the original v16.26 receipt. The two-step result counts edit prerequisites in the discrete structure. [All signed responses](results/causal.json) · [Archived deletion receipts and states](results/fork.json)

## What symmetry distinguishes

We allow every simultaneous renaming of sites and labels that preserves root, parent relation and holdings. Child order, site names and palette order carry no information. We ran the test again after decorating sites with the retained target, then with the reunion holdings as well.

| Data available | Candidate edits | Joint symmetries | Edit orbits | Individually fixed edits |
|---|---:|---:|---:|---:|
| Current holdings, all native first edits | 28 | 221,184 | 16 | 6 |
| Holdings and retained target, guarded first edits | 28 | 221,184 | 16 | 6 |
| Holdings, target and reunion, shortest first edits | 6 | 221,184 | 2 | 0 |

The site symmetry group with all label names fixed has order 55,296. Four label permutations have a compatible site mapping. The six fixed edits in the unrestricted state are gains of 6 or 0 at A, a gain of 5 at H, a loss of 6 at U, and gains of 5 or 0 at B. Symmetry therefore does not single out U's loss among all moves. It is the only fixed edit with the measured one-response property.

With the reunion supplied, the four gains of 6 at U's tips form one orbit and the gains at V and R form another. A deterministic selector respecting every symmetry must choose an event fixed by every symmetry of its input. Neither orbit has a fixed member. Thus **no such selector can choose one of those six particular shortest first moves** from this decorated state alone. An additional order or mark can break that symmetry. [Complete orbit identities](results/fork.json)

## General local response theorem

Let a finite rooted tree carry a nonempty set of labels at every vertex. The root holds the full palette. A child's set is contained in its parent's. One primitive edit adds or removes one label at a non-root site and preserves these conditions.

* A gain of x at v is legal exactly when x is absent at v and present at its parent. Since x was absent at v, it was absent in every child of v. Every direct child can now gain x. These are exactly the newly enabled different-site edits.
* A loss of x at v is legal exactly when v has another label and none of its children holds x. It newly enables one different-site edit precisely when its parent is non-root, has another label, and none of v's siblings holds x. That edit is the loss of x at the parent. Otherwise it enables none.

**Proof.** The gain test at a site reads only that site's membership bit and the corresponding bit at its parent. The loss test reads the site's support size and the corresponding bits at its children. Changing one bit at v can change a different site's tests only at a direct child (gain) or parent (loss), for that same label. Adding the bit can only block a parent loss, and removing it can only block child gains. The listed newly enabled actions exhaust the possibilities. With the cover profile freshly measured at each step, the same candidate set satisfies the unit-excursion test. Only the edited site's parent cover can change. A cover for the children before a deletion can be repaired, if necessary, by including any surviving label of the edited child, increasing size by at most one. The reverse argument bounds a gain. A globally retained target across multiple steps is a separate condition.

In particular a gain has exactly one new different-site response only at a unary site. This is why testing all signs in the marked tree, which has no unary sites, gives a sharper result than relying on the rarity of a particular label in the archive.

## General deletion theorem

Write S(v) for the initial holdings. For the archived atomic loss, the label's support must have v as a non-root leaf, and the union of all label supports must stay fixed. In row notation this is exactly the loss predicate above. The following characterization holds for any finite tree and nonempty finite palette in this model.

1. Choose one initially held label at each non-root **tree leaf**. Leave the root full. At every other non-root site retain exactly the union of the choices below it. The resulting states are exactly the possible terminals of maximal deletion-only histories. The count of distinct indexed terminals is the product of the initial support sizes at those leaves. With a root alone there is one state and one empty history.
2. For a fixed such terminal T, take every surplus occurrence (v,x) with x in S(v) and absent in T(v). Within each label put descendants before ancestors. The maximal deletion histories to T are precisely the linear extensions of the resulting forest order. There is no constraint between distinct labels beyond retaining T.
3. If m occurrences must be removed and h(e) counts the surplus occurrences of e's label in e's subtree including e, the number of histories to T is m! divided by the product of the h(e). Each history has length m. The counts are for named site/label edits.

**Proof.** Deletion strictly decreases the number of held occurrences, so every maximal history ends. At a terminal each non-root tree leaf holds one label, since an extra label there could be removed. At an internal non-root site the union of child rows is nonempty. Any label outside that union can be deleted, so the site's holdings equal the union. Induction up the tree gives the proposed terminal form. Conversely any such choice is a subset of the initial holdings, is nonempty everywhere and satisfies ancestry. Keep this terminal throughout. A surplus bit can be removed as soon as its same-label descendants have been removed. At least one retained bit keeps its site nonempty. An ancestor cannot lose a label while its child requires it. Every intervening same-label occurrence on a path between two comparable surplus occurrences is itself surplus, since retaining it would require retaining its ancestors. These are precisely the forest precedence constraints. Deleting in any linear extension reaches T. To count the extensions, interleave the child subtrees by multinomial coefficients and put each ancestor last. Applying the same interleaving across forest components yields the displayed product. This proof obtains the terminal family analytically. The archived run takes no proposed terminal as input.

## Forced propagation at any finite depth

We constructed a binary tree with one spine of d non-root internal sites. Every site holds a. The root and all spine sites also hold b. Every side leaf and both bottom leaves hold only a. The only possible first deletion is b at the deepest spine site. Its parent can lose b only after that edit. Induction gives exactly d forced consecutive losses, one per site up to the root, and a single terminal. Under a stepwise one-new-response rule the first d−1 edits qualify; the last legal deletion has no different-site successor. Binary branching prevents any competing gain from qualifying.

With two identical spines, the deletion order along each remains forced. Every interleaving of the two chains is allowed. There are (d+1)² reachable states, one terminal, and exactly binomial(2d,d) maximal deletion histories. For d at least two the symmetric starting state has two one-response choices. This control shows why uniqueness in the marked fixture cannot be generalized to all preparations.

Exact runs covered both preparations for every depth 1 through 8. At depth 8, a single spine has one eight-edit history. Two spines have 81 reachable states and 12,870 sixteen-edit histories to one terminal. Every edge was replayed through the archived atomic worker and its receipt checker. These controls supply the tree and initial label pattern. They demonstrate propagation on existing connectivity. [Depth certificates](results/depth.json)

## Reproduction and status

The exhaustive small check covered every increasing parent array on one to four sites, palettes of one to three named labels and every valid full-root assignment, including unary sites and repeated label supports. Across 1,052 indexed starting states there were 3,326 state–terminal pairs and 69,479 maximal deletion histories (including empty ones). The independent formula reproduced every endpoint and multiplicity. Direct recomputation of all newly enabled edits agreed with the local theorem for every one of 6,094 signed first moves. Of those, 396 gains and 466 losses had exactly one different-site response. Summing all response identities over those first moves gives 932. [Small deletion census](results/small.json) · [Small causal census](results/causal.json)

The primary experiment was frozen at `b76e987a` before execution. The causal test was frozen at `bab0994e` after observing the two-loss chain and before enumerating second moves after gains. The depth control was frozen at `c2136552` after the local response result and before building the fixtures. The producer computes rooted-subtree signatures over all label permutations. The independent auditor uses a typed incidence graph, exact isomorphism tests and orbit–stabilizer. It checks original parent inputs, complete reachable-state and edit identities, and deliberate corruptions. The registered cap of 50,000 reachable fork states was never approached. This is an unnumbered follow-up to draft PR #189. Independent scientific review remains open. [Replay instructions](README.md)
