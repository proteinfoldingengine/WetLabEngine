# STAR-EXTERNAL · A distinction between relationships without an event

In the [restricted star](../star_192/README.md), an endpoint's relation to other existing pairs distinguishes it from its partner. A physical response or separate record does not follow.

## Recover the pairs from adjacency

Enumerate four nonempty subsets of four labels with hitting number at least three. A graph edge toggles one membership. Among 2,976 vertices, select those with seven neighbors and 21 vertices at shortest distance two. This selects exactly the earlier 192 by exhaustive enumeration. Each has exactly one selected neighbor. The induced graph is 96 disjoint edges. The selection criterion uses the previously observed counts, not an assertion that this subset is the only natural subset.

Write A for the endpoint with 48 vertices at distance three and B for its partner with 46. For a different pair Q, use minimum full-graph distance from x to either endpoint of Q. Paths may pass through the source partner. This convention ignores the order within Q. It does not change the graph or contract the intermediate vertices.

## Exact result

For every source pair, among its other 95 pairs, 54 are nearer A, 36 nearer B, five tied. Adjacent sources can differ by at most one. Thus 90 distinctions survive erasure of target orientation. No individual target must be chosen. In particular the three nearest other pairs have distances (3,2) from (A,B), with no closer others. Even the unordered distance histograms therefore differ. The sign reverses for many targets, so there is no uniform advantage.

To see the nearest counts, write A as (a,b,c,abc), B as (a,b,c,abcd), using letters for singleton supports. Distinct selected pairs with a different large-row position require at least four incidence changes. With its position fixed, two different singleton assignments cost at least two changes. At cost two only one singleton can change, and it must take the unused label d. B allows all three replacements by adding d and then dropping the old singleton label. Each intermediate still needs three hits because its three small rows are disjoint. A cannot end at a different A with just those two changes since its large row must also change. Reaching another B costs at least three from A, attained via B. No different A lies at odd distance from A by parity. This proves the minimum and multiplicity given the enumerated family.

## Limits and controls

Every whole-graph automorphism preserves the selected set, the matching and the nearest-other-pair distance, so cannot exchange A and B. Removing the surrounding graph leaves 96 isolated edges with independent endpoint swaps. The distinction depends on the ambient constraints. The numerical 48 versus 46 difference alone is not a proof of the external counts. They are a separate property of this graph. Distances are static invariants, not an operation, causation or time. The graph with no events retains all these relations. Identity preserves them simultaneously. A constant auxiliary record is consistent if one is appended without any coupling. No independent receiver or new record is forced.

Run python verify.py (3.10+) and compare [output](REPLAY.txt). The verifier checks every source and target, and checks the shortest-distance recurrence. The 9,120 ordered comparisons are exact symmetry-related cases, not independent experimental trials.
