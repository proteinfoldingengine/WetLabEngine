# Batch 31 · How can a safe sequence run out of moves?

At the end of 12,010 legal additions, 81,594 changes still separate the current state from the destination. **None can go next.** The first move out must undo work on a completed root. Yet the same endpoints admit a route that uses each required change exactly once. The choice of when to release protection matters.

A root is a labelled set. An edit adds or removes one label at one root, respecting its minimum size (floor). A cover meets every root. Write τ for the smallest cover size. Both endpoints here have τ = 4. The lower guard requires τ ≥ 3 at every step. The tighter requirement keeps τ in {3, 4}. A directed route toggles only the incidences that differ at the endpoints, each exactly once. A native route also permits temporary edits.

## What the archived proofs establish

| Proof | Conclusion and limit |
| --- | --- |
| I11 · row 677 | A proposed order works for the lower guard exactly when it respects every size floor and, at every prefix, each pair of labels is absent together from at least one root. At a root with no retained member of the pair, protection runs from the last old deletion (default 0) up to but excluding the first new addition (default n+1). A retained member makes the interval empty. The same event order has to work for all pairs. |
| X1 · 689 | Two roots finished first can strand all remaining directed changes. A different order reaches the same destination under the lower guard. This refutes extension of every safe prefix. Universal existence of some directed order remains unresolved by this result. |
| X2 · 684 | For target q ≥ 4, q−2 original floor-one slots suffice for a native path in {q−1, q}. Two protecting roots exchange duties across a six-edit change of one singleton. The proof uses inherited removal of upper excursions. |
| X3 · 686 | With q−3 original floor-one slots, the residual problem reduces to the inherited target-three result. At q = 4 one such slot suffices. The accepted revision correctly restricts the forced-label argument to candidate hitting sets. An arbitrary set may omit an anchor and immediately fail. |
| X4 · 679 | At target four one original floor-two slot suffices. The residual capacity exceeds the number of residual labels by at least one. The proof checks the upper bound during owner transfers. Its separate higher-target corollary needs q−4 original floor-one slots and a distinct floor-two slot. |
| X5 · 692 | A common original floor-three slot suffices **conditionally**. At each endpoint choose a triple in that slot meeting a four-cover. The actual other roots avoiding the triple must together require at least two labels to hit them. At saturation, three existing slots temporarily protect a swap. The family of all 20 triples on six labels fails this test at every slot, even though the archive records connectivity by a different theorem. |

The last four results allow temporary edits. Their inherited dependencies, including target-three connectivity, palette transpositions and upper-excursion removal where used, retain the scopes recorded in the sources. These statements do not settle the unrestricted all-floors-at-least-three case.

## The trap in X1

Use 15 roots. Each of the 12,870 labels is an eight-element subset S of the root indices with a copy bit. At state D a label is missing exactly at the roots in S. Every two eight-subsets intersect. A three-cover exists, so τ(D) = 3. For any proposed addition at i in S, a label with code (complement of S) ∪ {i} misses exactly one root in common with the proposed label. Adding it would make the pair a cover. There are two copies of every such partner.

The source A replaces roots 0 and 1 of D by singletons z₀ and z₁, the two copies of {7,…,14}. Both floors are one. The other 13 roots have size and floor 6,006. Expansion to D stays between A and D by inclusion, so every prefix has 3 ≤ τ ≤ 4. The destination C agrees with D on roots 0 and 1. The exact endpoint construction and the homogeneous equations proving τ(C) = 4 are in row 689. At D all 102,960 possible additions are blocked, and every deletion outside the two finished roots violates a floor. Only 12,012 deletions at those two roots remain legal.

## New checks on one fixed instance

The following results are December reconciliation work. The archived alternative promised only a lower bound. We fix a permitted assignment from X1 §4. Within each category sort by increasing eight-tuple, then copy, and give successive blocks of 858 labels the listed four-bit normals expressed as decimal integers. Both indices 0 and 1 present use (1,2,3,15), only 0 uses (4,5,6,7), only 1 uses (8,9,10,11), and neither uses (12,13,14). The root vectors in order are (8,4,1,2,3,5,6,7,9,10,11,12,13,14,15). For roots i ≥ 2, a label belongs to Cᵢ exactly when its normal has odd binary dot product with the root vector.

### One edit changes the highest cover size

Both completed orders use the same 58,384 additions and 35,220 deletions. Each repairs root 2 first, then 3 through 14, adding before deleting within each root. The remaining expansions finish roots 0 and 1. Only the position of adding W at root 0 changes. W, U, V and L are copy zero of {1,…,8}, {0,…,7}, {0,8,…,14} and {0,1,3,4,5,9,10,13}, respectively.

| Order | What happens |
| --- | --- |
| Finish 0 and 1 immediately | Stops at D after 12,010 additions. Of the remaining changes, 46,374 additions fail the pair test and 35,220 deletions violate a floor. |
| Add W at event 81,595 | Finishes all 93,604 edits. Just before W, τ = 5. |
| Move W to event 5,743 | Finishes all 93,604 in the same relative order for every other event. The whole route stays at three or four. |

During the first 5,742 edits, root 8 misses the two singletons and {z₀,z₁,U,V} covers every root. Once root 2 is complete it misses z₀, z₁ and W. Until the final expansions, any covering pair would need z₁ and either z₀ or W, so root 2 blocks it.

For the late order the two forced labels have the same normal 14. At prefix 81,594 a four-cover would contain both and at most two further normals. A nonzero vector orthogonal to those at most three distinct normals exists in four dimensions. It cannot be root 0 or 1 since both meet normal 14. Thus a root among 2 through 14 misses all four. The set {z₀,z₁,W,U,L} works, proving the peak is five.

For the early order {z₁,W,U,L} hits all roots immediately after W. It meets both the initial and final supports at each remaining root, so it survives each expansion followed by contraction. Right after the edit, z₁, W and copy zero of {0,1,2,3,4,5,6,9} already suffice. During the final expansions, inclusion in C gives τ ≥ 4 and the four-cover persists. This proves a directed path in the tighter band without invoking normalization.

### How much freedom returns after undoing one addition?

Delete label x at completed root r in {0,1} at D. Its missed set becomes S ∪ {r}, of size nine. Reintroducing x at any one of the eight roots in S leaves eight misses, still intersecting every other eight-code. No other label can be added anywhere. At least one of its two private partners is unchanged. Two consecutive additions of x at distinct roots of S would leave seven misses, and the complementary eight-code supplies a covering partner. Restoring x at r simply returns to D.

For this fixed C, among the eight moves exactly **one to seven** are destination additions at roots 2 through 14, depending on the deletion. This holds for all 12,012 exits and for all 12,010 penultimate states obtained by withholding a noncommon expansion. In the latter states the last expansion into D is another legal choice. This counts available next steps only. It does not guarantee completion from any of them.

## What this changes in the hypothesis

An available edit, a complete sequence and a reason to initiate that sequence are three different claims. A local check can be exactly right and still allow the last useful option to disappear. Even a one-event change in timing can change how much collective protection the route requires. The supplied endpoints, floor constraints and order in this example leave the origin of an operation open. No quantum mechanism or physical time follows from the incidence construction. [Recurring patterns](../RECURRING_PATTERNS.md).

## Reproduction

Use Python 3.12 with assertions enabled from this directory. Each script is independent and uses the standard library. Compare stdout byte for byte with the adjacent JSON. Each was run twice with different hash seeds.

```sh
set -e
for test in prefix31 branch31 anchors31
do
  for seed in 11 37
  do
    PYTHONHASHSEED="$seed" python3 "$test.py" > "$test.actual"
    cmp "$test.actual" "$test.json"
  done
done
```

- [Interval and route replay](prefix31.py) · [output](prefix31.json). For two disjoint swaps on four singleton roots, the interval test agreed with direct checks of six pairs at every prefix of all 40,320 orders. Only 72 satisfied both the floors and the pair test.
- [One-deletion check](branch31.py) · [output](branch31.json). The two histograms separate arbitrary first deletions from omissions reachable along the original expansion. The counts exclude restoration at the deleted root.
- [Anchor diagnostics](anchors31.py) · [output](anchors31.json). These include 408 six-edit exchanges and 816 controls removing a guard, a q = 5 preparation reaching six, 6,273 exact-four examples among 16,384 small families, a 42-edit buffered transfer, and 54 saturated swaps across 32 paths. All 162 missing-reserve controls admitted a pair cover. These are finite checks of individual mechanisms.

## Original sources

All 23 texts match the [frozen inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/88766aef59e9d0017e3d2e663a4b9c2f0653b0ef/docs/research-documents.json) in byte length and Git blob identity. Each proof also matches the SHA-256 recorded in its historical review. The [screening update](status.json) extends [Batch 30](../batch30/review-status.json) to 654 of 3,258 distinct texts, with 198 directly reviewed, 456 screened by the coordinator and 2,604 unread at submission. The six original receipts support the bounded analytical claims. They predate these replays.

| Row | Source at the frozen revision | Role | Bytes | Git blob |
| --- | --- | --- | ---: | --- |
| 675 | [A11_EXTENSION_CLOSEOUT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_EXTENSION_CLOSEOUT.md) | Closeout | 4,629 | `14c6e0e9a696ada5c3e5b2ee32e7706f889b98a3` |
| 676 | [A11_EXTENSION_SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_EXTENSION_SCOPE.md) | Scope | 1,659 | `6b57de774d2d455659d3f9e43b4929c61e0d563d` |
| 677 | [A11_GLOBAL_SCHEDULE_REDUCTION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_GLOBAL_SCHEDULE_REDUCTION.md) | Proof | 9,370 | `02324d7054b847a0c105b95e2eec3e918483b0d1` |
| 678 | [A11_PAIR_ANCHOR_CLOSEOUT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_PAIR_ANCHOR_CLOSEOUT.md) | Closeout | 4,029 | `f998063a0e554a655acdd672cb46db9ef60bcdb5` |
| 679 | [A11_PAIR_ANCHOR_CONNECTIVITY](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_PAIR_ANCHOR_CONNECTIVITY.md) | Proof | 16,385 | `79903ab4d85378d2a9eef6c908dce7711dcae896` |
| 680 | [A11_PAIR_ANCHOR_SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_PAIR_ANCHOR_SCOPE.md) | Scope | 2,551 | `325cea1b5ca87c4b95b0a7b8cfa069e163a71dbb` |
| 682 | [A11_RENEWABLE_ANCHOR_CLOSEOUT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_RENEWABLE_ANCHOR_CLOSEOUT.md) | Closeout | 5,219 | `3520650e6d0bd3f7b37b35d55e6e1ae6b00ea3cd` |
| 683 | [A11_RENEWABLE_ANCHOR_SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_RENEWABLE_ANCHOR_SCOPE.md) | Scope | 2,124 | `3da2afa1e953b12bd6b932916f26b1bb50268650` |
| 684 | [A11_RENEWABLE_SINGLETON_ANCHORS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_RENEWABLE_SINGLETON_ANCHORS.md) | Proof | 12,853 | `f4c295a21a545be746def65acb4fe38c781e3f14` |
| 686 | [A11_RESIDUAL_THREE_ANCHOR_LIFT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_RESIDUAL_THREE_ANCHOR_LIFT.md) | Proof | 14,562 | `5f541b6502bcfb1ab7882fb98946cb3ee60ad8cf` |
| 687 | [A11_RESIDUAL_THREE_CLOSEOUT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_RESIDUAL_THREE_CLOSEOUT.md) | Closeout | 7,211 | `93b9c4b675800c736564d0d05b692a27c5230f2d` |
| 688 | [A11_RESIDUAL_THREE_SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_RESIDUAL_THREE_SCOPE.md) | Scope | 2,394 | `8c722db41786070f68690e5e226e3236d54503d8` |
| 689 | [A11_SAFE_PREFIX_NONEXTENSION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_SAFE_PREFIX_NONEXTENSION.md) | Proof | 12,116 | `415a2d5d9a9575a086e0613041a4f0ec8680df2b` |
| 690 | [A11_SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_SCOPE.md) | Scope | 1,717 | `aa8c4c8d86df0592193fe9342766eddba5d778d7` |
| 691 | [A11_TRIPLE_ANCHOR_CLOSEOUT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_TRIPLE_ANCHOR_CLOSEOUT.md) | Closeout | 5,301 | `52e4977afb97f9437cd7b846ac56c0d10bbec9f5` |
| 692 | [A11_TRIPLE_ANCHOR_RENEWAL](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_TRIPLE_ANCHOR_RENEWAL.md) | Proof | 13,130 | `a799c157067a137756f2bfe0b63dcf78e806ca4c` |
| 693 | [A11_TRIPLE_ANCHOR_SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_TRIPLE_ANCHOR_SCOPE.md) | Scope | 2,403 | `40a73e0fce0b779ca79d00687037f2812d428fdf` |
| 886 | [INDEPENDENT_A11_ANCHOR_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_ANCHOR_REVIEW.md) | Review | 7,860 | `985750d1aeb89fd7d1af90db50b39e6fad5efcb5` |
| 887 | [INDEPENDENT_A11_PAIR_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_PAIR_REVIEW.md) | Review | 10,224 | `26fe31c8eb861fb8bb1099fc7dcc62c04858939b` |
| 888 | [INDEPENDENT_A11_PREFIX_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_PREFIX_REVIEW.md) | Review | 5,482 | `961d2d6e4e44d3bded596e0a9a3d0f0b77751f3f` |
| 889 | [INDEPENDENT_A11_RESIDUAL_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_RESIDUAL_REVIEW.md) | Review | 10,080 | `cff8c82b67995be7d07fe12b1287734d9bc51d3e` |
| 890 | [INDEPENDENT_A11_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_REVIEW.md) | Review | 9,567 | `5b63687f29ed8431913275e12ad4de34379c9467` |
| 891 | [INDEPENDENT_A11_TRIPLE_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_A11_TRIPLE_REVIEW.md) | Review | 13,369 | `3896a359c807efe98abab953bea80aa7d36906dc` |
