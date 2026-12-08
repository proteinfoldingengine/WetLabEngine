# Independent review receipt: last-witness cut

Science `587279026b943f2a82da47f6bf92ee896219b293`; workflow `3cf47caf250eca6e141994681240fb0b4fada461`; [run 47692172859, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47692172859). The pinned stock replay, Gemini whole-argument review (`gemini-3.1-pro-preview`, **ACCEPTED**), and separate publication audit succeeded. A local exact replay reproduced the archived JSON bytes; the separately downloaded ZIPs matched GitHub digests and all raw members matched the publication manifest. All source bytes and ordered prompt were reconstructed from the immutable science commit. The captured request carries exactly that prompt; the model ID and raw response digest match its identity record.

Scope: the e1 arm requires no transfer at the e4-specific cuts **4 and 10**. It does require one at **13**; interpret the review's shorthand accordingly. K is the **union of the per-chart intersections through the fixed history**, not a global intersection of current supports. A compatible current collection need not retain the original. The control proves observational equivalence iff the projections onto K agree for the same fixed history. Only the two-chart exact-cover, nonnegative, empty-gain/P1-loss/chain-transfer semantics are accepted. The stock recursive loss and role transport copy masks, not grades; neither this atomic grade update nor its native enforcement is derived.

```json
{
  "identity": {
    "attempt": "1",
    "model": "gemini-3.1-pro-preview",
    "model_requested": "gemini-3.1-pro-preview",
    "prompt_sha256": "5c7d2236a5baf155cf84e4621be104e6b4d796ae36b86db4f0f9b0f9bea8bda7",
    "response_sha256": "4048c965f764ea5f63703691ff514e01df07cc3bfacea9fd433cdf344ad41cc7",
    "run_id": "47692172859",
    "science_sha": "587279026b943f2a82da47f6bf92ee896219b293",
    "verdict": "ACCEPTED",
    "workflow_git_oid": "3cf47caf250eca6e141994681240fb0b4fada461",
    "workflow_head": "3cf47caf250eca6e141994681240fb0b4fada461"
  },
  "source_sha256": {
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_LAST_WITNESS_CUT.md": "7a135151df3896585fb68c6125bb22573ffc0503c0d3d09a9b9d5eed7d1053c5",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/p1_last_witness_cut.py": "36cdcce34a1002c1b4a7fee01005c12fbc82cf046a81f20575b2234fa68b50f2",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_SINGLE_EMPTY_GAIN_DIAGNOSIS.md": "5538461ad4cb65db876099bc79ee398c2aca526f54910290e4190a5e359a174c",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/v1653_return_joint_grade.py": "69ade489ef45ef38528cbeda460e45b842aa2c01ee607a9f4c824d76dd3b6532",
    "ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/engine.py": "e8d777649a73d71f14f598a6b55a5e7b325cc86ac5e47130b5ed02b394a904ba",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py": "c134d1de7b9e16495a07ab2dc1e7a1ed3b4e7bc4661776ca20961e606732d4a8",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/verifier.py": "846cf7d286d48634ed869aef9ca94631b5c1ae54d62a6e5412e07add2be4e54a",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/coverage.py": "fc3b98a3ca9d2932bc08597bc200ad2aa2f0aea15da2a4f247683342f4827068",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/feasibility.py": "18c4757d7c01e610966f6f38babf1c555efd3d8b0579e655092d1eb9ad5fe015",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py": "f670588f01946b0d7ed8b00ada88a3f490c929128187b8ecd6f6ae712d3f8d81"
  },
  "member_sha256": {
    "identity.json": "7693c1f425ab10e8b33bd4cd2f2c7d7abb6ad6dc3eec303dba04aa2b45fc7846",
    "last_witness_cut.json": "b7056086827a95d9a86de049f36211fd2115f463341df97f5ba8ceb34ec414b7",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "5c7d2236a5baf155cf84e4621be104e6b4d796ae36b86db4f0f9b0f9bea8bda7",
    "replay.json": "dcac1c3490f92684ac5fcb63cea2672d82e30882a5f681333a5cd2a0d5a932d1",
    "request.json": "018c5fdc0801932da2c918aaaa7b81b3d2c5d4c3d28b6248ddc1594617f4bb36",
    "response.json": "4048c965f764ea5f63703691ff514e01df07cc3bfacea9fd433cdf344ad41cc7",
    "review.txt": "a013518385e76c021da0c565ab51a214e3654980cf93c2804546d68656113a5a",
    "verdict.json": "57c16e6a5b70830ccf08ca5dadf67cb60f11d8d697d3e2338891cab9ea5f5c65"
  },
  "zip_sha256": {
    "review.zip": "b59355af03344852fc3c127ae88f961145370adc4120f59b44bb09c84d68941e",
    "pub.zip": "3ad954e9e87408ec115de02f985651456371deb488972710f7b6c616de75af8f"
  },
  "artifact_ids": {
    "review": 16005199523,
    "publication": 16005259220
  }
}
```
