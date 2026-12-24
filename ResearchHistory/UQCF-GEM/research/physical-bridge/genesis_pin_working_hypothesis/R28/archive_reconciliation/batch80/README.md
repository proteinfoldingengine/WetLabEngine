# Batch 80 · How much structure reveals protection?

The Batch 79 graphs have 5 and 12 directed triangles. Their parity distinguishes them without deletion. A second pair agrees on every unlabeled induced pattern through three vertices, yet differs in protection. Counting pairs of two-step routes sharing a direct link gives 7 versus 6.

## Minimum for the original record

Use simple directed graphs on the same fixed [380 events](../batch74/events.txt). As in [Batch 79](../batch79/README.md), the intact order requires all cover edges H and permits only edges in the order. Subtract the cover degrees from the recorded labeled degrees. Only 0 and 128 have one extra outgoing edge each, only 255 and 273 have one extra incoming each. Both matchings work and give the same reachability after any one deletion. Thus exactly two graphs fit. A adds 128 → 255 and 0 → 273. B adds 128 → 273 and 0 → 255.

No function of the shared record separates them. One additional binary answer is necessary and sufficient for exact identification in the worst case. Count triples with edges x → y, y → z and x → z. A gives 5, B gives 12. Odd versus even suffices. This counts direct edges, not the common transitive closure. Unlabeled induced counts on one or two vertices agree by size and edge count, so three is minimal in this class.

## Counterexample on the same order

Replace 0 by 1 in both matchings to obtain C and D. The labeled degrees match within this new pair, not across pairs. Each added edge has at least two separate two-step cover routes. Hence all single deletions leave identical reachability within the pair. Removing 221 and 228 eliminates the only intermediates from 128 to 255. C retains that link, D loses the relationship.

For each edge x → z let m count its two-step routes. Covers have m = 0. On the added edges C has 2 and 4, D has 3 and 3. Both have six triangles. In a directed acyclic graph the counts of outgoing forks, incoming forks and two-step paths before excluding triangles are sums over vertices of choose(outdegree,2), choose(indegree,2), and indegree times outdegree. Each triangle contributes once to each. Subtract triangles to get the three induced two-edge counts. Total edge incidences across triples equal edge count times 378, fixing the one-edge count and then the empty count. This exhausts all unlabeled triples.

Sum choose(m,2) over edges. This counts a four-vertex configuration with a direct edge and two distinct intermediate vertices, allowing additional edges. It gives 7 versus 6. It is a function of the unlabeled induced four-vertex census by counting occurrences inside each four-set. Hence four is sharp for C versus D in this class. This is no general upper bound.

## Scope

Both distinctions are intrinsic to the full adjacency structure under relabeling. No events or interventions are needed as designated probes. Neither count is available from the shared record alone. No internal computation, access, physical necessity or preference for protection follows. One bit measures answer size, not measurement cost.

[Python replay](check80.py) · [Output](output.txt). Run python3 check80.py with assertions enabled. Code and data supplement with no new text credit.
