# A previously defined pruning rule distinguishes a fixed point from one repair without a target

On the fixed nine-site tree, the October leaf-generated hull leaves both saved comparison states unchanged. In each matched surplus state it removes exactly one membership at the binary parent. The rule takes a rooted tree and the current holdings. It takes no target ranks or desired endpoint and receives no proposed edit, address, label priority or sibling priority. This is an application of an archived mathematical rule. Its invocation in this experiment was supplied.

## Two rules on the same inputs

The [October classification, sections 1–3](https://github.com/proteinfoldingengine/WetLabEngine/blob/fa9dc51c9f9b814fa7e1b76bfa5bf04480a9ac3c/ResearchHistory/UQCF-GEM/research/physical-bridge/view_local_pruning/REVIEWED_DRAFT.md) defines the hull of one label's view as its root plus all paths to global leaves that already hold that label. The root belongs to every view by the inherited model definition. This matters in the paired preparations. A label held only at the root remains there. Extending that same label to the binary parent without extending it to a leaf puts an extra membership outside those paths. The hull removes that membership. We implemented this formula in new replay code and independently computed the same output by taking unions of descendant leaf holdings.

| Saved pair | Base under hull | Surplus under hull | Accepted single removals, base / surplus |
| --- | --- | --- | --- |
| Canonical | Fixed | Remove label 5 at site 2 | 0 / 1 |
| Prepared #212 witness | Fixed | Remove label 2 at site 2 | 0 / 1 |

Both implementations agreed with the full physical output on all 72 sibling presentations and all 720 label renamings for each state (51,840 presentations per state). A second application made no change. In each pair the complete outputs coincided after one application. Leaf 4's holdings never changed under this map. Those final holdings cannot tell the system which preparation underwent a removal.

As a separate unchanged executable control, the [v16.26 atomic worker](https://github.com/proteinfoldingengine/WetLabEngine/blob/fa9dc51c9f9b814fa7e1b76bfa5bf04480a9ac3c/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py) was offered every one of the 54 site-label proposals in each state. Its [independent verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/fa9dc51c9f9b814fa7e1b76bfa5bf04480a9ac3c/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/verify.py) validated the two accepted receipts. Each accepted edit produced the full hull output, with zero global cover change and a false cover-trigger flag. This worker requires a site and label to be supplied. The flag describes the effect of a proposed edit on covers. It supplies no reason to initiate the edit.

The [v16.52 normalizer](https://github.com/proteinfoldingengine/WetLabEngine/blob/fa9dc51c9f9b814fa7e1b76bfa5bf04480a9ac3c/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py) has a different interface. Omitting its rank profile makes the call invalid. An empty profile is rejected before the first frame. Computing the current profile from the state returns (3, 2, 2) in every arm. Feeding it back explicitly reproduces 0 versus 1 edits in the canonical pair and 42 versus 43 in the prepared pair at the default priority. Preserving the observed profile in that worker still supplies a normalization objective.

## What is determined

Within the October class of independent view contractions that preserve coverage for every valid input, each output lies between the hull and the input. Here each base equals its hull. In each surplus state the two bounds differ by exactly one incidence, so there are exactly two possible output tables. Both are attained by general rules satisfying the same safety condition: the identity leaves the extra membership in place, and the hull removes it. Preserving coverage alone cannot choose between them. The archived hull chooses maximal safe deletion, and access to the common rooted tree is an explicit premise. The rule is local to a label's view given that tree; this experiment does not derive physical access to global leaf status or an autonomous invocation. The two checked implementations compute one rule, not two independent scientific endorsements.

## Materials

The [prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/da3dcb479e0616a0a7c1b4205fb8e66804c80e13/ResearchHistory/UQCF-GEM/research/physical-bridge/nine_site_start/target_free/CONTRACT.md) discloses the earlier analytical prediction. Run `python -B compare.py` in this directory and compare stdout with [evidence.json](evidence.json). The replay checks pinned source digests and uses the four states saved by #233. This is a bounded follow-up for independent review.
