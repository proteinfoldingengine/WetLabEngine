# Batch 30 · Can protection survive the replacement of a cover?

A **root** is one labelled set of currently present labels. A **cover** hits every root. Its minimum possible size is the hitting number τ. Each edit adds or deletes one incidence in one root, subject to the original size floor. Asking whether some four labels always suffice is different from asking whether the same four labels always suffice.

The 19 original texts below were read against the [frozen inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/88766aef59e9d0017e3d2e663a4b9c2f0653b0ef/docs/research-documents.json). All bytes and Git identities match. The October 3 reviews of A7–A10 and October 5 analytical and reporting reviews of X46 accepted their stated scopes. X46 reporting still conditioned publication on final readbacks. This recovery does not recertify those operations. [Batch 29 verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7934384450) · [verbatim receipt](../batch29/GROK_REVIEW_RAW.md) · [historical synthesis](../RECURRING_PATTERNS.md) · [previous snapshot](../TRIAGE_3469.json) · [24 status changes and updated totals](status.json).

## Why the original counterexamples matter

| Source | What failed | What still worked |
| --- | --- | --- |
| A7 | At seven labels and seven roots, the 21 pairs exhaust the capacity of seven complementary triples. Completed two-label exchanges act as global palette transpositions. Swapping two labelled slots lies outside that orbit. | A union followed by contraction gives eight primitive edits at levels 2 and 3 for each of 21 slot swaps. |
| A8 | Adding compatible slot swaps preserves perfection of a perfect triple design. The 25-label starting design and the second, nonperfect design are in different components of this enlarged completed graph. | The original proof uses two disjoint sets of protecting slots and inherited maximum-layer removal. Its perfect design comes from [Grannell, Griggs and Murphy, p. 3](https://grannell.net/Papers/perfect.pdf), attributed there to Tonchev. [Cycle switching](https://grannell.net/Papers/SWITCH2.pdf) is established design theory. |
| A9 | In a fixed two-label family with a lower endpoint, saturating both labels preserves τ ≥ q−1 exactly when the inactive roots have hitting number g ≥ q−2. At g = q−3 the saturation state drops to q−2. | Two active slots in the four-root example cannot exchange witnesses inside the family. An eight-edit detour changes a background. Three active slots in the five-root example permit a six-edit internal exchange even though saturation still fails. |
| A10 | With five copies of each of seven complementary Fano supports (35 slots, floor four), every pair has inactive hitting number one. Swaps preserve the multiset, so saturation and certified swaps cannot recover level four from this reachable state. | A primitive path reverses to recover level four. A retained companion and the witness test over **every** minimum inactive cover describe all legal lower moves. This characterization chooses no improving move. The distinct floor-three question is unaffected. |
| X46 | Global majority of covers is absent and forming all endpoint unions can reduce τ to two. | Actual cyclic gaps give an upper cover on a supplied lower-safe path. They do not select that path. |

These are restrictions on particular procedures. Neither the obstructions nor a successful demonstration give a classification of arbitrary endpoints. No original campaign or inherited normalization, lower scheduling or lifting theorem was rerun.

## Why the exact A8 endpoints admit a direct path

Here is a supplementary argument for the published ordering. In each of the four base groups, slot t = 5x+y has t in **both** complement triples because both base triples include zero. At every stage of an add-before-delete replacement, the root is contained in its endpoint union. It therefore omits t. Each label has four such slots, so no singleton hits every root. Conversely a support of size at least 22 omits at most one three-set among C(25,3) = 2,300. A hundred roots cannot exclude all triples. Thus 2 ≤ τ ≤ 3 throughout, independently of the order of these replacements.

Beyond t, the first pair of base triples shares offset 1 for y < 4, the second shares offset 2 for y < 3, and the third shares offset 8 for y ≥ 2 after the wrap in the second coordinate. The fourth shares no extra offset. This gives 5(4+3+3) = 50 slots with two shared omissions and 50 with one. The endpoint difference is 50×2 + 50×4 = 300. This argument simplifies the positive path for these ordered endpoints only. The negative component argument still uses perfection of the source design.

## Exact count for the X43C role condition

This is an additional analytical observation arising from Grok’s rejecting example. It is separate from [archived X43C](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X43_SCARCE_COVER_TRANSPORT.md) and its historical acceptance. The proof and diagnostics received [separate independent review](REVIEW_NOTES.md).

For disjoint S and R of sizes p ≥ 1 and n ≥ 3, count four-sets with exactly one S role both before and after a permutation of their union. Let k count S roles sent into R. By bijectivity exactly k R roles move into S. There are two disjoint possibilities.

1. The chosen S role stays in S. Choose it in p−k ways and the other three among the n−k R roles that stay in R.
2. The chosen S role moves to R. Choose one of k outgoing S roles, one of k incoming R roles and two of the n−k R roles that stay.

Hence the exact count is **(p−k) C(n−k,3) + k² C(n−k,2)**, with impossible choices contributing zero. For k = 0 it is positive. For k > 0 and n ≥ p+2, n−k ≥ 2 and the second term is positive. Conversely, if n ≤ p+1, exchange min(p,n) disjoint S–R pairs and fix every remaining role. At most one R role stays in R, so both terms vanish. Thus **n ≥ p+2 is necessary and sufficient for this role condition for every permutation**.

For p = 3 and k = 3 the counts for n = 4, 5, 6 are 0, 9, 27. This explains both the rejection and the nine surviving choices reported in the [Batch 29 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7934384450). The original n ≥ p+3 is sound. To infer a cover, every such typed set must hit the supplied masks. Other cover types can still work if the count vanishes. None of this weakens the hypotheses of X42L or proves a scheduling result.

## A path that needs two different covers

A new diagnostic changes the destination in the [Batch 29 X45 example](../batch29/README.md). It is related to the [corrected X47](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X47_REDUNDANCY_ORBIT_OBSTRUCTION_CORRECTED.md) and [X48](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X48_MIXED_PREFIX_COVER_RELAY.md) investigations, which were already counted.

Use two six-role circles numbered 0–5 and 6–11. Reserve the twelve consecutive four-sets and take the complements of the other 483 four-sets as the ordered roots. Move the even labels along the single cycle (0 6 2 8 4 10) and leave odd labels fixed. Every initial cover has two even labels and two odd labels, all in one block. Its image splits evenly between blocks. No starting four-cover can also be a final four-cover.

Each support has at least eight of twelve labels, so its complement can contain at most one four-set. At least 495−483 = 12 four-sets therefore work at any floor-safe state. This counting argument supplies only τ ≤ 4. We separately tracked every pair, triple and four-set in the replay. Roots are ordered by lexicographic omitted four-set, with ascending additions before ascending deletions. Each label is interpreted through the inverse of its owner permutation at the destination.

| Range of edits, counting the initial state as 0 | A four-set valid over the whole interval |
| --- | --- |
| 0–1,129 | {2, 3, 4, 5} |
| 229–1,392 | {0, 2, 7, 9} |

Both choices work from 229 to 1,129 inclusive (901 states). They share label 2. In fact every initial cover shares one or two labels with every final cover. **The set changes. Complete replacement of all its members is not shown.** Exactly two cover identities suffice on this path and one cannot. The edit count equals the endpoint symmetric difference. The 1,392 post-edit states comprise 396 at τ = 3 and 996 at τ = 4. The number of available four-covers ranges from 12 to 138. No rule for physically selecting or initiating the process follows.

## X46 and the strict boundary

For a supplied cycle of length ℓ ≥ 5, let Γ sum the numbers of missed four-windows across the labelled roots, counting repeated misses. A root meeting the cycle contributes the sum of max(0,d−3) over cyclic gaps of length d. A root avoiding the cycle contributes ℓ. Fewer than ceil(ℓ/2) misses leave more than floor(ℓ/2) valid starts, forcing two adjacent valid windows. A forward rotation carries the first onto the second. The same four labels hit every partial support that contains an old or new endpoint throughout this handover. X40L separately supplies the lower guarantee and renewal in the original family.

With two blocks of eight roles, all 560 complements of triples and the two residue masks D₀, D₂ give 562 roots. The four-cover count is C(16,4)−2C(12,4)+C(8,4) = 900 out of 1,820. The minimum number of roots avoiding any pair is 14. Both cycles have Γ = 0. The new explicit lexicographic path has 1,464 edits per block and 2,928 in total, attaining the endpoint difference. All roots change. Labels 0 and 2 hit the entire simultaneous union, so that shortcut is unsafe. Four disjoint supports at saturated floors would need at least 34 labels among 16.

Two reading details matter. The lower bound four on **floors** in §8 describes the saturated grades 4 and 13 here. Arbitrary allowed floors can be smaller. In §10, forward images of residue roles 0 and 2 go to 1 and 3. The actual labels in the fixed destination masks D₀ and D₂ have residues 3 and 1, respectively, by inverse image. Neither detail changes the proof.

For ℓ = 8, start with all 56 complements of triples. Write Wᵢ for the four consecutive roles starting at i, modulo eight.

| Added masks | Γ | Bad starts | Adjacent good pairs | Compatible among all covers |
| --- | ---: | --- | ---: | ---: |
| Complements of W₀, W₂, W₄, W₆ | 4 | 0, 2, 4, 6 | 0 | 62 of 66 |
| Complements of W₀, W₁ and their union | 4 | 0, 1 | 5 | 61 of 65 |

Equality cannot guarantee adjacency. The same summed count may also conceal overlapping missed windows. Even the first example permits non-window transport. The bound is sufficient only.

## Reproduction

These deterministic Python 3.12 checks are supplementary archive diagnostics. They do not represent a new numbered stage, a preregistered campaign or evidence of physical initiation.

```sh
python -I early.py > early.actual
cmp early.actual early.json
python -I cycles.py > cycles.actual
cmp cycles.actual cycles.json
sha256sum early.actual cycles.actual
```

| Script | Expected result | Bytes | SHA-256 of output |
| --- | --- | ---: | --- |
| [early.py](early.py) | [early.json](early.json) | 597 | `9e8e78cb3d160073816d7b4990a1ad99e3a4ff4451215e253db0555078ec0401` |
| [cycles.py](cycles.py) | [cycles.json](cycles.json) | 2,508 | `05b6b227240586f09c54813c6af57b7d99db9223d8925f1bfc7753850a288922` |

Both scripts reproduced twice. For the displayed A8 source design, all 300 pair graphs are single 22-cycles. In the destination the pair {0,4} gives cycles of lengths six and sixteen. For these exact labelled endpoints alone, processing slots in the archived order and adding before deleting realizes a 300-edit endpoint minimum. Every one of the 299 intermediate states has τ = 2, with τ = 3 at both ends. This direct path check is additional to the historical normalization argument. A9 has 2 of 9 and 12 of 27 admissible lower states in the two respective families. In A10 the scheduled route needs 68 edits each way against an upper bound of 168. All 21 label pairs block saturation and all 595 slot-pair unions keep τ = 3.

The role-count test uses one canonical permutation for each of 317 feasible (p,n,k) triples with 1 ≤ p ≤ 8 and 3 ≤ n ≤ 10. It does not enumerate every permutation. The two counting cases above prove why k suffices. A single valid instance with a wrong count, a forbidden lower crossing, a coverage gap, a restored endpoint mismatch, or a mismatch of frozen bytes would require revisiting the corresponding claim.

## Original sources

The five primary proofs are rows 874, 876, 879, 673 and 805. The remaining 14 entries preserve historical scope, status or review context. Row numbers are zero-based. Earlier X43, X45, X47 and X48 material adds no new inventory rows.

| Row | Source at `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0` | Git blob | Bytes | Role |
| ---: | --- | --- | ---: | --- |
| 672 | [A10_CLOSEOUT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A10_CLOSEOUT.md) | `619d362216b707bbf1ef6b729fd762e692fbedb1` | 3791 | Closeout |
| 673 | [A10_RECOVERY_TRAP_AND_MOVE_COMPLETENESS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A10_RECOVERY_TRAP_AND_MOVE_COMPLETENESS.md) | `36a03b8bafb039af8ca33538fa62211dfc3785b0` | 11611 | Primary proof |
| 674 | [A10_SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A10_SCOPE.md) | `97379ce729d27394881642cd18e7ba58d7aae9cc` | 2692 | Scope |
| 804 | [A11_X46_CLOSEOUT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X46_CLOSEOUT.md) | `3b065b4e41f357166c0e9f0878b466c0adb59cff` | 4175 | Closeout |
| 805 | [A11_X46_CYCLE_GAP_TRANSPORT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X46_CYCLE_GAP_TRANSPORT.md) | `8016ac69c74ad83cb30c4b67befbf6ded2a7f3c2` | 17084 | Primary proof |
| 806 | [A11_X46_SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X46_SCOPE.md) | `7f976e1caabecaff7838eb317cc39452fac6f829` | 4937 | Scope |
| 874 | [A7_FANO_EXCHANGE_OBSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A7_FANO_EXCHANGE_OBSTRUCTION.md) | `32fbe09548daf0c812352849f2ade72ca8d7ef2b` | 9131 | Primary proof |
| 875 | [A8_CLOSEOUT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A8_CLOSEOUT.md) | `afad949bea0ee29c2ce7fd6e00004437bc8731fd` | 3244 | Closeout |
| 876 | [A8_COMBINED_EXCHANGE_OBSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A8_COMBINED_EXCHANGE_OBSTRUCTION.md) | `bcf60e0d079acbfbdea719fc9af2c9c27512b7dd` | 12486 | Primary proof |
| 877 | [A8_SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A8_SCOPE.md) | `be3b58177e03536a533b281e2b90af6d52ce44bf` | 2272 | Scope |
| 878 | [A9_CLOSEOUT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A9_CLOSEOUT.md) | `2c2af745b6493cfa484a6d76872da6737d55f5e3` | 3849 | Closeout |
| 879 | [A9_DEFECT_BOUNDARY_RENEWAL.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A9_DEFECT_BOUNDARY_RENEWAL.md) | `896ff61a4ea2265a2b7521a84945b9227ad59a49` | 10734 | Primary proof |
| 880 | [A9_SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A9_SCOPE.md) | `422080c981e3142a8505a6dde5937cb55fc8c348` | 1546 | Scope |
| 885 | [INDEPENDENT_A10_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A10_REVIEW.md) | `a25710374df084481ff66eb21f52f4e4809a7491` | 9620 | Analytical review |
| 944 | [INDEPENDENT_A11_X46_PUBLICATION_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_X46_PUBLICATION_REVIEW.md) | `5c282198b9b4b8efcbaca2cb74eda410ae0cd690` | 6348 | Reporting review |
| 945 | [INDEPENDENT_A11_X46_WHOLE_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_X46_WHOLE_REVIEW.md) | `82b6355e98512547c0c87ace5e64a702ccb58938` | 8657 | Analytical review |
| 982 | [INDEPENDENT_A7_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A7_REVIEW.md) | `37077937d6ec5fb025ce7e8fa4e23457963f8ba4` | 6420 | Analytical review |
| 983 | [INDEPENDENT_A8_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A8_REVIEW.md) | `e3bd23f8d538c94baa3f45367bde38275442382f` | 11346 | Analytical review |
| 984 | [INDEPENDENT_A9_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A9_REVIEW.md) | `d2af73e2b67dc8e1a88137370bbb09b120d1e2e6` | 7628 | Analytical review |
