# Recovering the carrier of the only legal loss from transported originals

The registered inverse problem varies the underlying tree while holding the named membership history fixed. It complements the [fixed-tree experiment](RESULT.md), which changes the past transport on one tree. Here a provenance record resolves an ambiguity about an existing carrier. Both preparations and their tree realizations are supplied to the forward workers. [Registered question](PLAN.md)

## Inverse of a monotone P1 history

Start with one original at each occupied site of each role. Consider a sequence of losses with nested, nonempty rows throughout. For role z let π_z(v) be the current site holding the unit that started at v. It is the deepest retained ancestor of v, counting v itself. A candidate parent u of v must contain v's roles at every frame. For every z initially present at v, two local conditions follow.

- If v retains z, its parent also retains z, hence π_z(u) = u.
- If v has lost z, its first step towards its owner is through u, hence π_z(u) = π_z(v).

Conversely, take observations for which the fixed originals are precisely the retained incidences. On any rooted tree satisfying row nesting and these constraints, following the parent of a displaced original preserves its predicted owner until a retained site is reached. The retained site maps to itself, proving that the predicted assignment is the actual P1 projection. In particular, if one receiver's fiber contains only itself and one displaced original, the donor was its direct child. Any intervening site would also have held z initially by nesting and would belong to the same fiber. [Inverse code and native receipts](recover.py)

## Two trees with the same full sequence of holdings

Use sites in the order R, A, B, U, V, S, T, J, K, X, Y. The initial rows are xytr, xyt, xyt, xyt, xt, xy, xy, xt, xt, xy, xy. Both trees put A and B below R, S and J below A, T and K below B, and X and Y below U. The two trees swap which parent receives U and which receives V. Apply losses S:y, T:y, X:y, J:x, K:x, Y:x, U:t and V:t. The final rows are xytr, xyt, xyt, xy, x, x, x, t, t, x, y.

Every named rank at every membership frame agrees across the two realizations. The ranks can rise during the preparation. Every named site and role also has the same anonymous original-unit count at the endpoint. The only differing custody entries are the owners of the t originals born at U and V. A and B each receive one of them. The parent with U has every role backed by its children. The parent with V can lose y and sends exactly two original y units to R. The resulting state has no legal loss. All eight preparatory steps and the terminal primitive pass the historical v16.26 verification. All 40,320 orders of the eight preparatory losses are legal in both trees, as checked on the 256 subset states and 1,024 directed transitions. Equality of anonymous counts is an endpoint control. A recording of each intermediate count can also distinguish where a single tracer went. [Counts, receipts and ranks](recover.json) · [Order check](local.json)

| Observations used, in addition to named membership and tree constraints | Compatible trees | Source of sole legal loss |
|---|---:|---|
| Current counts of original units at every site and role | 24 | A in 12, B in 12 |
| Same counts and named rank history for the stated order | 12 | A in 6, B in 6 |
| Counts on single roles and on all two-role intersections | Two classes of 12 | A throughout one, B throughout the other |
| Individual original-owner map from either prepared tree | 1 per map | Opposite sources in the two arms |

The tree class has child degrees 0, 2, 3 or 4. The root is identified by its unique full row. A separate enumeration generated 6,780 candidates satisfying the structural and necessary internal-site constraints, then tested anonymous counts directly. It recovered the same 24 trees. Eight two-unit fibers fix eight named edges for either full map. Completing the remaining edges under the tree constraints gives one realization, also obtained by the general inverse. [Independent census](challenge.py) · [Output](challenge.json)

## Which part of the record suffices?

On each actual intersection of role holdings, start with unit sources and apply the archived v16.23 P1 map to the terminal intersection. The singles all agree. At both candidate parents the x/t grade is 3 and the x/y grade is 2. The y/t grade is 2 at the parent with U and 1 at the parent with V. Across all 24 trees this distinguishes the source of the sole legal loss without distinguishing every edge. Intersection here means shared physical sites of two domains. No cross-role pairing of displaced units is required. [Intersection test](overlap.py) · [Exact classes](overlap.json)

A separate parent-local read transports birth-row membership indicators. It also diagnoses the eligible loss in all 24 trees and passes 528 site/role recodings across the two example arms. Its limit is explicit. Adding y to V with zero grade leaves the predicted parent's local record and all named ranks unchanged, yet V now holds y, blocking its parent's y deletion. After only V loses its tracer, two locally indicated losses commute and either can occur first. Thus the decoder has neither general legality nor a universal launch rule. [Local test](local.py) · [Counterexample](challenge.json)

Finally, run the original v16.53 normalizer on each supplied tree over 48 presentations. All 48 per arm open with a gain. None performs the sole entry loss as its first original-carrying move. In 24 presentations per arm it eventually executes that loss with a positive packet. A unique admissible deletion on a reconstructed carrier is therefore consistent with different actual behavior under the signed dynamics. [Worker replay](stock.py) · [Results](stock.json)
