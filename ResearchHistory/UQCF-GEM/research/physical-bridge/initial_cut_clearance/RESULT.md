# The first edit can be a genuine source cut whose later clearance depends on one receiver

On a prepared 27-site Path-A tree, the original v16.53 worker's first membership edit deletes an initially held label 2 at source 16. Later, at a native deletion guard, its full state and that of a single-cut omission agree at 26 of 27 sites. The sole differing leaf determines whether the worker writes that same physical 2 there. Both complete paths verify. This removes the preliminary expansion and closed prefix of [#218](https://github.com/proteinfoldingengine/WetLabEngine/pull/218) from the factual launch.

The ordinal input still matters. An additional 27-site preparation makes the entire initial state isomorphic to the later guard as an unordered ranked holding structure, fixing the physical source, both receiver leaves and the cut label. The original worker deletes that label in the first state and adds it at a receiver in the second. A single-valued, relabeling-equivariant next-edit rule on those data alone cannot require both stock transitions.

## First-edit preparation and causal comparison

The outer root H=0 has children 1,2,U=3,V=19. The first two are leaves. U has three ternary stars K (roots 4,8,12 with three consecutive leaves each) and binary S=16 (leaves 17,18). V's two children are ternary T=20 (leaves 21,22,23) and binary B=24 (leaves 25,26). Cover ranks at H,U,S,V,T,B are 2,1,2,2,2,2. All three K stars have rank three. Thus T alone has the original rank-two ternary anchor. The identity presentation is physical order within each child list and palette (0,1,2,3).

| Sites | Initial holdings |
|---|---|
| H, V | {0,1,2,3} |
| Outer leaves 1,2 | {3} |
| U, three K roots, S | {0,1,2} |
| Leaves of each K in order | {0}, {1}, {2} |
| S leaves 17,18 | {0}, {1} |
| T and its leaves | {0,1} at T, then {0}, {1}, {0} |
| B and its leaves | {2,3} at B, then {2}, {3} |

1. All first child calls inside U are already compact below their roots. U's first expansion has no bits to add. Its only root edit trims 2 at S, which has no descendant holding 2. This is the first physical edit of the whole call. It preserves all cover ranks, and it is the only whole-object exact deletion available initially. Ten exact additions are also available. H's next branch contains the first anchor, which reads physical 0 at (21,23).
2. The comparison suppresses just this deletion on its actual first-U boundary. The unmodified factual path has 63 edits and the held-bit control has 61; both pass the historical independent verifier to the same canonical endpoint. In the held arm the first anchor reads the same pair and label at frame 0. The comparison changes no downstream target or choice.
3. H aligns U to {1,2,3}, clearing physical 0 into 3 below U in both arms. On U's next visit S holds {1,3} following the cut and {1,2,3} following the omission. Its two-leaf disjoint operation compacts the leaves to its first two roles. U then restores 2 at the factual source. At the next deletion of 3 the two whole holding tables agree except at leaf 18.

| Native guard at frame 60 of each arm | S=16 | Leaf 17 | Leaf 18 | Actual continuation |
|---|---|---|---|---|
| First-edit cut | {1,2,3} | {1} | {3} | Add 2 at 18, remove 3 at 18, remove 3 at S |
| Held original bit | {1,2,3} | {1} | {2} | Remove 3 at S |

The guard computes which labels occur at S's proper descendants. In the factual arm it finds the outgoing 3 and the unique spare 2. In the held arm 3 is absent at both descendants. No cross-label correspondence or added reader is used by the worker. The record is transient. Both endpoints agree. A separate unmodified run with 2 initially absent at S adds 2 there as its first edit and immediately removes it. From that deletion its path equals the focal post-cut suffix. Thus the receiver's later state cannot identify whether the cut operand was initially present. [Original guard and clearance](https://github.com/proteinfoldingengine/WetLabEngine/blob/13a62aac997b7e28a0adb6a270d16b3677974f57/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L35) · [Original two sweeps and lift](https://github.com/proteinfoldingengine/WetLabEngine/blob/13a62aac997b7e28a0adb6a270d16b3677974f57/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L212).

**Presentation dependence on this input.** Of 96 presentations (all 24 global palettes, both S tip orders, both leading H leaf orders), 32 execute the specified first-lift deletion of physical 2 at S. It is the very first edit in eight. With that one bit held, eight of the 32 exhibit a later decision flip with precisely one receiver different. Four flips occur at site 17 and four at 18. Two presentations have both the first-edit cut and the receiver-only switch. The identity palette with S's tips reversed still has the switch, now at leaf 17, but its cut is edit 5. Each of the 96 factual and 96 initially vacant full calls, and all 32 eligible omission paths, passed the stock verifier. These 96 are a specific sweep on the 27-site tree.

## What activates the two different operations?

At the factual late guard of this new example the only exact deletion anywhere is again removal of **2 at S**. It would leave S at {1,3} with singleton tips {1},{3}. This already satisfies nesting, all cover ranks, and the local compact widths. The actual stock worker instead adds 2 at leaf 18. Choosing the unique exact deletion everywhere would get the launch right and the later interaction wrong. Its alternate endpoint is locally compact; its palette differs from the stock ordered target. This is a different late guard from #218.

A second, prospectively registered preparation tests the stronger holdings-only claim. Keep every row outside V fixed. Inside V initialize each row to the inverse image of its identity canonical row under the label permutation f(0)=1, f(1)=3, f(2)=2, f(3)=0. This changes the first anchor's shared label to 3 on the same pair and makes V do additional work. The factual first edit is still the genuine source contraction, and at the later guard only leaf 18 differs from the omission. The two paths have 111 and 109 edits; both guards are at their respective frame 108.

Let the vertex permutation exchange the second and third leaves of each K star: (6,7), (10,11), (14,15). It fixes every other site. Together with f it maps all 27 **initial** holdings exactly to all 27 factual holdings at frame 108. It preserves the rooted parent relation, every rank, physical source S and both physical receiver sites. The distinguished cut label 2 stays 2. The same proposed map on the original V preparation fails at six sites, all in V. The exact one-step menus map bijectively in the changed preparation: ten additions and the sole deletion at each boundary.

If F on these unordered data selected the next primitive equivariantly, applying this isomorphism to the first edit would give F at the later guard. The first edit is removal of 2 at S, and its image is the very same removal. The worker's next edit at frame 108 is addition of 2 at leaf 18. They differ in sign and physical site. This excludes exact deterministic reproduction of both choices from the stated unordered data even with S, both named tips, and 2 distinguished. The comparison map is external proof evidence only. The factual worker never uses it. Full ordered program inputs, call phase, additional retained fields and different laws remain outside this obstruction. The result strengthens the [closed-prefix observation on #218](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7299921450) to two physically distinct tables on a path whose first primitive really is the source cut.

## All 165,888 presentations of the #218 object

Return to the original 18-site holdings, where the entering U palette A is {0,1}. Every presentation was executed with the unchanged worker and historical verifier. A separate physical-set implementation reconstructed the signed path and peak for every presentation and checked the outcome. Permutations are counted with physical site identities retained; these are presentations of one physical input.

| Outcome of the second-U deletion at S | Presentations |
|---|---:|
| Clearance returns the label cut at S before the first anchor | 4,608 |
| Clearance returns the label cut at S after the first anchor | 13,824 |
| Clearance writes a label initially absent throughout U | 36,864 |
| Clearance skipped | 110,592 |
| **Total** | **165,888** |

**Derivation.** Write the global palette in priority order (a,b,c). V's outer row uses all three. If both singleton H siblings precede U, the lexicographically first admissible H allocation assigns each singleton a, forcing U to {b,c} to maintain rank two. Otherwise U can take its earliest two roles {a,b}: a singleton still to be assigned can differ from the other singleton. V's position cannot affect this allocation. Before H's lift, S and its two tips carry the first role of A, and U's proper union is A. This depends only on U's rank-one compact return and S's width one. Internal child orders affect edit sequences but leave these operands fixed.

When U's target is {b,c}, the later clearance returns the earlier cut label b precisely if A={a,b}. The H lift clears a into c, and the late S guard then clears c into b. Otherwise S already has b at that guard. When U's target is {a,b}, S already has a except if A={b,c}. In that case H clears c into a elsewhere, S keeps b, and the late guard writes a at both tips. The incoming a was absent throughout U initially and was never removed in its first lift.

Among 24 H orders, eight place both singletons before U. In just two of those eight U also precedes V, hence its cut precedes the original anchor. Of six palettes, two have A={a,b} and two have A={b,c}. For the 144 H/palette combinations the four counts in table order are therefore 4, 12, 32 and 96. Multiplication by 1,152 internal presentations (24 U orders, 2 B orders, 2 S orders, 2 V orders, 6 T orders) gives the table. The independently reviewed #218 stock-history equivalence applied to its stated outer positions. Extending it to all child orders would incorrectly include the initially absent-label mechanism.

## Verification and scope

Run `python3 -B replay.py > paths.json` followed by `python3 -B independent.py > results.json` in this directory. The original registered 1,295-case union of factor sweeps was completed first. After establishing the factorization, both programs also processed the full 165,888-product. Each historical path was checked for admission, primitive adjacency, rank excursion and ordered endpoint. Full signed physical edit bytes and verifier peaks are compared through separate SHA-256 streams for each H order. For the new search the scripts also match compact signed witness sequences and independently enumerate exact one-step menus by flipping every nonroot incidence. Three corrupted evidence controls are rejected. Shared fixture code specifies physical inputs, presentation order and workload distribution only.

**Genesis Pin status.** A single uninterrupted inherited execution now starts with the contraction itself and later consumes its consequence on one physical receiver. Both actual edit and read are present on the same object. The invocation, ordered target allocation and choice of continuation still depend on supplied structure. The isomorphic states pinpoint two opposite continuations any proposed intrinsic activation mechanism must distinguish.
