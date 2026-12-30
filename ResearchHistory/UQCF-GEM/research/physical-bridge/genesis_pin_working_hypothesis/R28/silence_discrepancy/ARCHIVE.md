# Batch 76 follow-up · How many forbidden connections must be admitted?

This is a separate fixed-table test extending the [original calculation](../archive_reconciliation/batch76/README.md) and [Grok's one-error check](../archive_reconciliation/batch76/GROK_REVIEW.md). No new archive rows are credited. It does not prove the quantum result.

**Rules.** Hold all original strict middle events free and unchanged. Keep all 380 events in that middle-event check. For designated rows and targets write E for allowed pairs and N for those in E without a strict middle. Every member of N must pass through an added state. All inputs using that state may combine with all its outputs. A state is therefore a rectangle. Cost counts distinct forbidden pairs admitted by the union of rectangles. No deletion, bypass or recomputation of the causal order is allowed. A bypass would make the extra-state count zero.

| Rows and targets | Allowed | Required | Exact minimum extra states | Single permissions that reduce it |
|---|---:|---:|---:|---|
| First 10 × 5 | 20 | 16 | 5 | None of 30 |
| Second 10 × 5 | 20 | 11 | 5 | Only 210 → 282 gives 4 |
| Both sets, all 20 × 10 comparisons | 77 | 47 | 10 | Only 192 → 332 gives 9 |
| Include row 208 as well | 78 | 48 | 10 | None of 132 |
| All 370 non-target events and the same ten targets | 1,629 | 224 | 10 | At least 13 added pairs to use nine |

The [verifier](threshold.py) finds one required pair per column, pairwise incompatible with sharing a rectangle, for every asserted unchanged small minimum. The exceptional cases have an explicit column merge and a matching lower certificate. Without free reuse neither separate pattern nor the 20-row joint table permits any single-cell saving.

**Why 13 is exact.** With at most nine rectangles touching ten required columns there is a smallest nonempty subset S incident to fewer rectangles than columns. Every column is required, so |S|≥2. If any incident rectangle met S at only one column, deleting that column would give a smaller deficient set. Hence every row with exactly one permitted column in S and that entry required must admit at least one forbidden pair in that row. Different rows give distinct pairs.

For the 370-row table the minima of that count by subset size 2 through 10 are 17, 13, 15, 15, 14, 14, 15, 16, 21. The unique minimizing subset of the 1,013 tested is {286,229,282}. Use one rectangle for each of the other seven columns. Pair {286,282} and {229,282}, assigning each required entry to a containing pair that adds fewer permissions in its row. The verified union admits exactly 13 forbidden pairs. The lower bound need not be tight for other tables.

Run python threshold.py ../archive_reconciliation/batch74/events.txt to reconstruct all 370 embedded rows using the original integer comparisons. With no argument it uses their embedded masks only. This result depends on the chosen target set, unrestricted recombination and mandatory intermediates. It implies no spatial dimension or physical transfer.
