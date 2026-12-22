# Batch 34 · A unique opening can lead straight back

Five possible first edits each permit a route to any of the five other fully packed arrangements in a small tree. Exactly one edit respects all symmetries of the start. If that requirement is maintained, the only second edit reverses the first. This separates three properties of the same example.

| Question | Answer | Assumptions |
| --- | --- | --- |
| Can the opening lead to any other given target? | All five can. | Ordinary path search, one membership per edit and at most one unit of deviation |
| Can a deterministic rule choose one opening without distinguishing interchangeable objects? | Exactly one survives. | No target, preferred indexing, seed or distinguishing record |
| Can such a rule reach a different packed endpoint? | None is reachable. | Same symmetry requirement throughout, even allowing memory and removing the cost bound |

[Opening and endpoint theorem](SYMMETRY.md) · [Binary connectivity](CONNECTIVITY.md) · [Root cover of two](OMISSIONS.md). These are deductions made during reconciliation. Their relationship to the Genesis Pin is interpretive. We make no claim of a physical trigger or historical priority.

## Recovered progression

Every vertex carries a nonempty label set contained in its parent's set. The root holds the fixed palette. An edit changes one nonroot membership. A vertex's value q is the fewest labels meeting all its child sets, with zero assigned at leaves. The archived paths connect states with the same profile while keeping the sum of absolute deviations from it at most one.

| Primary text | What made the construction work | Boundary and archived evidence |
| --- | --- | --- |
| v16.46 · 3626 | For a three-internal-vertex chain, adjust the side leaves and expand the inner support, then repair behind an exact outer profile. | Outer q strictly below degree. The report records 84 normalizations. |
| v16.47 · 3632 | When the root value equals degree, disjoint outer supports prevent the earlier expansion. Normalize inside the existing palette, then exchange complete label roles. | Completes the saturated case of the three-internal-vertex chain. The report records 168 normalizations. |
| v16.48 · 3639 | Induct along a chain. At a nonsaturated level use the larger of the local q and the next width. At saturation add the side leaves to the next width. | Arbitrary finite internal chains with degrees at least two. The report includes 210 directed cases. |
| v16.49 · 3646 | With two chains, retain an overlapping anchor when possible. For disjoint palettes exchange roles after both children are compact. | One binary parent of two chains. The report includes 192 directed cases. |
| v16.50 · 3652 | Repeat the binary operation recursively. Overlap uses maximum width, disjointness uses the sum. A leaf holds the full local palette until contracted as an attached child. | Full binary trees. The analytical review explicitly transports the palette order with the labels. In 1,920 directed cases, 878 used a unit excursion. That is a property of the recorded routes, without a matching lower bound for those particular pairs. |

The archived algorithms give routes using an ordering. Batch 34 asks how much can be chosen when that ordering is withheld. The result for packed assignments counts possible labeled endpoints across different rules. It does not choose a rule.

## Checks and limits

Reproduce with ordinary Python 3.10 or later, assertions enabled, in this folder. No downloads are needed.

```sh
for name in binary34 omissions34 symmetry34
do
    python "$name.py" > "$name.check.json" && cmp "$name.check.json" "$name.json" || exit 1
done
```

- [Binary checker](binary34.py) · [output](binary34.json). Enumerate ordered full binary trees with 1–4 leaves and 1–4 labels, five leaves and 1–3 labels, six leaves and 1–2 labels. The 162 shape and palette cases contain 1,471,554 admitted states and 754 attainable profiles. Compare exact endpoint partitions, then every nonempty permitted subset on disconnected profiles. All 11,134 additional comparisons agreed. An exactly connected profile stays connected under a larger allowance.
- [Two-label root checker](omissions34.py) · [output](omissions34.json). Here two denotes the root cover size. Test three two-leaf stars at k = 2 and 3, four two-leaf stars at k = 2 and four selected profiles for degrees (3,2,2) at k = 3. Of 36 cases, 26 are attainable. The 19,298 endpoints form 191 exact components. All 441 searches agreed, including saturation, slack and globally packed cases.
- [Symmetry checker](symmetry34.py) · [output](symmetry34.json). Enumerate all 93 unordered shapes from two through nine leaves. One packed labeling per shape suffices up to relabeling. The 2,704 possible openings include 656 fixed under all starting symmetries. Eight shapes have a unique opening under this constraint. Compare reachable packed assignments on all shapes through five leaves and all eight unique cases. In the five-vertex tree the 25 possible opening and different-target combinations all succeed in unrestricted unit search even without revisiting the start. The first development run tested dictionary keys instead of successor states in its reversal assertion. The corrected check inspects the resulting states.

The graph searches concern these finite cases. The general claims rest on the proofs. The paired-edit control changes the primitive operation. No claim extends the binary recursion to arbitrary degrees.

## Independent review · 22 December 2026

[Grouped request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7953709315) · [Grok’s response](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7954022745) · [Exact review text](GROK_REVIEW_RAW.md) · [Screening](status.json) · [Review changes](review-status.json)

Grok read the five original proofs in full and conditionally supported the symmetry, binary and omission results at `39a9946563179dd69f6849950108af5228a141e2`. Each of the three checkers ran twice with assertions and matched the deposited output. We checked the review’s six script and output digests against the files and all five primary identities against the archive. The review describes separate checks on selected examples. Its additional script is not part of this packet.

Only rows 3626, 3632, 3639, 3646 and 3652 move to direct review. The other 25 newly screened texts retain historical status. Two prior path matches add no credit. Across 3,258 distinct unmatched texts, 221 have direct review, 521 have coordinator screening and 2,516 await screening. The interpretation remains a hypothesis. No adoption or physical initiation follows.

**Clarification to the review, group 4.** The review combines the two escape routes under “C + 1”. In the [proof](OMISSIONS.md#permitted-unit-deviations), only lowering an eligible center minimum hⱼ adds one unit to C = Σ(k − hᵢ). Relaxing the root instead allows a common label while all hᵢ stay fixed. For example with k = 2 and two centers each at hᵢ = 1, C stays 2 when both palettes expand to the full pair. The root minimum falls from two to one. Both routes give the stated connectivity with all forbidden globally packed assignments held fixed. The distinction concerns the explanation in the verdict. The original proof already separates the cases.

## Provenance across batches

**Earlier ingredients.** For three stars the condition C ≥ k reduces to h₁ + h₂ + h₃ ≤ 2k, with each hᵢ ≤ k. This reproduces the ternary width bound in [v16.51](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.51-ternary-interface/THEOREM.md) and [v16.52](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/INTERFACE_LEMMA.md). The [v16.53 cover lemma, §5](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/FOUR_CHILD_INTERFACE.md#5-cover-reconfiguration-lemma) already moves omissions through spare capacity. It preserves coverage of the omitted labels, which rules out a common label. For root value exactly two we also have to exhibit a hitting pair at the intermediate double omission. The [Batch 34 argument](OMISSIONS.md) checks that step, then accounts for the leaf assignments and permitted locations. These cross-references record provenance only and confer no additional direct reviews.

## Source register

The rows are zero-based [inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/88766aef59e9d0017e3d2e663a4b9c2f0653b0ef/docs/research-documents.json) positions. We matched lengths and Git identities for all 32 files. Two reports already have links. The [screening change](status.json) counts 30 previously unmatched texts, five primary arguments and 25 supporting records. Row 3652 is an independent analytical review containing the argument. The earlier execution plans, preliminary reviews, prospective ledgers and reports have different scopes. Historical report totals above come from rows 3624, 3630, 3637, 3644 and 3651. We have not independently recertified older runs, their artifacts or their publication closeouts. No individual review credit follows from a link alone.

| Row | Source | Role | Bytes | Git blob |
| ---: | --- | --- | ---: | --- |
| 3621 | [v16.46 EXECUTION_PLAN](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.46-nested-chain-repair/EXECUTION_PLAN.md) | Plan | 2,603 | `3dca6d21e2c3dd9536ba4c5ca08288c9faaf6090` |
| 3622 | [v16.46 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.46-nested-chain-repair/PREREGISTRATION.md) | Plan | 5,947 | `7f4fc7bc4a260f834b3c1a679adb168224f17902` |
| 3623 | [v16.46 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.46-nested-chain-repair/README.md) | Guide | 895 | `dff7e0a45fbf62b965a26a92269fc29ecce2a04f` |
| 3624 | [v16.46 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.46-nested-chain-repair/REPORT.md) | Prior path match | 6,797 | `4b97fe7e92c3fb966f1e065c869587539349ef86` |
| 3625 | [v16.46 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.46-nested-chain-repair/REVIEW.md) | Earlier review | 1,275 | `e7f1aa9d33a057a3153635c72d739331c04266d4` |
| 3626 | [v16.46 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.46-nested-chain-repair/THEOREM.md) | Primary proof | 4,978 | `f389b2722d3b3587565ce1f0ca74808c3fca0f85` |
| 3627 | [v16.47 EXECUTION_PLAN](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.47-saturated-chain-repair/EXECUTION_PLAN.md) | Plan | 2,475 | `dbf3e3ae589f55136451dea10f2650da9ee67f8a` |
| 3628 | [v16.47 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.47-saturated-chain-repair/PREREGISTRATION.md) | Plan | 5,787 | `3439fbacc2c8042e2f1e21088a01969954327360` |
| 3629 | [v16.47 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.47-saturated-chain-repair/README.md) | Guide | 970 | `df905f8a98134f9b0e1c085d34a361c287370922` |
| 3630 | [v16.47 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.47-saturated-chain-repair/REPORT.md) | Prior path match | 7,118 | `02382c97e84a5f951766ab64ea95b4d567cd7c7f` |
| 3631 | [v16.47 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.47-saturated-chain-repair/REVIEW.md) | Earlier review | 1,326 | `680feb000827477752aaf92dbe6534dd2eb6878e` |
| 3632 | [v16.47 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.47-saturated-chain-repair/THEOREM.md) | Primary proof | 5,892 | `93c80dfb094453101e9f3cbf55f585b225e3088a` |
| 3633 | [v16.48 EXECUTION_PLAN](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/EXECUTION_PLAN.md) | Plan | 2,331 | `4bf07cf95b0e22e144f8842b033d071fcd27bc8c` |
| 3634 | [v16.48 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/PREREGISTRATION.md) | Plan | 6,609 | `c07ad82a68474edaa7b4fcb9276446cf8ed7638d` |
| 3635 | [v16.48 PROGRESS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/PROGRESS.md) | Ledger | 1,179 | `4843e4f1c49442e9470c28bdc3594b1c911fae18` |
| 3636 | [v16.48 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/README.md) | Guide | 988 | `725e4307d671b586cfedf2cea133fa5d89fe6e2a` |
| 3637 | [v16.48 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/REPORT.md) | Historical report | 58,419 | `819fe2cb267ea9012913a9944fd562f77a392a2e` |
| 3638 | [v16.48 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/REVIEW.md) | Earlier review | 1,572 | `a3f6c490c7d233a28d2f4918384f0ded07c8f810` |
| 3639 | [v16.48 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.48-recursive-chain-repair/THEOREM.md) | Primary proof | 8,752 | `dd0a396e19e18a4302d93a40933cd87865c5eab4` |
| 3640 | [v16.49 EXECUTION_PLAN](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/EXECUTION_PLAN.md) | Plan | 1,732 | `9c1a2c04bccaf14a45279bc7d8939649344e3851` |
| 3641 | [v16.49 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/PREREGISTRATION.md) | Plan | 6,344 | `e93a3540a1b59261995c4de2d2651e61d9de43ee` |
| 3642 | [v16.49 PROGRESS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/PROGRESS.md) | Ledger | 1,102 | `6272145249d2fa3b05e4e6a37103bc7b757a9050` |
| 3643 | [v16.49 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/README.md) | Guide | 897 | `e86dbb9f8799d9d223224e0f47c161b58fe9f04a` |
| 3644 | [v16.49 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/REPORT.md) | Historical report | 39,889 | `b399f14ebbf2d99784266565bce23425dd6488c4` |
| 3645 | [v16.49 REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/REVIEW.md) | Earlier review | 1,383 | `7e9b2a6cb10a983235778e28c7d0d0cc7b0d555f` |
| 3646 | [v16.49 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.49-fork-chain-interface/THEOREM.md) | Primary proof | 6,249 | `d7fd89fc19ca00c7526cf2aba9ee376b92f24ad5` |
| 3647 | [v16.50 EXECUTION_PLAN](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.50-recursive-binary-composition/EXECUTION_PLAN.md) | Plan | 2,241 | `860899c45f538422b6fdd03b86954e2ea960bda5` |
| 3648 | [v16.50 PREREGISTRATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.50-recursive-binary-composition/PREREGISTRATION.md) | Plan | 7,271 | `7f874f4db5c96804d5d12c3b67917ffaec907e5c` |
| 3649 | [v16.50 PROGRESS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.50-recursive-binary-composition/PROGRESS.md) | Ledger | 866 | `e80655833946f540c14c42188396e81f95c91aea` |
| 3650 | [v16.50 README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.50-recursive-binary-composition/README.md) | Guide | 689 | `c1f63e33030bc8b0740a854631a16d7c06e6dff9` |
| 3651 | [v16.50 REPORT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.50-recursive-binary-composition/REPORT.md) | Historical report | 208,676 | `68accaba387da0103d3e37020a6b7206dc080238` |
| 3652 | [v16.50 THEOREM](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.50-recursive-binary-composition/THEOREM.md) | Analytical review with proof | 9,899 | `f87ebb5f649a213f635e89d840005223050b2671` |
