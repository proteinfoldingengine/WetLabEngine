# Batch 81 · Can a fixed pattern size reveal protection?

**No, for counts of unlabeled induced patterns in finite directed acyclic graphs.** Pick any pattern size k ≥ 2. Two networks can match on every such count through k, on the entire labeled reachability relation, on each vertex's incoming and outgoing degrees and on reachability after every single vertex loss. One preserves every surviving relationship after any two losses. The other fails on exactly one pair of losses, for exactly one ordered pair of surviving vertices. The first separating census in this construction is at k + 1.

This is a new mathematical follow-up to [Batch 80](../batch80/README.md). It varies the network with k. It does not extend the 380-event data by adding observations.

## The construction

Let t ≥ 1 be the deletion budget, with t = 2 as the main case. A relationship means a directed path of positive length. After deletion compare the new reachability relation with the original restricted to surviving endpoints. Graphs are simple. All internal vertices described below are distinct.

1. Choose sources a, b and sinks c, d. Give a exactly t private two-edge routes to each sink. Give b exactly t + 1 private two-edge routes to each sink.
2. Give each sink its own chain of k − 1 layers, each of width t + 1. Connect each layer fully to the next and the final layer fully to its sink. Connect a to all vertices in the first layer on the d side only. On the c side the first layer has no incoming edge.
3. In G add a → c and b → d. In H add a → d and b → c. Add nothing else.

There are 4t + 6 + 2(k − 1)(t + 1) vertices. Both graphs are weakly connected. For t = 2 there are 6k + 8 vertices and total degree never exceeds nine.

## What is fixed and what can fail

Every common edge is a cover of the reachability order because there is no longer route between its endpoints. The two added edges in each graph already have indirect routes. Thus the covers are mandatory, while the labeled degrees leave one outgoing slot each at a and b and one incoming slot each at c and d. Both matchings work. Exactly two simple graphs fit this record.

Up to t losses leave a survivor in every long layer and in each set of t + 1 short routes from b. This protects every originally reachable pair of surviving endpoints within a chain, as well as a → d, b → c and b → d. The short routes' individual edges survive whenever their endpoints survive. The only remaining case is a → c. Fewer than t deletions leave a short route. At budget t only removal of all t of its short intermediates cuts every indirect route. G still has the direct edge. H loses just this one relationship. This separates the graphs even by the label-independent property of preserving all relationships under all losses of at most t vertices.

## Why no pattern through k suffices

Count vertex subsets by the isomorphism type of their induced directed graph, retaining direct edges. Here is a bijection on subsets of each size up to k, including disconnected subsets.

- When a subset has no member of {a,b} or no member of {c,d}, use the identity. No shortcut appears.
- Otherwise it has room for at most k − 2 chain vertices. At least one of the k − 1 layer indices is empty on both sides. Take the first such index from the input end. Exchange c and d, exchange the paired short intermediates leading to them for each fixed source, and exchange the two chains strictly beyond that empty index. Keep earlier layers, a and b fixed.

The same index stays empty and the first empty index cannot change. Applying the map twice restores the original subset. The gap prevents any induced chain edge from crossing the change of sides. The asymmetric input from a is either fixed or absent. The shortcuts exchange exactly as required. All mapped vertices also preserve their full incoming and outgoing degrees. This proves equality of every induced census through k, even with those degree pairs as vertex colors. The bijection depends on the subset. It gives no global vertex relabeling.

## The first distinguishing count

Count length-k directed paths whose endpoints also have a direct edge. Each path uses k + 1 vertices, so this count is obtained by summing occurrences inside the unlabeled induced census at that size. Only the two added edges can close a path. For k = 2 the short routes contribute 2t + 1 in each graph. For larger k they contribute zero. Only H closes the long routes from a to d. Its excess is exactly (t + 1)^(k − 1). Thus k + 1 is sharp for this pair. For t = 2 the difference is odd, so a single parity bit selects between the two completions.

This bit is calculated from extra structure. Its existence does not make it available from the common record. A labeled edge list, counts indexed by specific endpoints, or an independently available failure test change the observation problem. The construction supplies a graph family and a definition of loss. It derives neither a preference for resilience nor a physical event, observer, interaction, time or geometry.

## Historical cross-checks

The [screening receipt](status.json) identifies 64 newly screened texts. Three original claims are isolated here for challenge. The models use different observations.

- [Row 1237](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/COUPLED_C3_MISS_RECONSTRUCTION_RESULT.md) counts how many supports avoid each named query of size at most d, with total N known. Below 2^d supports this determines the unordered multiset. The difference of two integer multiplicity tables on absence vectors has vanishing moments. Slicing on a varying coordinate gives two nonzero tables with moments zero through d − 1. Induction from unit positive mass at d = 0 forces positive mass at least 2^d. At equality, even and odd subsets of d + 1 free labels agree because any query omits a toggleable label. In the archived protected example, 16 residual supports plus three fixed roots agree on all 385 nonempty queries through four labels. The five spectators give one miss versus zero. This threshold concerns named queries on sets, a different observation from unlabeled graph counts.
- [Row 1089](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/COUPLED_C3_CAPACITY_OBSERVABILITY_RESULT.md) has a fourth support {d,e} ∪ Z disjoint from a triangle of supports on a,b,c. After hypothetically deleting d, the minimum hitting size is three for every Z. The floor of two is satisfied exactly when Z is nonempty. Granting the legality answer therefore grants the missing bit. The core projection cannot supply it.
- [Row 1083, §2](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/COUPLED_C3_CAPACITY_GAP_RESULT.md) separates a permitted destination from a permitted first edit. For n ≥ 2, the saturated supports {a,cᵢ}, {b,cᵢ} and {f} have pairwise incomparable label footprints. Under the inherited footprint-domination and floor rules no single change is safe, yet five labels suffice at a destination and n − 2 can be freed there. The rules are assumptions in this comparison.

## Replay

Run `python3 check81.py` and `python3 screen_controls.py` with assertions enabled. The [graph output](output.txt) reports exact deletion tests and witness counts. A dash marks an omitted exhaustive subset check. The [historical checks](controls.txt) cover selected finite consequences only. Universal claims rest on the arguments above. The scientific question left open is which distinguishing information, if any, must already be accessible under the allowed operations.

## A second construction with short paths

The same failure occurs even when every directed path has at most three edges. In this second family vertex degrees grow and patterns carry no degree labels. Alternating binomial multiplicities cancel all induced counts through k. A count on k + 1 vertices differs by exactly one. The two constructions bound degree and path length separately. [Proof and replay](depth/README.md) · [Separate review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8037410506).

## Matching each direct link to its place in the order

[Three events suffice in the first family](MIXED.md) when the count also records reachability in the full graph on the same vertices. In the [short-path control](depth/JOINT.md), the counts still agree through k without degree colors. Giving the vertices their degree pairs separates the second family at two.
