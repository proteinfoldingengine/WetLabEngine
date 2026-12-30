# What changes when we reassign the normals?

The [Batch 31 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7937600404) proposed that the **one-to-seven** count survives every allocation within the four rows of the [X1 assignment table](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_SAFE_PREFIX_NONEXTENSION.md). Here is a separate check of the scope of that observation.

A label x deleted at root r ∈ {0,1} has a code S of size eight excluding r. Its normal has dot product one with the root vector at r. In the other distinguished slot s, the table makes the dot product zero if s belongs to S and one otherwise. These assertions only concern categories with r absent. For every nonzero normal in four binary dimensions exactly eight of the fifteen nonzero root vectors have dot product one.

- If s belongs to S, seven indices of S are in the remaining thirteen. Seven of those thirteen have dot product one. Two seven-element subsets of thirteen have between one and seven common members.
- If s is outside S, all eight indices of S are among the thirteen. Six of those thirteen have dot product one. The intersection has between one and six members.

The intersection is exactly the set of destination additions of x elsewhere. The other-label exclusion still uses two copies. The [fixed replay](branch31.json) attains both extremes. This proof leaves the precise frequency of each count, the specific late-order peak and the special early label dependent on the allocation.

A finite check over the 21,450 choices of deleted root, eight-code and allowed normal (ignoring the duplicate copy bit) gives the following. Each count treats allowed normal values as separate cases. It is neither a probability distribution nor a count of full assignments.

| Options | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cases | 92 | 1,638 | 6,720 | 8,750 | 3,780 | 462 | 8 |

```python
from collections import Counter
from itertools import combinations

vectors = (8, 4, 1, 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15)
counts = Counter()
for r in (0, 1):
    for S in combinations([i for i in range(15) if i != r], 8):
        high = 2 * (0 not in S) + (1 not in S)
        for v in range(4 * high, min(4 * high + 4, 15)):
            counts[sum((v & vectors[i]).bit_count() % 2 for i in S if i >= 2)] += 1
assert sorted(counts) == list(range(1, 8))
assert [counts[k] for k in sorted(counts)] == [92, 1638, 6720, 8750, 3780, 462, 8]
```

No new source credit or claim about the next step after an addition follows from this count.
