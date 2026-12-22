# Batch 33 · What changes when a repair must stay in one place?

In a tree with two internal vertices, two routes to the same destination can have very different costs. With four labels the smallest possible peak loss is **one** if it can move and **three** if it must stay at the same vertex. The gap grows with the palette. [Proof, component classification and symmetry control](LOCATION.md).

## What the six archived arguments establish

Here q counts the fewest labels that together meet all child sets at a vertex. An edit changes one membership, respecting nonempty sets and containment in the parent. The exact profile records every q. A unit repair lets the sum of absolute deviations from the common endpoint profile reach at most one. Whether a given vertex ever deviates is a separate question.

| Earlier proof | Finding | Limit to retain |
| --- | --- | --- |
| v16.40 · 3592 | With one rigid nested branch and r rigid stars, each changing branch needs its own location at some point. Serial swaps attain r+1 locations in 4(r+1) edits with a peak of one. | The branches are independent. In the ten-vertex report, 450 of 630 component pairs needed a moving location and 180 admitted a fixed one. These are historical counts. |
| v16.41 · 3598 | For k leaves and k labels, when each internal q equals its degree, leaves determine the whole tree. A transposition can confine the loss to the lowest common ancestor. | No unary vertices. Row 3593 added a directed five-leaf, four-label profile prospectively. It lies outside the partition theorem. |
| v16.42 · 3603 | With d binary wrappers around m ≥ 3 core leaves, d+2 labels and internal q = 2, there are (d+2)!/2 components. Transferring a label to a fresh one preserves the inner cover values. | The two-leaf core breaks the normalization. A fresh label must be absent throughout the receiving subtree. |
| v16.43 · 3608 | On a star with m leaves and k labels, all states of a given q interconnect exactly except at m = k = q. There the m! bijections are isolated. | Spare leaves and spare labels serve different purposes. Deeper trees impose parent constraints. |
| v16.44 · 3614 | With exactly two internal vertices, one can arrange the parent and child excursions separately. A unit path exists between any states with the same profile. | The path may change the site of the loss. Row 3609 records a rejected execution, discussed below. |
| v16.45 · 3620 | At a binary root with two stars, sequential normalization gives a unit path for every attainable profile. | A path to a canonical state uses choices of order and labels. |

## New deductions from the archived models

1. With a single allowed location, the two-level example requires a peak loss of k−1. Both endpoint lists must change. The archive already showed a different obstruction in which any single location is impossible.
2. When a root has d stars as children, the exact components and sufficient locations can be determined at root values 1 and d. A spare label can remove the obstruction completely. Even without a spare, allowing one center to release a label can keep the root unchanged. No claim for intermediate root values.
3. A required location need not choose a unique first edit. In the symmetric two-label example, two beginnings each reach the specified target. A symmetry preserving both endpoints exchanges them. This addresses deterministic choice respecting relabeling within the stated primitive moves. The rules do not generate a physical occurrence.

## Independent checks to reproduce

Use ordinary Python 3.10 or later with assertions enabled. No packages, randomness or external inputs are needed. Compare stdout byte for byte with each adjacent JSON file.

```sh
python location33.py > location-check.json
cmp location-check.json location33.json
python fork33.py > fork-check.json
cmp fork-check.json fork33.json
```

- [Two-level construction and control](location33.py) · [output](location33.json). From the standard lists, both routes were tested on every pair of nonidentity permutations at k = 2, 3, 4 (1, 25 and 529 target pairs), then one double swap per size through k = 10. Independent searches at k = 2 and 3 allow all primitive moves within the specified cost and location budget. At k = 3 all 25 targets are reachable at unit cost with both sites available, none at unit cost with V alone, and all with V at cost two. Output pairs give reachable states and reached targets. The k = 4 paths take 8 and 22 edits. No length optimum is asserted for the latter. In development an attempted penultimate state in the symmetry test failed the one-edit assertion. The two routes now remove the old incidences after the common doubletons and check every edge.
- [Fork enumerator](fork33.py) · [output](fork33.json). Across six indexed trees with palettes of two to four labels, the full graphs have 944,904 vertices and 6,891,300 undirected edges. The 50 tested profiles cover 927,480 endpoints and 170 exact components. All 191 partition searches matched the claimed endpoint classes, including every allowed subset of locations in each disconnected profile. The three-star run uses k = 3. Its 17,424 states with root value two remain available for paths but are excluded as target endpoints. The k = 4 binary case with profile (2,2,2) has 24 isolated states. Allowing the root or either center separately joins all 24. The k = 3 binary case with three leaves per star and profile (1,3,3) has 36 isolated states. Either center alone leaves six classes.

## Historical evidence and source accounting

Rows 3588–3620 include six already-linked reports, six primary proofs and 21 additional texts. The latter cover proposals, execution plans, the prospective addendum, guides, earlier reviews and an incident. We matched each file's byte length and Git identity against the frozen inventory. The [screening change](status.json) adds 27 distinct texts once. The reports provide context only. No inherited run, artifact, workflow or merge has been freshly certified here.

The v16.44 incident matters. Run 36800975231 failed packaging after an extra trailing line feed changed the preregistration from 4,477 bytes to 4,478. It remains incomplete even though the numerical step ran. The archived incident calls for exact restoration and a new run. The pinned registration is 4,477 bytes and the separate report records a verified outcome. The source reviews also distinguish prospective code checks from actual publication. We do not transfer the later status to the failed run.

## Independent review of the merged packet

[Original challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7939045959) · [Grok’s reply](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7939227973) · [Exact text](GROK_REVIEW_RAW.md) · [Direct reviews](review-status.json). The reviewed commit is `3ac2309c85a8fe21ec5049a836bed2f528960108`.

The reviewer read all six primary proofs and independently enumerated the six fork cases. The 21 additional records and six prior reports received identity and status checks. The two programs matched the frozen JSON twice each on Python 3.13.5. The coordinator also matched both outputs with Python 3.12.16. No change to the mathematical statements was requested.

**What the symmetry control measures.** The reviewer reports two viable first edits if only the changing center may depart from its target value, and four when every location is allowed. The additional two start in the other star. Its four-step swap can finish there, the required swap can run, and the extra swap can then be undone. At most one center deviates at a time. This control permits revisits.

**Precision about refutation.** We preserve the reply verbatim. Two phrases in its closing list of possible falsifiers need narrower readings. A route with loss greater than one leaves the minimum unresolved. One would have to rule out *every* unit route for those endpoints. Likewise the identity symmetry always fixes both edits. A single symmetry that preserves the endpoints and exchanges the only two eligible choices is sufficient for the obstruction. A counterexample would have to invalidate that exchange, establish another eligible choice, or exhibit a deterministic selection equivariant under the specified relabelings. These qualifications affect the checklist, leaving the proof and review disposition unchanged.

## Source register

Rows are zero-based indices of the [frozen inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/88766aef59e9d0017e3d2e663a4b9c2f0653b0ef/docs/research-documents.json). Each link fixes the source version. The discussion of how these results shaped the hypothesis is a retrospective interpretation.

| Row | Source | Role | Bytes | Git blob |
| ---: | --- | --- | ---: | --- |
| 3588 | [v16.40 EXECUTION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.40-coordinate-obstruction/EXECUTION.md) | Execution record or plan | 2,368 | `657a37f9c8854e899019e933d030dac42cda06c3` |
| 3589 | [v16.40 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.40-coordinate-obstruction/PREREGISTRATION.md) | Design | 7,224 | `e047eaf5de19f4826ef60059e92dd815652b6c28` |
| 3590 | [v16.40 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.40-coordinate-obstruction/REPORT.md) | Prior path match | 1,391 | `9d37913259f044d9fc498bd3904d19adc465bfb8` |
| 3591 | [v16.40 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.40-coordinate-obstruction/REVIEW.md) | Earlier review | 1,894 | `d2eabb491d3be20b5801405f91c1bea41298eefc` |
| 3592 | [v16.40 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.40-coordinate-obstruction/THEOREM.md) | Primary proof | 6,310 | `0ad3a409360abd66df178bc47620b640c5e07f0d` |
| 3593 | [v16.41 ADDENDUM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/ADDENDUM.md) | Execution record or plan | 2,818 | `ad43a55fe8ca7a2efb701309a9455ac037c826ee` |
| 3594 | [v16.41 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/PREREGISTRATION.md) | Design | 8,212 | `b1d9ab0a1068473f9b8f5f28be39e5fce593926c` |
| 3595 | [v16.41 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/README.md) | Guide | 2,104 | `a1bdd9fbb2d7ed7f5a8362de7d9df7d17a656922` |
| 3596 | [v16.41 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/REPORT.md) | Prior path match | 3,557 | `f1d76abf0d3c15dc577c8f05d6adb3fa600c40d5` |
| 3597 | [v16.41 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/REVIEW.md) | Earlier review | 2,089 | `47847235eb81f4612287f8c188589473cc500b44` |
| 3598 | [v16.41 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/THEOREM.md) | Primary proof | 6,303 | `1ae970d22c98ef01960bc2d345724085c364cc74` |
| 3599 | [v16.42 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.42-overlapping-core-repair/PREREGISTRATION.md) | Design | 4,399 | `1e14cb56e54e5e9e36dbd41e25f2b71f4091ddba` |
| 3600 | [v16.42 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.42-overlapping-core-repair/README.md) | Guide | 2,940 | `7082bd415638c43803972841f9ecd6ff4774340c` |
| 3601 | [v16.42 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.42-overlapping-core-repair/REPORT.md) | Prior path match | 3,396 | `2b1693881453b297a3e95519ea31e16269d07edf` |
| 3602 | [v16.42 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.42-overlapping-core-repair/REVIEW.md) | Earlier review | 1,680 | `2edcd48303bf467e606b08313e27d919c28552e7` |
| 3603 | [v16.42 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.42-overlapping-core-repair/THEOREM.md) | Primary proof | 5,880 | `69c31164f2d45fc5ddf68a199364b70c29f8edbf` |
| 3604 | [v16.43 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/PREREGISTRATION.md) | Design | 3,744 | `43e45adf422ddd7e7ac3b384e53bfcbd8b9925a6` |
| 3605 | [v16.43 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/README.md) | Guide | 2,101 | `544bce558b48992e59de629740d50358c67f5050` |
| 3606 | [v16.43 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/REPORT.md) | Prior path match | 5,276 | `c819ec14894564e8f605b6f22de36c76ce44f715` |
| 3607 | [v16.43 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/REVIEW.md) | Earlier review | 1,611 | `10257a096afbd7677e12d496ad13be63c5747b93` |
| 3608 | [v16.43 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/THEOREM.md) | Primary proof | 4,789 | `b9b1c97ab2f6b504868aceab368763eccf5a78f7` |
| 3609 | [v16.44 INCIDENT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/INCIDENT.md) | Failed run | 1,301 | `46156e5a626cc11d3b851d12312ce69d48c34424` |
| 3610 | [v16.44 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/PREREGISTRATION.md) | Design | 4,477 | `fd91b68bb11e449d15e883d14233b8d87e02dc67` |
| 3611 | [v16.44 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/README.md) | Guide | 1,203 | `8674ee136c54e633bfec9a95a328b4b31762b225` |
| 3612 | [v16.44 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/REPORT.md) | Prior path match | 5,943 | `0b2d4fc43e3ff56470eebdc6eeaea190e4c50320` |
| 3613 | [v16.44 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/REVIEW.md) | Earlier review | 1,474 | `67787a0327bed39da7c6a5a34743be262a47179e` |
| 3614 | [v16.44 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/THEOREM.md) | Primary proof | 6,224 | `01b2163a613b271ac939d87df6c9be7da7be90b1` |
| 3615 | [v16.45 EXECUTION_PLAN](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.45-binary-fork-unit-barrier/EXECUTION_PLAN.md) | Execution record or plan | 1,741 | `445293678104fea6cf4ce2db4ea2ee9b1eda2706` |
| 3616 | [v16.45 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.45-binary-fork-unit-barrier/PREREGISTRATION.md) | Design | 4,783 | `d1786eb7db1a85df0e5c26290df0960f7d32ac2b` |
| 3617 | [v16.45 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.45-binary-fork-unit-barrier/README.md) | Guide | 1,058 | `37e0e84d845dfca5fa0dc9c408536dfb2140afe3` |
| 3618 | [v16.45 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.45-binary-fork-unit-barrier/REPORT.md) | Prior path match | 3,674 | `b92ceffc5fd6eaba9d24f3b3b083cfef5f015e4c` |
| 3619 | [v16.45 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.45-binary-fork-unit-barrier/REVIEW.md) | Earlier review | 1,827 | `b666251a9968f2ccef70e9c30ac4dadf65b81357` |
| 3620 | [v16.45 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.45-binary-fork-unit-barrier/THEOREM.md) | Primary proof | 4,562 | `c89cdd152a000aedc27549f60f962c3bbfb04d24` |
