# Why three events can still fail on the short-path family

The [three-event test](../MIXED.md) is sharp for the long-layer family. Consider instead the [short-path family](README.md) with no degree colors. Count unlabeled subsets carrying both E, the direct edges, and R, the full graph’s strict reachability relation restricted to that subset. **All joint counts still agree through k, and some count separates at k + 1.**

## Proof

Remove the common root temporarily. Reachability adds just the missing source-to-sink comparabilities within each block. Neither graph has a relation between blocks. Connectivity here ignores directions and uses the union of E and R.

Fix a connected joint pattern on h vertices with 2 ≤ h ≤ k. Its copies each lie in one block. Compare the two matchings on a block with m = 2 + i special intermediates. Only subsets containing the two endpoints of some changed edge can contribute to the difference. Thus at most h − 2 special intermediates occur. For any fixed subset of ordinary vertices and j selected special intermediates, the joint type depends on j alone once the ordinary vertices and matching are fixed. In particular R continues to contain all four source-to-sink comparabilities regardless of which intermediates are selected. There are choose(m,j) choices. The difference is therefore a polynomial of degree at most h − 2 in m.

The alternating sum with weights choose(k − 1,i) is zero, since this is a finite difference of order k − 1 of a polynomial of strictly lower degree. Singletons agree by size. For disconnected patterns, multiply the individual counts of their connected components and sort ordered placements by the joint type on their union. Overlapping placements use fewer vertices. Disjoint placements with edges or comparabilities between components have fewer components. Subtraction by induction on size and then component count leaves the desired count times the product of the factorials for repeated component types.

Restoring the root preserves equality since it has both relations to every other vertex and none back. Forgetting R recovers the direct-edge counts. The k + 1 witness in the original proof therefore still separates.

## Why the colors matter

With the root present, the unique block at i = 0 has a source with (incoming, outgoing) degree pair (1,6) and a sink with pair (7,0). All other source outdegrees are at least seven and all other sink indegrees are at least eight. There is a direct edge between these two distinctive vertices in A alone. Thus a two-vertex pattern with these colors distinguishes the short-path pair. The labeled degree table alone agrees across the graphs. What changes is whether a counted edge joins those degree classes.

[Replay](mixed_depth.py) · [Output](mixed_depth.txt). The separate coordinator check counts all joint types to k + 1 for k = 2 and 3. A zero in the sizes column means no exhaustive joint census was attempted at that size parameter. The order, degree, colored edge and witness checks extend to k = 6. The proof applies to every k ≥ 2.
