# The same visible holdings can precede opposite receiver writes in the original v16.53 campaign

In two archived four-leaf runs, every site's holdings agree at the same edit indices for five consecutive frames. At the next edit the original producer removes label 1 at D in one run and label 0 at D in the other. D has the same prior in both. The R-family campaign caller measures the initial rank from the child rows and passes it to the normalizer. That uninterrupted call computes a target assignment, expands the holdings, then contracts to that assignment. Seeing the present holdings misses the retained target. [Original producer](../../../demos/v16.53-four-child-boundary/producer.py) · [Original campaign certificate](../../../demos/v16.53-four-child-boundary/evidence/science/scientific/CERTIFICATE.json.gz)

## Replay and intervention

The four children in campaign order are A, B, C, D. Prepare (A,B,C,D) = ({0,1},{0},{0,1},{0}). The root holds the whole palette throughout. A supplied stock v16.26 cut at C can give either of these inputs to v16.53. Both inputs and their complete normalization paths already appear as distinct R records. The two cuts are a present-day comparison from a common prior. The original archive supplies the normalization runs separately.

| C loses | Entry at C | Measured rank | Zero-based campaign record | Next edit after the common frames | Final four leaf labels |
|---|---|---:|---:|---|---|
| 1 | {0} | 1 | 311 | remove 1 at D | 0, 0, 0, 0 |
| 0 | {1} | 2 | 314 | remove 0 at D | 0, 0, 0, 1 |

The shared pre-cut input is record 317. With three palette labels the corresponding three indices are 2396, 2403 and 2410 (two post-cut records, then their prior). The script compares the original producer's complete 2,863-record output to the decompressed archived bytes, checks their compressed Git blob identity, and runs the original independent path verifier on every one of the 2,351 R records with entry rank one or two. Each of those records passes through the configuration in which all sites hold the full palette. For each fixed (palette size, entry rank) all remaining edits from that point agree across those records. Across the full collection, 1,984 distinct (palette size, visible holdings) keys admit one suffix, 358 admit two, and nine admit three. Including the original rank and whether the run is before the full-palette frame suffices to classify the observed suffixes. [Executable replay](retained_rank_history.py) · [Results and counts](retained_rank_history_expected.json)

Restarting a normalization at the full-palette frame with a freshly measured rank gives rank one in either history. It reproduces the rank-one contraction. A separate intervention exchanges only the return value that supplies the four target palettes between ranks one and two. The executed contractions exchange as predicted. Keeping the old rank guard active makes the producer reject the resulting path, and the independent verifier rejects its wrong endpoint. All unmodified archive paths pass. Across all 48 two-label sibling and palette presentations, the differing terminal site is the last traversed child. Each physical child plays that role 12 times. The number of distinct singleton leaf labels distinguishes the two terminal states in every presentation.

## Why the ambiguity can last arbitrarily long

For any palette of k ≥ 2 labels take A to hold all k, B and D to hold 0, and C to hold {0,1} before the source cut. Cutting one of those two labels gives ranks one and two. In both arms the original producer expands B, C and D in that order. The paths agree when the first addition at C brings it to {0,1}. There are then k−2 further shared additions at C, k−1 at D, and 3(k−1) shared deletions at A, B and C. Counting the first common frame gives exactly 5(k−1) identical consecutive snapshots of *every* site at matching edit counts. The next deletion is at D and differs. The four unit-width assignments used here follow directly from the historical lexicographic minimum at ranks one and two, respectively ({0},{0},{0},{0}) and ({0},{0},{0},{1}); increasing the outer palette adds labels later in the fixed enumeration order to the expansion and does not change those four target sets.

The stock producer and verifier reproduce the count at k = 2, 3, 4, 5, 8, 16 and 32. At k = 32 there are 155 shared frames. For each fixed observation window one can choose k large enough that all holdings in that window, the tree, palette, and edit count agree while the next write differs. The distinction is memory in the normalization program. At the common frame the two ranks require one binary distinction to predict this pair of continuations. Other protocol states, including expansion versus contraction, matter elsewhere in the campaign.

The earlier six-site source comparison was tested independently first. Across 1,440 matched presentations its two normalization paths shared zero complete configurations, so it does not supply this witness. The archive's four-leaf example and the separate [forced-withdrawal construction](FORCED_WITHDRAWAL.md) answer different questions. Here the original caller retains a value from the path's entry. In the withdrawal family, current holdings and the admissible trees suffice to constrain the next write. Independent scientific review is pending.

Run from this directory in a checkout containing the original Python demos and certificate.

```sh
python -B retained_rank_history.py | cmp - retained_rank_history_expected.json
```
