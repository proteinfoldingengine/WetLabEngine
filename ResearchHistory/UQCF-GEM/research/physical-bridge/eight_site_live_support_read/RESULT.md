# What can change a pending child write?

The archived M1 caller was run on both eight-site mirrors from [PR #235](https://github.com/proteinfoldingengine/WetLabEngine/pull/235). The first pass adds label 0 to each row that held label 1 at entry. At every eligible first-pass window we compared two runs differing by an imposed loss of 0 at the parent. The observer used the original path and let the ordinary Python loop continue. A second control also preloaded 0 at the child. No repair was injected. The [test contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/24c289825c025c6dd1d02e0407119a6a1072c418/ResearchHistory/UQCF-GEM/research/physical-bridge/eight_site_live_support_read/CONTRACT.md) preceded execution.

## The child reads its own current holdings

There were 840 orderings across the two mirrors and 1,164 eligible windows. In every parent-loss comparison, the single packet attempted exactly the same writes as the sham and the child acquired 0 while the parent lacked it. In every preload control the packet still attempted the child write, but the native operation emitted no new edit because the child already held 0. The preload is an external intervention. It shows that the test can distinguish an attempted write from an actual gain.

The pinned source gives a short explanation. After the intervention, each remaining row marked in the entry snapshot receives an attempt in the supplied order. A successful addition depends on whether that row currently lacks the target label. Copying the table preserves other rows, but their holdings do not enter the decision to append a child edit. The packet takes no tree argument. Its only in-pass write operation is an addition at the row being visited. Once it has passed the parent, it has no instruction to revisit it in that pass. These statements concern the ordinary pinned implementation on valid runs within its vertex limit.

## A later pass can erase the endpoint difference

The existing double-packet caller takes two supplied label pairs and runs them on the same path object with the same entry snapshot. With the first pair fixed, all 12 ordered, distinct second pairs were tested for each window (13,968 paired comparisons). The child gained 0 during the first pass with its parent still missing 0 in every comparison. A second pass that writes 0 where label 1 or 3 was held at entry restored the parent in 2,328 comparisons. At that parent visit the sham did nothing and the loss arm wrote 0. This was the sole difference in the remaining native edit outcomes, and both arms finished at identical holdings. The other 11,640 comparisons ended with the parent still missing 0. The second pass ran in both arms. Its scheduled start was independent of the loss.

For example, in the displayed order 0 through 7, we imposed the loss immediately after site 1 gained 0. The first pass then added 0 at child 4 and at site 5. Repeating the first pair made the second pass restore 0 at parent 1. The endpoint agrees with the sham even though the child temporarily held a label its parent lacked.

The ordered suffix prediction matched all 3,492 single-pass continuations (sham, removal, preload) and all 27,936 double-pass continuations (sham, removal), including redundant attempts and returned endpoints. The output includes per-pair counts and witness traces. The fixtures, initial call, input label pairs, ordering and imposed loss are supplied. These are repeated finite presentations. This test identifies a same-path correction after delivery. A timely response to the missing parent would require a live operation whose child-write decision can use that distinction. Other archived operations and a physical interpretation remain open.

## Reproduce

With the original v16.54 demo at commit `63bdb1e6c38b13385213e3003b1415374914afb4`, run `python3 -B replay.py /path/to/v16.54-parent-support-connectivity > actual.json` and compare the output byte for byte with `result.json`. The replay verifies both source hashes before execution.
