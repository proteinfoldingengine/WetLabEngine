# What the original star continuation can tell a receiver about the opening cut

Dot identified two matched quiet inputs for the live-read witnesses. We tested the prediction directly against already-stored paths and extended the comparison to every opening-trim frame in all eleven archived star domains. A quiet input starts with the exact holdings produced by the active cut. No program is restarted inside either path. The comparison reads two separately indexed paths in the original certificate.

| Active input | Quiet input | States in active / quiet paths | Shared states after cut |
|---|---|---|---|
| 11165 | 101 | 8 / 7 | All 7 in order |
| 11869 | 697 | 16 / 15 | All 15 in order |

## Why all opening cuts have this property

Fix the same star and the same presentation of leaves and labels. In the opening of `normalize`, let $H$ be the first size-$q$ cover meeting every leaf. At each leaf the worker retains the first supported label in $H$ and deletes the other labels in order. Let $S_j$ be the table just after the $j$th opening deletion and $P(S)$ the full ordered list of physical tables emitted on input $S$, including the initial table. Then

$$P(S_j) = P(S_0)[j:]$$

for every frame through the end of the opening trim. The colon in the formula denotes the suffix beginning at index $j$.

Every leaf keeps its chosen element of $H$, so $H$ still covers $S_j$. Deleting memberships can only remove feasible covers. Thus the minimum size is still $q$ and every size-$q$ candidate earlier than $H$ remains infeasible. A separate call from $S_j$ selects the identical $H$ and the identical first retained label at every leaf. Rows already trimmed contribute no further edits. The current row and untouched rows undergo exactly the remaining deletions in the original order. Both calls consequently enter the renaming and color loops with the same table, $H$, rank and presentation. Those loops read those quantities and their own local results. They never consult the accumulated path to choose a write. In the packed case the final `proof_path` likewise receives the same tree, state and target. This proves equality of every subsequent physical state, including any later changes at a receiver. It makes no assumption about other workers or cuts outside the opening trim.

## Archive counts

The compressed original v16.43 certificate contains 74,185 inputs in eleven domains. Of these, 73,429 have an opening deletion. We tested **309,721** active-frame/quiet-input pairs, with **zero mismatches** in either rank or the entire stored suffix. The (4 leaves, 4 labels) domain alone contributes 229,500 comparisons. The code checks the certificate digest, one pure membership loss per opening step, both source indices, rank and every subsequent state ID. The independently counted denominator for $m$ leaves and $k$ labels is $m[k2^{k-1}-(2^k-1)](2^k-1)^{m-1}$, obtained by summing the surplus $|S_v|-1$ over all nonempty rows and all choices of the other rows.

## Consequence for the Genesis Pin

The delayed-cut experiment shows that the original color scan can carry a difference in what a source holds into a later receiver write. This quiet comparison asks whether an ordinary continuation can tell *how* the source came to hold that value. For every opening-trim frame, an input that already has those holdings produces the same later sequence at every leaf. The archive's full source-indexed path still records the earlier deletion. To use that earlier occurrence, a native consumer would have to receive a distinction that survives this comparison. The result resolves the quiet comparison for this star worker only. It leaves the original ternary anchor and an internally selected launch open.

Run `python3 -B star_quiet_archive.py` and compare stdout with `star_quiet_archive.json`. A different file location can be passed as the first argument.

[Original star worker](https://github.com/proteinfoldingengine/WetLabEngine/blob/7d636fa91ce261e65928889a42208ae3e5b277cc/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/producer.py) · [Matched quiet prediction](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7327158053) · [Unmodified worker replay](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7327165187) · [All-domain registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7327179783).
