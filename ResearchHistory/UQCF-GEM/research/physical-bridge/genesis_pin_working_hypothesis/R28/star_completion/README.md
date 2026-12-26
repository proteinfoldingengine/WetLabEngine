# STAR-COMPLETION · Is any missing link compulsory?

**No under the remaining graph constraints.** The graph specifies a uniquely definable set of candidate links under the following test. Requiring every such link to exist is an extra closure condition.

Start with the [previous graph](../star_external/README.md) G on 2,976 vertices and remove the 96 partner edges to obtain H. The test receives H alone. It uses unweighted undirected simple graphs and ordinary shortest paths. No partner labels or degree filter enter the test.

## Local criterion

For a nonedge xy, adding xy preserves every distance except that of x and y precisely when every neighbor of x is within distance two of y and conversely. Necessity follows from the new two-step paths. For sufficiency a shortest path using the new edge and at least one adjacent edge can replace those two edges by an old walk of length at most two. Thus no other distance decreases. Equivalently, search for y in the intersection of the closed radius-two balls of all neighbors of x, exclude x and its neighbors, and test the reverse condition.

## What is unique?

Among 4,416,432 nonedges of H, precisely 96 pass. They are pairwise disjoint and coincide with the original deletions. In G none pass. An all-pairs check finds the same 4,426,704 unchanged unordered distances and exactly 96 decreases from three to one upon adding all candidates. This compares every vertex, including those outside the earlier 192.

For any subset, replace just its chosen distances by one in the metric of H. In each triangle at most one side changes, since candidates form a matching. The resulting triangle is therefore a triangle of H or of a valid single addition. This metric is realized by the augmented graph. Each edge has metric length one so no path beats the metric, and old shortest paths or the new direct edges attain it. Conversely any added matching preserving all distances except those of its added edges must use only passing edges. Indeed, for a candidate xy and any old neighbor z of x, zy cannot also be in that matching, so its old distance must be at most two, and similarly in reverse.

Consequently **2^96** matchings, including the empty one, satisfy this preservation condition. Exactly one is inclusion-maximal. If all original independent row and label permutations must remain symmetries, only empty and full survive because they act transitively on the deleted edges (choose the large row and order the three singleton labels). Even full H-automorphism invariance leaves both, since the criterion is intrinsic to H. Maximality, a nonempty symmetric addition, or the original rule to include every admissible toggle would select the full set. None is entailed by preservation alone. If the entire original toggle rule is retained, the links are present by definition. No graph update, physical event, or elapsed time follows.

Run python verify.py in Python 3.10+ and compare with REPLAY.txt. The exhaustive search checks the graph and the two extreme completions. The subset count is proved, not exhaustively simulated.
