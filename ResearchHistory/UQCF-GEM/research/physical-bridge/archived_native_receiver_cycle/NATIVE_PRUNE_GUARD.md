# An original guard starts a required release and writes to a peer

In the [forced-cut construction](FORCED_RELAY_CUT.md), a new driver ran pruning and then normalization. Here one ordinary v16.53 normalization call decides whether to start a guarded transfer. On a new 13-site tree, a change confined to one leaf of D switches that decision. At the decision boundary, all four upper holdings and the entire prior physical edit history of receiver B agree. In the active case the program releases 0 at C and puts it in B and both of B's leaves. In the quiet case B and its leaves finish holding 1.

## Which state starts the exchange?

The root has four binary forks A, B, C, D in reference order, with upper holdings {0}, {1}, {2}, {0,1}. Each leaf of A holds 0, each leaf of B holds 1, and each leaf of C holds 2. D's left leaf holds 0. Only its right leaf varies. The upper cover number is three in every preparation. The measured width of D is the minimum number of labels needed to meet the holdings of its two leaves.

| Right leaf at D | Width of D | Transfer loop | B and both its leaves at the global endpoint |
|---|---:|---|---|
| {0,1} | 1 | C releases 0 to B | Each holds only 0 |
| {0} | 1 | C releases 0 to B | Each holds only 0 |
| {1} | 2 | No transfer | Each holds only 1 |

The original four-child planner tracks the first fork missing each label. After its preparatory edits the upper holdings are {0}, {1,2}, {0,1,2}, {0,1,2}. The missing sites for labels 0,1,2 are therefore B,A,A. In all three runs B has acquired 2 at its root and made no other edit. Both its leaves still hold only 1.

The planner constructs its target from the measured widths, the cover number and the supplied order. When D has width one, the target's missing sites are C,A,A. Only label 0 is out of place, and there is space for its missing mark at C. The original loop therefore calls its transfer worker for that single discrepancy. In the wider-D case the target's missing sites are B,A,A, exactly as they already stand. The loop exits without calling the transfer worker. Later cleanup still removes 0 at C in this case. A log of that local deletion alone would not tell whether B received anything. [Original transfer guard](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py)

## Why the actual cut is required for B's immediate write

B is the only upper site missing 0. Giving it 0 immediately would put 0 on every upper branch. That would drop the cover number to one, two below the target of three, outside the verifier's one-unit allowance. To enable the gain in a single prior edit, one of the other upper branches must lose 0. A and D each have a descendant that still holds 0, so either withdrawal there would violate ancestor closure. C has no such descendant. Its withdrawal is legal and makes B's gain legal.

There is a direct archival comparison. Zero-based case 410 of the v16.53 campaign starts with the same four upper holdings on bare leaves. Its entire edit sequence matches the new base run projected onto the four fork roots. In case 410 either C or D could legally give up 0 to enable B's immediate gain. In the deeper run D's descendants still hold 0 and exclude that alternative. The historical transfer takes the same route, but now the descendant records make its source necessary for that immediate write.

The checker tried every original v16.26 legal atomic deletion at the boundary. In the base example five deletions were legal, but **only removing 0 at C** allowed the immediate gain at B under the v16.53 constraints. The same enabling cut was available in the quiet arm. That distinction matters: availability identifies how B could receive the label, while the original transfer guard determines whether the program actually takes that route. Reversing the actual release and gain in the active trajectory fails the independent path verifier.

In the base trajectory, edits 8 and 9 are the release and acquisition. Edits 10 and 11 put 0 into B's leaves. The resulting singleton survives at all three sites through the endpoint. At the endpoint A and B hold the same singleton in the active arm and different singletons in the quiet arm. That two-site relation is invariant under a common relabeling. A single B leaf holds one label in either arm. No autonomous read of the equality relation, or identification with an extensive P1 grade, is asserted.

## Sensitivity to order

All 432 runs spanning three preparations, 24 sibling orders and six palette orders passed the historical path verifier. In the two width-one preparations, 136 of 144 presentations per preparation made at least one transfer. In the width-two preparation, 108 of 144 did. The table above concerns the stated order. Width alone does not select the same named handoff across all presentations. The caller supplies an ordered tree, palette convention, the rank profile measured from the input, and one invocation. The dispatch, the intermediate cut, and B's writes happen inside it. This does not identify a historical caller that automatically joins the previous construction's v16.26 and v16.53 stages, or a law that starts the outermost computation.

## What the original campaign itself shows

The original campaign regenerated to Git blob 9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e and passed its original document verifier. We scanned the 2,603 full R and N normalization paths. At 39 occurrences the next recorded edit removed the sole incidence that could legally be pruned anywhere under v16.26. None was the first edit in its trajectory. At 29 of them the very next edit gave the same label to a different site. All 29 intermediate post-cut states admitted no further pruning, and in 15 cases the peer held the label at the endpoint.

For **all 29** archive pairs, exchanging the order of those two edits also passed the original full-path verifier with the same endpoint. Chronological adjacency there does not establish that the release was necessary for the gain. A fresh call at each of the 39 pre-cut states, using the ranks measured there, never took the same deletion as its first edit. These controls motivated the 13-site construction above, where the physical rank and descendant constraints test necessity directly. It is a new preparation of the stock program.

[Replay checker](native_prune_guard.py) · [Compressed reference traces, all order runs and archive indices](native_prune_guard_results.json.gz) · [Earlier guarded archive pair](GUARDED_PEER_TRANSFER.md)

From the repository root, run with Python assertions enabled to reproduce the uncompressed evidence.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/native_prune_guard.py ResearchHistory/UQCF-GEM/demos
```
