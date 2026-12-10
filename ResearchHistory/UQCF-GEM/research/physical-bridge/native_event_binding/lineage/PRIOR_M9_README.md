# M9 retained-child continuation audit

Local retrospective source-excerpt replay, December 8, 2026 (Arizona). Native physical bridge remains NOT_DERIVED. This is not a GitHub Actions run or independent review.

## Sources and scope
- v16.54 at `a016384bf0a1dfa0c703715148af2c4276441c18`: `model.py` exact blob `a4a6407990c36084ab3b6e8e7da9022a4f9d63a8`; original `result`, `guards`, `native` function bodies in `mechanisms_excerpt.py`; original `case`, `guard_case`, `m9` bodies in `universe_excerpt.py`.
- v16.53 at `f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8`: original `vertices` and `clear_role` function bodies from producer.py (blob `0501a1b32c0a660646ff95ecbb8a37a8f2e04b80`). The local binding adapter loads those excerpts, not the repository's git-based binding procedure. No producer control-flow changes; this audit does not reproduce the full certification harness.
- `audit.py` checks all four original M9 cases. The independent checks use exhaustive label-subset hitting numbers, rather than the producer's dynamic program, and check each primitive nested edit, nonempty fixed-palette nesting, exact interior, root deviation <=1, exact endpoints and boundary projections. The original M9 category allows other full holdings and is not the #191 unique-full-root signed category.
- `expanded.py` runs the same producer on all 92 full-slot M6 guard-case parameters (four original M9 cases, 88 additional retrospective controls). It groups cross-run deletion records by either the complete indexed parent tuple or the particular child support, together with same h, q, child index and scheduled removal label. Comparisons are not independent statistical trials.

## Reproduce
Python standard library only: `python audit.py` and `python expanded.py`. Outputs are `results.json` and `expanded_results.json`. `SHA256SUMS` covers source excerpts, adapter, scripts, output and this document.

## Results
Four original cases: 392 parent edits, 730 nested edits, 169 clearances; 79 consume an incidence written by an earlier clearance at that same leaf. In the first case leaf 15 changes 1->3 at parent step 3, then 3->4 at step 4 (zero-based parent steps). No repeated complete parent table with different nested state, or conflicting clearance decision at the same local support/loss within those four runs.

92-case panel: 11,602 parent edits, 19,374 nested edits, 3,886 clearances (1,744 consume earlier written leaf labels), 1,915 losses without clearance. All audited paths satisfy the stated constraints. Across runs, 31,848 local support/loss-matched pairs include 1,418 clearance-vs-no-clearance pairs (408 with the cleared label written by an earlier clearance in the clearing arm), 1,411 different clearance destinations/replacements where both clear, and 379 with the same active set but different owning leaf. 51 pairs with identical local leaf states and different previous overwritten label (or no previous clearance) have the same local response. Across 22,212 complete indexed parent state/loss-matched pairs, none has different nested holdings; this is a bounded negative finding, not a general theorem.

One clear matched control: h=2, q=3, child 16, parent support {0,1,3,4}, scheduled deletion of 3. Shift 0, reversal 1: at parent step 20 leaves 17,18 hold 4,3; leaf 18 obtained 3 from 1 at step 6; clearance writes 0 at leaf 18 and deletes 3 there. Shift 5, reversal 0: at step 50 leaves hold 0,1; no clearance, only parent removal. Other parent rows differ. Different supplied target/shift and resulting schedules remain inputs. In the source, active leaf occupancy is read and the smallest spare role is selected; this is a same-call state-dependent repair, not native determination of the parent edit or source-authenticated P1 information transfer.
