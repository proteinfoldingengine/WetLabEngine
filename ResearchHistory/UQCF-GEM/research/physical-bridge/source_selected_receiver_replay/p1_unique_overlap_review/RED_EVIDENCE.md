# Preserved RED evidence and correction chain

## Failed frozen execution

- Workflow run: https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/46467790219
- Workflow commit: `a20f523bf386d03b5badc715ab9110ab575410a8`
- Producer job: `142021116875`
- Result: `failure`; checker job `142021897985` was skipped.
- Failed step: `Produce complete frozen universe`.
- Exact failure: producer line 146 asserted that physical first-leaf counts for sites 6, 7, and 8 were each 8,640; the assertion raised `AssertionError`.
- Publication consequence: the producer exited before artifact upload, so no positive campaign artifact was published from this run.

The mathematical enumeration was not silently relaxed.  Inspection found an implementation error in the diagnostic counter: the producer incremented once per receiver-leaf order, outside the label-order loop, whereas the frozen contract counts presentation pairs and therefore requires one increment per label presentation.  The independent checker had the same placement error.

## Correction chain

- `542219e...`: temporarily paused the workflow trigger so correction commits could not be mistaken for a new frozen execution.
- `30b902f...`: corrected independent checker multiplicity counting.
- `e431c566d7d8bb990bd90ab7e6ccd93b426c24c5`: corrected producer multiplicity counting.
- `ecf21bef1ca7759e78a6a6a7dfbae028eed11aad`: restored the same frozen workflow and triggered the corrected execution.

No frozen domain, state, expected summary, rejecting control, stopping rule, or stock source blob changed.

## Successful corrected execution

- Workflow run: https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/46468366142
- Workflow commit: `ecf21bef1ca7759e78a6a6a7dfbae028eed11aad`
- Producer job: `142023186799`
- Checker job: `142024306842`
- Result: `success`.
- Producer artifact id/digest: `15402461461` / `5bfb9fab400646e4d8df8c8892162e55a6ce877a9fa0fcc4348246b3cc4e842c`.
- Checked artifact id/digest: `15400988934` / `6d27b443f98253a9296bfb7182817b27f28df7c8f3f2c597064f152190bd6fee`.

The corrected producer and checker independently report 25,920 presentation pairs, 8,640 occurrences for each physical first leaf, the two frozen default summaries, identical canonical-row digest, reconstructed rejecting controls, and `PASS`.
