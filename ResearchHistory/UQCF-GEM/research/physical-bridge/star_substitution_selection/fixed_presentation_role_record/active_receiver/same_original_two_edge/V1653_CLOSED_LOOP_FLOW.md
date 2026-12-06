# One fixed withdrawal sequence reveals which branches still carry originals

Start the archived v16.53 binary normalizer on the same complete membership table, with the same tree, target, role order and invocation. On a 15-site binary tree the same 14 withdrawals can transmit originals on 676 distinct sets of edges under the inherited P1 transport law. These give 66 rooted branching shapes up to tree symmetry. Origin transfers are computed and independently checked outside the membership normalizer. The result classifies history-dependent transport along an existing tree.

[Initial question](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7450300027) · [Refined test registered before the census](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7450310928). The [prior path-intersection theorem](../BALANCED_TERMINAL_RECORD.md) already proves the formula for individual owners and the positive-count characterization. Its probes could depend on the incidence. Here one fixed full stock invocation reads out all surviving edges in its sequence of payloads. The inverse test, loop algebra and local indistinguishability concern the same custody rules.

## Exact preparation and continuation

Take a complete binary tree. Each site initially holds guard role 0 and ordinary role 1, with one distinct original per occupied role and site. All internal target ranks are one. Choose any set K containing the root and all ancestors of its members. In the preparation control remove role 1 outside K in reverse preorder, then restore it in the opposite order. The guard remains everywhere. The role sets remain nested, all ranks are exact, and the entire membership table returns to its initial value. Each gain opens an empty slot and each loss sends its originals to the parent. Preparations are deliberately chosen controls. The archive did not generate the choices of K.

From that common returned table the unmodified normalizer visits left child, then right child, recursively. It removes role 1 once from every nonroot site, after clearing its descendants. No further gains occur. This follows from the complete starting palette, the binary rank-one target and the single-role compact width of every child. The same returned table and the same invocation arguments specify the entire continuation for all K. The replay computes that deterministic continuation once per tree, appends it to each control, and verifies every complete path against the archived verifier and canonical target.

If v belongs to K, no original born in its subtree has crossed the edge from v to its parent during preparation. Just before the stock withdrawal at v, all of those originals are at v. If v lies outside K, its whole subtree was cleared in preparation. Empty gains leave it with zero originals. Thus each stock withdrawal sends either the entire initial subtree population or zero. The edges carrying a positive amount are precisely the parent edges from the nonroot members of K. Every such ancestor-closed pattern is realized. With initial table and tree known, the site counts at return also recover K and hence all original owners by nearest ancestor in K. This inference need not be available to the stock worker.

## Results and the receiver's information

| Tree sites | Stock withdrawals | Positive-edge patterns | Unlabeled branching shapes |
|---:|---:|---:|---:|
| 3 | 2 | 4 | 3 |
| 7 | 6 | 25 | 10 |
| 15 | 14 | 676 | 66 |

Each child branch is either absent or contributes an independently selected rooted pattern. For a complete tree this gives N(0)=1 and N(d)=(1+N(d−1))². Ignoring left/right names replaces the ordered choice with an unordered pair allowing repetitions. The replay independently enumerates K, records the actual P1 payloads, and canonicalizes each positive-edge tree by sorting its child shapes.

On the 15-site tree, 625 preparations retain both root children. The root starts the common continuation with its own original and then receives the same seven originals from each side. The largest group matched even for the number of preparation edits comprises 116 patterns. Each has ten preparation edits and fourteen continuation edits. Across all 25 frames, both role memberships and every original identity at the root agree. At the same global edit positions it receives the same packets. Those 116 internal flows have seven nonisomorphic shapes. Therefore even a root-local record that samples these quantities at every edit cannot recover the internal positive-edge tree on this family.

## What a membership loop can record

For a fixed base view and role let K be the intersection of all occupied views visited along a loop. The earlier theorem projects every original to its nearest ancestor in K. Concatenating two loops with persistent sets K and L gives intersection K∩L; both orders have the same custody map on any valid incoming custody. Repeating the same loop gives the same map as one pass. After the first pass all originals are on continuously retained sites, so repeating it transports zero originals. These laws concern final custody. The intermediate transfer words may differ. Checks covered all 641 ordered pairs of the three- and seven-site preparations. Unit-per-incidence initialization is required for identifying the entire persistent set from positive counts alone.

As a separate check with no deliberate history writer or restarted call, the previously published 29-site stock fixture revisits the same complete memberships before and after the same donor withdrawal. At pre-withdrawal offsets 21 and 69 it transports twelve originals and zero, respectively. This repeats the historical example as a positive control. The action chosen is identical. Across the fixed binary continuations the full list of chosen membership actions is likewise identical: v16.53 plans from membership, while P1 evaluates what those edits transport.

Run python v1653_closed_loop_flow.py and compare stdout against v1653_closed_loop_flow.json. The replay checks all 705 binary controls at exact rank, compares every continuation loss against the archived v16.25 scalar push, checks the reconstructed original owners, and reruns the 29-site stock call. The tree, preparations and invocation are supplied. A native action chosen from received custody after a whole-table return remains open.
