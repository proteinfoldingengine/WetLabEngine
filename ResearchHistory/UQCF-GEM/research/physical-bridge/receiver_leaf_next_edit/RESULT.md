# One source cut changes the next edit at each of two descendant leaves

In the frozen thirteen-site v16.53 example, the two receiver leaves have identical holdings {1,2} at their first acquisition of label 1 after the reread. With the stock source contraction, their next local edit drops label 2 and leaves {1}. With only that contraction withheld, their next local edit drops label 1 and leaves {2}. Both arms choose the same anchor, and both eventually leave the receivers holding {1}. This establishes a difference in each receiver's own sequence of primitive edits. No comparison of global frame counts is needed to see it in the paths.

The source is physical site 4. The receivers are its distinct children 5 and 6. Each is a site in the mathematical support table; receiver access to a history, a physical event identification, and production of the original invocation remain open. The cut follows the first anchor read.

## Focal construction

Use (L,L,(B,L,L),T) with the child branches of vertex 3 presented in physical order 8,7,4. Ranks are attached to physical vertices: 0 has rank two, 3 rank two, 4 rank one, and 9 rank three. All mask triples below use the original physical indices. The local permutation changes the ordering passed to the worker, with no movement of any input membership. The original starting masks are [1915,2717,4609], the palette is 0,1,2, and each receiver starts holding only 0.

1. The first anchor is physical label 0 on children 8 and 4. The first four edits add label 1 to leaves 5 and 6, then remove it from leaves 5 and 6. The worker has returned to the complete original support table. Its fifth edit removes label 1 at site 4. That site has no proper descendant carrying 1, retains label 0, and the exact profile is preserved. This is a legal support-leaf contraction.
2. That cut ends the first watched child call. The remaining first-pass sibling makes zero edits. Recompute the original parent lift in both arms. Its 18 edits are identical, including the clearance of physical role 0 into 2 in the subtree of 3. At every boundary of this lift the full tables differ by exactly bit 4 of physical label 1. That provenance is preserved as the local palette changes from [0,1] to [1,2].
3. The inherited four-child caller revisits vertex 3 at factual frame 23. Its physical input is [1543,2697,4985]. From the actual adjacent predecessor of the cut, carrying the same uncontracted bit through the intervening operations gives [1543,2713,4985]. Every receiver membership agrees there, and both inputs have the exact target ranks. In both arms the stock anchor chooses physical label 2 on the pair (8,4). Source branch 4 contains only 2 in the factual arm and contains 1 and 2 in the control. The restored state admits a second overlapping pair; the fixed presentation still selects the same first pair in both executions.
4. With the cut, branch 4's inner visit has only role 2. When the caller later needs role 1 there, its stock replacement tests the vacancy of 1, adds 1 to the donor footprint (4,5,6), then removes 2 in reverse order. Both leaves retain the 1 they received.
5. With the cut withheld, branch 4 receives ordered roles [2,1]. Its rank-one expansion adds 1 to each leaf. Its ordinary surplus trim then removes 1 from each leaf. Its caller subsequently replaces 2 by 1, giving each leaf a second receipt. Thus the first acquisition of 1 during the second visit is followed by a different operation **on that same leaf**. All factual and intervention paths in scope pass the original verifier and reach the same physical endpoint [1543,2937,4745] for the focal order. Only the factual arm is the uninterrupted stock execution from the original start. Withholding edit 5 is the one intervention.

| Each leaf, from entry of the second visit | Own holdings, with consecutive repeats removed | First later receipt of 1 followed by |
| --- | --- | --- |
| Factual contraction | {2} → {1,2} → {1} | Removal of 2 |
| Contraction withheld | {2} → {1,2} → {2} → {1,2} → {1} | Removal of 1 |

The receiver's earlier first-pass receipt and loss of 1 occur in the common prefix. The comparison point above is its first receipt **after reentry**. The lasting final bit alone cannot distinguish the two arms. The paths record actual additions and removals on the separate leaves; neither worker consults those paths to choose its edits.

## Six presentations

S=4 is the source subtree, M=7 and O=8 are its siblings. Only their order varies. The contract requires the source-root cut to be the final edit of the first watched call so it can be suppressed while recomputing the original continuation. A case outside that contract still has a complete verified factual path.

| Order | Factual edits | Control edits | Leaf result |
| --- | ---: | ---: | --- |
| S,M,O | 39 | 37 | Same local sequence in both arms. This was the prior public example. |
| S,O,M | 37 | — | Outside the frozen intervention |
| M,S,O | 31 | — | Outside the frozen intervention |
| M,O,S | 43 | 47 | Next local removal changes from 2 to 1 |
| O,S,M | 37 | — | Outside the frozen intervention |
| O,M,S | 33 | 37 | Next local removal changes from 2 to 1, as predicted |

These are six fixed presentations, with three eligible comparisons. The focal prediction was committed before executing the new presentations. The S,M,O example and its agreeing final records were already public. The two positives have the source branch presented last. Generalization to other shapes or orderings is open.

## The original first read

The historical campaign entry points for v16.51 and v16.52 initialize each case and pass that state into a fresh normalization. The v16.53 runner replays and compares its predecessor campaign in a separate process, then calls its own producer. Its recursive production inputs are encoded root rows or its own case initializer. The earlier campaign's terminal support table is not passed into that call. The v16.54 native parent-support lift is a particularly relevant candidate because it actually contracts labels. Its certified binding exports only v16.53 `clear_role`; the native routine contracts the child root after any clearance and returns a nested record. That routine contains no call into the rank-two anchor. These are scoped source inspections, not an exhaustive search of every repository caller.

The new paths also give a direct obstruction to a specific proposed source of initiation. **Post-execution observation, outside the primary prediction:** focal frames 0 and 4 have exactly the same complete labelled holdings. Their next primitive edits are respectively “add 1 at leaf 5” and “remove 1 at source 4.” Therefore a single-valued function of those holdings alone, even with this same fixed tree, rank profile and presentation, cannot reproduce both transitions. The worker's point in the running call supplies the distinction. This only excludes that deterministic holdings-only reproduction of this trace.

## Verification and source identity

The original worker generated all six complete paths unmodified. An independent implementation works with physical sets at fixed sites. It enumerates the canonical parent rows from their widths and hitting rank, reconstructs the first child call, parent expansions and clearances, and both arms of the second call, without importing the stock producer, verifier or phase decomposition. It compares every labelled state in all six factual and three eligible intervention paths. It independently checks primitive adjacency, containment, nonempty rows, hitting-rank excursions, both receiver sequences and exact endpoints by path equality. The peak total excursion is one in all nine paths. Five rejecting controls cover missing/duplicate presentations, wrong physical order, wrong cut boundary and a substituted leaf edit.

Run from this directory in separate Python 3 interpreters:

```sh
python3 -B replay.py > /tmp/receiver-stock.json && cmp paths.json /tmp/receiver-stock.json
python3 -B independent.py > /tmp/receiver-checked.json && cmp results.json /tmp/receiver-checked.json
```

[Prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/92c5e56e1b27f6cccac67608393852623cf47083/ResearchHistory/UQCF-GEM/research/physical-bridge/receiver_leaf_next_edit/CONTRACT.md) · [prior thirteen-site comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7287204547) · [original stock worker](https://github.com/proteinfoldingengine/WetLabEngine/blob/5edb7634cfe9b094bf46f88c616f27b13ee6a26e/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L127-L255) · [unchanged phase-replay helper](https://github.com/proteinfoldingengine/WetLabEngine/blob/c0737c33eb97437aeba238a1bc4b64ee18fd1fb1/ResearchHistory/UQCF-GEM/research/physical-bridge/preanchor_operation_audit/verify_eleven.py)

[Original campaign entry](https://github.com/proteinfoldingengine/WetLabEngine/blob/5edb7634cfe9b094bf46f88c616f27b13ee6a26e/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/run_campaign.py#L7-L18) · [v16.54 native lift](https://github.com/proteinfoldingengine/WetLabEngine/blob/5edb7634cfe9b094bf46f88c616f27b13ee6a26e/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L296-L322) · [bound operation](https://github.com/proteinfoldingengine/WetLabEngine/blob/5edb7634cfe9b094bf46f88c616f27b13ee6a26e/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/inherited_binding.py#L13-L33)
