# Independent review and audit: earlier disagreement address bits

Gemini **ACCEPTED** [the exact earlier-verdict result](P1_EARLIER_DISAGREEMENT_ADDRESS_BITS.md) in [run 47673721689 attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47673721689/attempts/1). Review and separate publication jobs succeeded. Both branch exposures have actionable grade information if read before the matched fork; identical receiver records plus any number of complete-view Boolean queries **at the fork** do not yield the address. The earlier grade answers are obtained by the replay, not by the unmodified worker.

Scope: “require a new feedback loop” means that using these *earlier binary verdicts* requires some currently unearned means to obtain, bind and retain them; a different justified source-of-information interface at the fork is not ruled out. One bit is sufficient when exactly one positive donor is promised and the stated exposures can be addressed; two are minimal for all four positivity patterns in the Boolean model. These are information bounds, not stock repair execution or physical events.

Separate artifact audit: downloaded artifacts 15998066205 and 15997584206, checked both ZIP hashes against GitHub and all nine raw member hashes, checked prompt from pinned sources and exact local replay against raw request, raw returned response/model, workflow head, run and attempt.

```json
{
  "identity": {
    "attempt": "1",
    "model": "gemini-3.1-pro-preview",
    "model_requested": "gemini-3.1-pro-preview",
    "prompt_sha256": "5ce866014709f5fd2aafb6cd17133d03ae834ef7620f08572daf59b3eedbf95a",
    "response_sha256": "531ec2073048026c5ed5b56527a2cfd23330d746d351932d941ef33a51f3bb81",
    "run_id": "47673721689",
    "science_sha": "7cc0e57f6d1bdbb98bd4484f30439e82b07ae6a8",
    "verdict": "ACCEPTED",
    "workflow_git_oid": "6f885921e3ae1d55a687a1c8b6860749c5638bfe",
    "workflow_head": "6f885921e3ae1d55a687a1c8b6860749c5638bfe"
  },
  "verdict": {
    "constructive_analysis": [
      "By proving that the necessary information exists at earlier frames but is not queried, the analysis pinpoints the exact missing causal link in the architecture.",
      "The identical Boolean signature at the fork across all 64 permutations rigorously proves that repeating or reordering queries at the time of the fork cannot recover the lost address.",
      "Any repair mechanism relying on this information would require a new feedback loop that queries the reader during these specific earlier exposures and retains the result into a native choice."
    ],
    "counterexamples": [],
    "findings": [
      "The script accurately traces the receiver's history and confirms it is identical from entry up to the matched fork across the tested sources.",
      "At the fork, all 64 ordered nonempty subcollections of the 4 original full views yield the exact same Boolean accept/refuse signature (26 accepts, 38 rejects) for all three active trials.",
      "Earlier frames (e.g., 1 and 7, or 1 and 9) exclusively expose one donor and yield distinct Boolean verdicts that successfully identify the source.",
      "The actual membership worker makes zero calls to the grade reader during its execution, meaning these earlier distinguishing verdicts are never observed or acted upon by the stock code.",
      "The two-bit lower bound is information-theoretically sound for distinguishing the four possible positivity patterns using only Boolean queries."
    ],
    "limitations": [
      "The blindness result applies specifically to the Boolean accept/refuse interface and the constant error message ('incompatible overlap sources') of the existing `glue_many` implementation. It does not rule out distinguishability if a different reader returned detailed mismatch coordinates."
    ],
    "missing_assumptions": [],
    "verdict": "ACCEPTED"
  },
  "files": {
    "earlier_disagreement_address_bits.json": "4f35ce7863204bbe04d31d223a1e06cdfe37d718329671096b6a3011707e9e9f",
    "identity.json": "426b3ec1a5c6ec441c0f974da17498d5e90830903605331ddf70715c0e8ffe9c",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "5ce866014709f5fd2aafb6cd17133d03ae834ef7620f08572daf59b3eedbf95a",
    "replay.json": "707b3a07bd70559ce82c7b3ce098cfe0f0780c69e0c496ea656c6c46d867b59a",
    "request.json": "7ea1ac24fe51f5fedee48f67d7448b741034e4dddfbbafd2ba31efa4b3b1e208",
    "response.json": "531ec2073048026c5ed5b56527a2cfd23330d746d351932d941ef33a51f3bb81",
    "review.txt": "f19b53af781f2504d99307aaece599067fdfd3253f6127aca86c61c6535a6222",
    "verdict.json": "ded3dce9254fe8f71fa1ea06f24ec368753172f35e748c0ade0a9720d6fc1226"
  },
  "review_zip": "e0693e55acfd094a070d2e998eb327ef64c6e3112d8757babf35fc23913af7af",
  "publication_zip": "9338d3458961e55f189b742d700fb4c3f267e5dfd40bfa7cba28566ac863cc83"
}
```
