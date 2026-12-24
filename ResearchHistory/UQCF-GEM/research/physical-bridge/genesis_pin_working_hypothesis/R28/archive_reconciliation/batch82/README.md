# Batch 82 · When do finite pattern counts certify protection?

For finite simple directed acyclic graphs, bounding both total degree and directed path length makes protection decidable from a fixed size of unlabeled induced pattern counts. The counts determine the minimum number of vertex losses that can break any surviving relationship, without identifying which vertices fail.

## A sufficient size

Let D bound incoming plus outgoing degree and L bound path length in edges. For D ≥ 1 it suffices to count induced directed patterns up to

    K = 2 + sum over i = 1,...,L−1 of D (D−1)^(min(i,L−i)−1).

Use 0^0 = 1, empty sum zero. Edgeless graphs need no test. For D = 3 and L = 2 this gives five vertices. This is an upper bound. No claim of optimality. Unlike [Batch 81](../batch81/README.md), both bounds are fixed as networks grow. Only the census and bounds are supplied.

For reachable x,y lacking a direct edge, form the closed interval of x,y and every vertex on a directed path from x to y. Every interior vertex has a longest path from x of length i and a longest path to y of length at most L−i, by acyclicity. There are at most D(D−1)^(i−1) possible endpoints of paths of length i from x, since every later vertex already uses one incident edge. To count the same layer backwards when i > L/2, the remaining path lengths can vary. Instead assign each interior vertex to its exact longest forward distance if this is at most floor(L/2), and otherwise to its exact longest backward distance j ≤ L−floor(L/2)−1. The two sums yield K. Common endpoints account for the extra two vertices.

## Recover the full intervals

Keep each induced type F with a unique source and a unique sink, no direct edge between them, and at least three vertices. In a finite DAG every vertex of F is on a path between these endpoints. Every occurrence therefore belongs to exactly one full interval with those endpoints. Let C(F) count all occurrences and N(F) count full intervals of that type. For each larger eligible type G compute b(F,G), the number of subsets inducing F **with the same source and sink as G**. No labels are needed because those endpoints are unique. Then

    N(F) = C(F) − sum over larger G of b(F,G) N(G).

Equal-sized intervals contribute only their whole set. Descending by size from K recovers every N. This works more generally whenever closed intervals of reachable nonedges have a uniform size bound.

## Why this determines protection

Delete vertices and incident links without repair. The first possible failure costs exactly the smallest interior size among full intervals for reachable nonedges, or infinity when none exist. Deleting that interior suffices. Conversely, if a surviving relationship fails, take a saturated chain between its endpoints in the original order restricted to survivors. Some consecutive pair lacks a direct edge or the whole chain would survive. Its entire original interior was deleted. This is the [Batch 77 criterion](../batch77/README.md). Hence a loss budget t is safe exactly when every recovered nonedge interval has more than t interior vertices. This is a global guarantee, not identification of a labeled failure, an internal measurement or a physical law.

[Replay](check82.py) · [Output](output.txt) · [Historical screen](SOURCES.md). Run python3 check82.py with assertions. It enumerates all 33,867 forward edge sets on one through six ordered vertices, including isomorphic repeats. It canonicalizes induced patterns with endpoints fixed, checks recovered interval-size histograms against full reachability and tests the first failure by deletion through budget two. Larger budgets follow from the proof.
