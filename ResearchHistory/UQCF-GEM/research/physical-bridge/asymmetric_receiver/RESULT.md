# Unequal branch widths fix the receiving branch whenever the cut label survives below the source

In this eleven-site preparation, the same original worker delivers physical label 2 to branch 4 in every presentation in which the pre-anchor source cut occurs and a proper source descendant retains the label at return. The narrow sibling never receives it after that cut in those runs. The two grandchildren can exchange the final receiving role. Branch delivery is conditional on occurrence, and the branch itself reacquires the label. Its receiving grandchild makes a first acquisition.

## Complete registered comparison

The input rows at physical sites 0 through 10 are all six labels, {3}, {0,1,2}, {0}, {0,1}, {4,5}, {4}, {4}, {5}, {0}, {1}. The root has children 1,2,5. Source 2 has a narrow leaf 3 and branch 4 with leaves 9 and 10. Site 5 has leaves 6,7,8. The local hitting ranks at 0,2,4,5 are 3,1,2,2. The source has rank one because its children share label 0. Branch 4 needs two roles because its two leaves have disjoint holdings. This asymmetric input is prepared. [Prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/0d83ff211f8c9acfb26bf9abba8c68d7dc88a38c/ResearchHistory/UQCF-GEM/research/physical-bridge/asymmetric_receiver/CONTRACT.md)

| Outcome on the focal tree | Presentations |
| --- | ---: |
| All root, source, wide-child, ternary and palette orders | 103,680 |
| Label 2 trimmed at the source before the first ternary read | 17,280 |
| In this cohort, no proper source descendant retains label 2 at outer return | 16,992 |
| Final holders below the source are 4 and 9 | 144 |
| Final holders below the source are 4 and 10 | 144 |
| Any other nonempty set of final holders in the cohort | 0 |

These counts measure enumerated orders. The earlier nine-site result had two equally wide singleton tips, either of which could be the sole receiving branch. The preparation here changes both the source profile and its descendant holdings. The argument below specifies how these differences enter the operation. [Earlier result](https://github.com/proteinfoldingengine/WetLabEngine/pull/213)

## Why the branch stays fixed

1. Child normalization preserves its own root. The outer worker trims the surplus source label after the source child returns. Source width is two. Thus label 2 is trimmed exactly when it is last among the three local labels 0,1,2. Half the outer orders put 2's branch before the ternary branch. These conditions give 103,680 × (1/3) × (1/2) = 17,280. The source contraction is the only legal union-preserving deletion in the initial focal table, but the stock call expands and trims descendants first.
2. Outer disjoint transport assigns contiguous palette blocks of widths 1,2,2. In this cohort the global position of label 2 is at least third. If the source comes first, its two final positions exclude label 2. A positive endpoint therefore requires outer order (1,2,5) and label 2 in the third global position, immediately following labels 0 and 1 in either order. There are 2 source orders × 2 wide-child orders × 6 ternary orders × 2 orders of the first labels × 6 orders of the remaining labels = 288 such cases.
3. In every positive case the label takes the **second** compact role of the rank-one source. During preparation of the compact child roles, the stock worker expands the local palette and each child retains its width's prefix. The narrow child uses only the first role. The width-two child uses both. The second role is therefore present only in the wide branch and one of its leaves, regardless of the order in which the two source children were presented. Outer replacements copy the live donor footprint and then clear the donor; disjoint slot exchanges preserve which footprint a slot represents. When the second role receives the cut label, the existing helper writes to the source, the wide child and the grandchild which holds that role. The stock worker uses actual donor membership at the write. [Inherited width, replacement and child rules](https://github.com/proteinfoldingengine/WetLabEngine/blob/e00fa4a119eb897cf5f6c6f2c16f87183e1fdf8b/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py#L19-L154)
4. At the width-two child the two terminal slots go in local leaf order. Reversing that order can exchange the receiving grandchild. All 288 positive runs retained the post-cut label continuously at site 4 and one grandchild. In each, site 4 held and lost label 2 before the source trim. Neither narrow-sibling writes after the trim nor earlier holdings at the eventual receiving grandchild occurred in these positive runs.

## The focal guarded write and its history control

In the identity presentation, the narrow sibling first gains label 2 at edit 2 and loses it at 5. Branch 4 first gains it at edit 3 and loses it at 6. Edit 7 is the actual outer cut of label 2 at source 2. The original ternary read then sees label 4 at leaves 6 and 7 on its disjoint branch. At frame 49, a stock replacement tests the vacancy of physical label 2 in the source subtree and reads donor 3 at physical sites 2,4,10. It adds label 2 there at edits 50,51,52. Site 10 acquires it for the first time. The run finishes at frame 65.

Omit only edit 7 and continue the worker. All 42 intervening primitive edits agree; each corresponding table differs by the source bit only. The same focal helper rejects its occupied destination before writing. As an admissibility control, retain the bit throughout that interval and omit its re-addition. This gives a 63-edit path with the same start, endpoint, verifier peak (1,1,1), and identical holding words at every non-source site. It rejoins the stock table before the write to site 4. The alternate path is verifier-admissible and is refused by the stock guard. These histories bound what the receiving sites can infer about the cut. Ordered transport, the initial invocation and preparation remain supplied.

## What the rows determine

Under inherited nesting, the full root, and internal arities two or three, sites 1,2,5 must be root children and saturate it. Site 4 must attach to source 2. The singleton-4 rows 6 and 7 cannot parent one another without introducing a unary site; both attach to 5, as does 8. The two singleton-0 rows 3 and 9 and singleton-1 row 10 must attach at 2 or 4. Exactly one of the three attaches at 2 alongside 4: attaching zero at 2 yields a unary source, and attaching at least two there leaves site 4 unary or gives source 2 four children. There are three compatible parent maps. Two realize the focal local ranks: the narrow leaf must be one of the two singleton-0 sites for branch 4 to have rank two. Swapping sites 3 and 9 maps these two ranked trees and all their presentations into one another without changing the numerical indexed input under the corresponding traversal. Site 4 is the same physical child under both. The 103,680 count is for one representative, with the other covered by this bijection. All three parent maps, including the rank-mismatched control, are recorded.

The conclusion is an order-independent **branch identity conditional on retained delivery** in this family. It does not supply an order-free launch, guarantee delivery in all presentations, or make the first anchor consume the source vacancy. Holding words at the branch and the receiving leaf still do not certify the event. The structure distinguishes a receiving branch more finely than in #213; the remaining leaf choice, historical identifiability and operation initiation are separate obligations.

## Reproduce

The original worker generated the full physical endpoint digest and retention counts. An independent implementation reconstructed the cohort and all endpoints using widths and palette positions, reconstructed all three compatible parent maps, and checked every frame of the focal stock and cancellation paths. It also rejected five altered records. Run the following from this directory.

```sh
python3 -B replay.py > /tmp/asym-paths.json && cmp paths.json /tmp/asym-paths.json
python3 -B independent.py > /tmp/asym-results.json && cmp results.json /tmp/asym-results.json
```
