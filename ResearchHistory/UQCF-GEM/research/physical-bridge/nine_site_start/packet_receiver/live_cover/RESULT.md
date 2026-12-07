# A live caller can repeat a packet while both designated labels remain unavailable

The archived v16.54 M1 `layers` routine computes a new minimum cover from the current holdings before each packet. On each of the two neutral mirrored nine-site preparations, a supplied target of three caused it to execute two packets on each internal leg of one invocation. Its first forward packet wrote label 0 at the binary child holding label 1, as well as at the parent. Its second forward packet wrote 0 at the other child. Swapping the private leaf holdings exchanged those child destinations. With the target set to the initial cover number of five, both legs stayed idle. The archived certificate checker accepted all four calls. These cross-model cases reuse the archived code outside its original enumerated fixtures.

Neither mark 6 nor payload 5 reached a child. This result applies even if a chooser may select any minimum cover and any ordered pair of labels in that cover. With the starting holdings and packet operation fixed, choosing a different order or rereading the state more often cannot deliver either of the two labels through this selection rule.

| Exhaustive check | Per mirrored preparation |
| --- | ---: |
| Distinct states at packet boundaries | 1,296 |
| Boundary states by cover size 5, 4, 3, 2, 1 | 1, 20, 150, 500, 625 |
| State and ordered-pair choices checked | 2,160 |
| Primitive membership writes checked, counting each choice | 6,480 |
| Writes that brought 5 or 6 to a leaf | 0 |

## Why the exclusion persists

A cover is a collection of labels that meets every site's holdings. In a finite rooted tree with nonempty nested holdings, hitting every leaf already hits every internal site. Each internal site contains the holdings of a descendant leaf. Consequently a label absent from every leaf is dispensable in every cover that contains it. Such a label cannot belong to a minimum-cardinality cover.

Here 5 and 6 begin at the root and binary parent only. A complete packet copies its first label wherever the second is present. This preserves nesting, since the sites that contain each label are closed under taking ancestors, and a union of two such sets also has that property. A packet whose two roles come from a minimum cover can therefore never select 5 or 6 for its first write to a leaf. Induction gives the same exclusion after any number of such packets. The exhaustive replay also checked all intermediate primitive writes in these preparations. This argument concerns the minimum-cover packet selector on nested holdings, not arbitrary rules on a tree.

## Interpretation and reproduction

The [preceding two-step experiment](https://github.com/proteinfoldingengine/WetLabEngine/blob/63bdb1e6c38b13385213e3003b1415374914afb4/ResearchHistory/UQCF-GEM/research/physical-bridge/nine_site_start/packet_receiver/RESULT.md) showed that a separately supplied pair could route 5 to the child carrying 6, while the archived double packet missed a fresh mark by reading a frozen snapshot. This follow-up isolates another dependency. A live loop already exists, but its rule for selecting label roles excludes both designated labels on these starts. The initial tree and holdings, call, and stopping target remain supplied. The run identifies a restriction on one candidate mechanism; it gives no law of physical initiation.

The archived caller builds two internal legs from the preparation, then returns a clipped path between their endpoints. The reported writes are on the internal legs from the preparation. The output records the returned path lengths separately. The exhaustive count follows full packet endpoints and counts each permitted role pair once per state even when several covers admit the same pair. It does not count separate paths to a shared state as separate states. A rerun with a different Python hash seed produced byte-identical evidence.

Run `python check.py` in this directory. [Code](check.py) · [Evidence and physical-site traces](evidence.json) · [Prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/ab7cb22f891ddcde21313a865a9ce168a4931ab4/ResearchHistory/UQCF-GEM/research/physical-bridge/nine_site_start/packet_receiver/live_cover/CONTRACT.md) · [Archived caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/63bdb1e6c38b13385213e3003b1415374914afb4/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L23-L37)
