# Prospective P1 compatibility-fiber growth after each actual q3 donor-side erasure

Date: 2026-12-06 America/Phoenix. This is a **separate new prospective test**, registered after [LIVE_GRADED_RECEIPT_CONTRACT.md](LIVE_GRADED_RECEIPT_CONTRACT.md), before implementing or executing its candidate-grid enumeration. It does not retroactively change the previous protocol or revise its source-blind zero-extension predictions.

## New question

At the real q3 frames19–23, a donor original grade g_a=a e6+(1−a)e8 is held in role3. When receiver role1 gains leaves6 then8, P1 compatibility with the donor constrains the receiver grades at frames20 and21. But when donor role3 subsequently drops site8 and then site6, its original P1 view coarsens to the common ancestor5, potentially removing exactly the overlap constraints that fixed the receiver's source amounts. Determine the full **nonnegative compatible candidate receiver-grade fiber**, assuming all other role grades are their correct current projections of the same original g_a, but allowing receiver role1 grade to vary while preserving its original frame19 marginal e5.

## Fixed original stock data and grading

- Same pinned original v16.53 q3 A frame19–23 four mask edits, original A/B path verifier, same v16.23 `glue_many` and v16.25 `push_between`, all exact pinned blobs and grade loader as in first contract.
- Same source test values a ∈ {0,1/4,1/2,3/4,1}, one total nonnegative extensive P1 site unit.
- At each q3 frame t=21,22,23 the receiving role1 view holds both leaves6 and8. Independently choose receiver candidate
  `R_t(b,c)=b e6+c e8+(1-b-c)e5` for b,c in {0,1/4,1/2,3/4,1} and b+c<=1 (15 total) — **not** an original q3 receiver operation. All other role grades are exact P1 projections of g_a at the same original mask frame.
- Evaluate exact archived `v16.23 glue_many(...,positive=True)` for each candidate, record every accepted (b,c) and reconstructed full grade, and check P1 retraction of the candidate to the actual role1 frame19 subset equals e5. Do not prefilter candidates by the expected conclusion.

## Registered predictions and adverse controls

F1. At frame21 (before the donor releases any leaf), the only compatible receiving candidate is `(b,c)=(a,1-a)`. Accepted count = 1 for every a. Original `glue_many` reconstructs exactly g_a.

F2. At frame22 (after donor loses site8 but still holds site6), the donor's surviving grade only fixes leaf6 amount `b=a`. Receiver site8 amount is unconstrained beyond nonnegativity and old marginal:
  `0<=c<=1-a`.
On the quarter grid the accepted counts across a=0,1/4,1/2,3/4,1 are `[5,4,3,2,1]`. The compatible reconstruction is `a e6+c e8+(1-a-c)e5`, which can differ from original g_a. The original grade identity *can be retained* if receiver already held the correct grade at frame21; this test asks whether current compatibility **alone** still forces it if no such receiver memory was earned.

F3. At frame23 (after donor also loses site6), neither original leaf is retained outside receiver role1. All **15** quarter-grid receiver candidates are compatible for every original a. The gluing result equals the receiver candidate on sites5,6,8. This does **not** mean the stock worker actually chooses any of them or that the original role source is physically destroyed; it is an identifiability statement about the available current views.

F4. For every a, the grade-blind original zero-extension candidate (b,c)=(0,0) is **rejected** at frame21, compatible at frame22 iff a=0, and compatible for every a at frame23. This must agree with the first preregistered test without editing its predictions.

F5. If donor role3 kept a source-grade side record in another auxiliary state, the missing amount might still be recoverable; that is OUT OF SCOPE because no original stock worker grade record/input exists. These fibers concern only the current P1 graded views specified above. The chronological order is inherited from `clear_role` and does not represent physically derived time.

F6. Test full recombination using original v16.23 with exact independent pushes; use all 5×15×3 candidate gluing calls and assert accepted sets and reconstructed grades, not only counts. Controls a=0,a=1 and a=1/2 must be included. Keep the test script separate so its failure can be localized.

## Scientific limit

A positive result would identify the exact **site-by-site grade-information deadline** in a real original native q3 *support* copy, sharpening the earlier all-or-nothing final erasure statement. This still would not create the missing graded receiver-access mechanism: each call to `glue_many` is an explicitly supplied diagnostic, and the candidate receiver grades are not original stock actions. Keep PR draft; seek independent whole-argument review. No physical quantum or emergent-geometry signal is claimed.

**Status:** prospective test. native_bridge=NOT_DERIVED.
