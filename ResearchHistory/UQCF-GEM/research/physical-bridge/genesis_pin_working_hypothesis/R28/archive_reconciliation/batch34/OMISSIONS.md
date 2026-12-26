# When two labels cover the root

Batch 33 treated a common label or pairwise disjoint center sets. This fills the root-value-two case for **any** d ≥ 2 stars, completing the three-star case alongside the earlier extremes. No general classification of deeper arbitrary branching is claimed.

## Statement

The root carries k ≥ 2 labels. Each of its d children is the center of a star with mᵢ ≥ 2 leaves. Write Aᵢ for the center set. Each leaf carries a nonempty subset of its center set. Let hᵢ be the fewest labels meeting every leaf at center i, with 1 ≤ hᵢ ≤ min(mᵢ,k). The root value r is the fewest labels meeting every center set. A move changes one nonroot membership, preserving these set constraints.

At r = 2 write Dᵢ = K minus Aᵢ, cᵢ = k−hᵢ and C = Σ cᵢ. A globally packed star has mᵢ = hᵢ = k. There are p such stars.

| Condition | Exact endpoint classes |
| --- | --- |
| C < k | Profile unattainable |
| C > k | Only the leaf bijections of globally packed stars matter. Count (k!)^p. |
| C = k | Fix the partition of the omitted labels into ordered parts of sizes cᵢ. Also fix the leaf bijection at every center with mᵢ = hᵢ. Count k! / ∏ cᵢ! multiplied by hᵢ! for each such center. |

An allowed set specifies where temporary departures in these minima may occur, with at most one unit in total. Globally packed stars whose bijections differ must each be allowed. With slack this is sufficient. At equality, if the allowed set contains the root or a center with hᵢ ≥ 2, matching all forbidden globally packed bijections is sufficient. Otherwise only exact paths are possible.

## Attainment and partitions

Each center omits at most cᵢ labels. No label can hit every center, so every label is omitted somewhere. Hence C ≥ k. Conversely assign each label to exactly one omission set within capacity. No set can hold k since hᵢ ≥ 1. Labels in two different nonempty parts together hit all centers, and none does so alone. Use a surjective singleton coloring of the leaves in hᵢ labels of Aᵢ at each center. This realizes the profile.

Starting anywhere with r = 2, expand center sets by erasing duplicate omissions one by one until every label is omitted exactly once. A common label still cannot appear, and the previous hitting pair still works. Inner profiles are unchanged. At C = k the omissions must already form a partition filling every capacity. No exact center edit is possible. The [v16.43 star classification](../batch33/README.md#source-register) within each fixed palette gives the listed bijections and counts, including the trivial one-label case.

## Moving an omission with slack

Suppose C > k. In a partition, transfer label x from omission part i to part j with room. First prepare the receiving star to omit x. Its palette has more than hⱼ labels, so v16.43 allows exact normalization of its leaves onto hⱼ labels avoiding x. Now drop x from Aⱼ and add it to Aᵢ. For the intermediate double omission, if the other labels occupy at least two omission parts, choose one from each of two such parts. They still hit every center. If the other labels occupy just one part, it can be neither i nor j since neither part can hold k labels. Then x and any other label hit all centers. There is never a common label.

Transfers connect all partitions within capacities. Regard each part as cᵢ positions with at least one empty position in total. Swapping two occupied positions takes three transfers via an empty position. Moves within one part leave the partition unchanged and may be suppressed. This realizes any desired allocation.

At a common allocation, stars with palette size greater than hᵢ or with more than hᵢ leaves have exact-connected fibers. A locally packed star with mᵢ = hᵢ < k and |Aᵢ| = hᵢ can temporarily export one omission into a spare position elsewhere, expand to hᵢ+1 colors, rearrange its singleton bijection exactly, and return the omission. Any needed preparation of the helper star can be reversed after its palette is restored. Globally packed stars have no omission to export. Their bijections are fixed under exact moves. This proves both directions.

## Permitted unit deviations

A globally packed bijection is rigid while its own hᵢ stays fixed. If permitted, change it by serial four-edit transpositions at that center alone, keeping its palette unchanged. Perform these corrections first. The remaining globally packed bijections now match.

At C = k, if the root may depart, expand all center sets to K. The root value can fall only to one. Join the inner configurations exactly on K, which is possible because the globally packed bijections match. Reverse the target expansions.

Alternatively let a center j with hⱼ ≥ 2 depart. At each endpoint contract leaves of j to singleton colors from a minimum cover, retaining hⱼ. Merge one color into a second color using doubletons before dropping the old memberships. The other hⱼ−1 colors keep singleton witnesses. Only the local value can drop, by one. The center set itself can remain unchanged. The modified profile has capacity C+1, hence slack. Connect the modified endpoints exactly, then reverse the final preparation. No new globally packed star is created.

If only centers at value one may depart, they cannot decrease and an increase would leave total capacity below k with r still two. Thus no unit excursion is possible. In particular, at k = 3 with three two-leaf stars and h = (2,2,2), 48 exact classes interconnect using the root alone or any single center alone. There is no uniquely necessary helper in that case.

[Finite checker](omissions34.py) · [Results](omissions34.json).
