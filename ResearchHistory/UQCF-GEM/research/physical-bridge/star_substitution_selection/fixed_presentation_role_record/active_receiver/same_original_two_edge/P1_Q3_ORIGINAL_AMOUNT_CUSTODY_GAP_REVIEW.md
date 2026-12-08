# Independent review and audit: original amount custody gap

Gemini **ACCEPTED** [the matched-stock custody result](P1_Q3_ORIGINAL_AMOUNT_CUSTODY_GAP.md) in [run 47670465510 attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47670465510/attempts/1). Review and separate publication jobs both succeeded. The direct handoff preserves both donor amounts through the matched cut under W1/W2; the relay preserves A19 quantities but has an earlier uncovered cut, so its original quantities are not forced. This does not undo the reviewed support-dependent cut.

Scope corrections to raw wording: node 5 is the common **parent**, not a leaf. The witness perturbations preserve all subtree sums at vertices other than 6 and 8. Grounded scalar work distinguishes some alternatives from zero; its degeneracy is between the specified equal-norm dipoles (5,0), (3,4), and (0,5). Neither the introduced mathematical grade shifts nor grade acquisition are stock executions. A positive direct-window proof is conditional on W1/W2 and starts just before the first clearance, not at invocation.

Separate artifact audit: downloaded artifacts 15996722469 and 15996124251, verified both ZIP hashes against GitHub and nine member hashes, recompiled exact probe bytes and pinned prompt checked against request, verified raw model response, workflow head, run and attempt.

```json
{
  "identity": {
    "attempt": "1",
    "model": "gemini-3.1-pro-preview",
    "model_requested": "gemini-3.1-pro-preview",
    "prompt_sha256": "5f7ea2cd2bc62eed76fe85c6a572a0adb4bfa418387593318ed268acb9ca0069",
    "response_sha256": "edb11579290b59e46ce8a4ee20d0f361af646e3a08a0841196af06f70e74a1d5",
    "run_id": "47670465510",
    "science_sha": "6a80f96a2341a367358bb36ef7aac00049b57184",
    "verdict": "ACCEPTED",
    "workflow_git_oid": "d29c9fb2fb147603dde1fcc6c9216928f4197aba",
    "workflow_head": "d29c9fb2fb147603dde1fcc6c9216928f4197aba"
  },
  "verdict": {
    "constructive_analysis": [
      "The demonstration highlights the fragility of whole-chart temporal continuity (W1) in the presence of concurrent edits in disjoint regions of the tree.",
      "To rigorously prove custody, the physical bridge must either establish a stronger continuity hypothesis or rely on the direct path (B) which avoids the relay gap.",
      "The fork in obligations between direct and relay paths is a significant structural feature of the q=3 clearance, surviving even when the final equal-support endpoints agree."
    ],
    "counterexamples": [
      "A shift of `dx` at leaf 6, `dy` at leaf 8, and `-dx-dy` at leaf 5 introduced at frame 19 perfectly satisfies W1 and W2 while altering the amounts that eventually reach Role 1."
    ],
    "findings": [
      "The W1/W2 hypotheses are insufficient to guarantee original amount custody on the q=3 relay path (A) due to a temporal continuity gap at A18->A19.",
      "At A18->A19, Role 3 is the sole holder of leaves 6 and 8, but its mask is edited (loses exterior leaf 4), which suspends the whole-chart W1 condition.",
      "A dipole shift adding to leaves 6 and 8 and subtracting from leaf 5 preserves all P1 subtree sums for other roles (which hold 5 but not 6 or 8) and perfectly satisfies W2 overlaps.",
      "The direct path (B) does not suffer from this specific gap, maintaining an unchanged holder for the leaves throughout the relevant window.",
      "The unit-edge work diagnostic does not distinguish the shifted amounts, as the dipoles have no upstream drop on the grounded unit-edge tree."
    ],
    "limitations": [
      "The counterexample is a mathematical construction allowed by the historical W1/W2 hypotheses, not a claimed physical phenomenon or execution.",
      "The gap could be closed by introducing a separately justified continuity law (e.g., local support continuity) or an unchanged holder, neither of which is inferred here."
    ],
    "missing_assumptions": [
      "W1/W2 lack a partial-chart or vertex-wise temporal continuity rule that would preserve grades on unedited subtrees of an edited chart.",
      "The stock exterior cut manipulates masks only and does not inherently enforce P1 projection continuity on the grade payload without additional physical inference."
    ],
    "verdict": "ACCEPTED"
  },
  "files": {
    "identity.json": "9edf81a6dd5e0b21af975714ab74e725304da63552204774b834f57e96e99409",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "5f7ea2cd2bc62eed76fe85c6a572a0adb4bfa418387593318ed268acb9ca0069",
    "q3_original_amount_custody_gap.json": "fb7e91277eba3260d81e832b8f732b2694b97ccdf2a3fc753121bceff508ff2e",
    "replay.json": "8c201972143b0bc5f66af4a3f984db5db6bf88bf9436b91e765e26fd091a3be7",
    "request.json": "a3fcd0985aa6b9224f58f272f8ac88f58b3e71eb9c9539dd857908a4b2f8f1ce",
    "response.json": "edb11579290b59e46ce8a4ee20d0f361af646e3a08a0841196af06f70e74a1d5",
    "review.txt": "9f81f01b5502847f425719770d166a65cf0133a4cc90dca4db8574b11d8387f5",
    "verdict.json": "ec00cda8f2daf1d1ce110e10eba9b3d3c9cc971de724e6aee87b7f11bda8057f"
  },
  "review_zip": "7413488ed642bc805768575c896e471d2c6d0cf8cf818fbe3d3896b669e98bf3",
  "publication_zip": "ad9343655126e11c4104c543ba2d16257e03e5bcc84698f79d6a9473abce7051"
}
```
