# Fixed anchor cut: independent review and narrow count correction

Gemini 3.1 Pro returned **REVISE** on initial packet `1dbcc1919ed35faa1802c65fbe9b82a45627283a`. [Action 47722968971, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47722968971) successfully completed the review and artifact audit. The reviewer independently verified the exact component proof, fixed-source detour, two immediate candidate repairs, and continuous-bit results. It identified one reporting error: 36 of 576 paths never leave the initial distant singleton, so there are 348 (not 384) first departures at rank 2→2, 192 at 3→2, zero at 3→3. The original replay in the immutable packet had the correct departure counts. The revised text implements the reviewer's exact correction. The revised replay explicitly records the 36 non-departures and asserts all categories; local rerun agrees with every previous replay value. No other claims changed. **The original review remains REVISE; no second review was requested.**

The user-facing hypothesis remains conditional: fixed anchors and exact rank under primitive edits imply that the distant singleton cannot change. No native enforcement, launch, delivery, provenance, or physical discovery follows from the tested guarded operation.

Original review artifact 16018297267 (`sha256:d64c44f2760f33d5cc172c61620d630a130e3a14848e586ae077f855caedbbea`); original audit artifact 16018074464 (`sha256:9b012884b3a42aff74c76505131cc986f13bbf89746fadb8ee012f129e4d8a3e`). Both ZIP digests, every member, prompt reconstruction and original local replay were verified independently.

```json
{
  "artifact_sha256": {
    "identity.json": "db5ea04d47c1b7033b53003dea25d00e831fb7c7f7675bbd6212081d0b7e67cc",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "94e2fdb0fd2e1f44ffe383e7de1671bd3e1879baad8f109d7687eb2bc0ba3eb8",
    "replay.json": "e51b22c76e536f3a9945b55d50c6a59c5df7f96bdf69a8eb5a05786a522155db",
    "request.json": "c22afb227637690c98980d8de99a4499cc4dbd5c3d0b8bc9921c6bb116c3b53f",
    "response.json": "6ea2ac49c1b6824a8ac38dd25f0e9136ada753db6fe9ef3a3fbdce9d7eb1b1a3",
    "review.txt": "790b617c236c83604e72e6c4cd8b06370ef5e8e90e9f8ac5ad62a84f51ae6d85",
    "v1653_fixed_anchor_cut.json": "a6ee6a009e8521430d2134599f4c38067cc7711900d11b7fa60e30dd59a6d56a",
    "verdict.json": "9938d2a27454132df6386db659b5aa9ac0d6d4acc1aafb383c6a5602656b62d3"
  },
  "attempt": "1",
  "run_id": "47722968971",
  "science_sha": "1dbcc1919ed35faa1802c65fbe9b82a45627283a",
  "workflow_git_oid": "42226bd14376d1e4049709e3d9ef708a2c6c6ec6",
  "workflow_head": "42226bd14376d1e4049709e3d9ef708a2c6c6ec6"
}
```
