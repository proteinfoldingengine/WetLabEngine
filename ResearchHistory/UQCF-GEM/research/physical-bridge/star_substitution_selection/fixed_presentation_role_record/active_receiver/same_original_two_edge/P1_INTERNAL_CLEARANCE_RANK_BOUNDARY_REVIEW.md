# Independent review and audit: stock ternary revisit rank boundary

Gemini `ACCEPTED` [the exact rank theorem](P1_INTERNAL_CLEARANCE_RANK_BOUNDARY.md). [Actions run 47661490507, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47661490507/attempts/1); review and publication jobs both successful. The reviewer independently checked the width-two target for r=1 and r=2, first-child role allocation, clearance rank cases, the six-edit versus zero-edit distinction, and exterior invariance. No same-scope counterexample was returned.

The proof applies only to the specified Z tree, inner q=2, outer q in {1,2}, a fixed supplied palette, and successful stock calls. The cited regression set is not an exhaustive test of raw inputs, and the exterior may change continuation/legality. This neither discredits the observed earlier handoff nor turns it into receiver-owned acquisition. When the moved pair is actually read as anchor, the second call does not edit. When the second call edits, it rewrites the singleton's relocated role with the pair carrier untouched by clearance. No grade, provenance, clock, or physical interpretation is established.

Separate audit: retrieved two artifacts and checked ZIP SHA-256 against GitHub metadata, matched all nine evidence hashes against the publication artifact, reconstructed the review prompt from pinned sources and exact local replay bytes, verified request/response/model identity and the head/run/attempt, and checked both jobs separately. Artifacts: 15992023818 (p1-internal-clearance-rank-boundary-publication); 15991754663 (p1-internal-clearance-rank-boundary-review).

```json
{
  "identity": {
    "attempt": "1",
    "model": "gemini-3.1-pro-preview",
    "model_requested": "gemini-3.1-pro-preview",
    "prompt_sha256": "0ea965e18777e94d53d43d8e7e8806fa51cb8077e2b824114226dc4a85a51a25",
    "response_sha256": "591257c3a703cfa5cf1c171b70262813fb43c96a46b2015dfbaa7a723b8b1c67",
    "run_id": "47661490507",
    "science_sha": "14d56f3e68494409a879273ac1cd50f5509eee71",
    "verdict": "ACCEPTED",
    "workflow_git_oid": "4cc7c65ba09c2bff529e4a19b5d29e6df0891757",
    "workflow_head": "4cc7c65ba09c2bff529e4a19b5d29e6df0891757"
  },
  "verdict": {
    "constructive_analysis": [
      "The claim correctly identifies that the first call's normalization completely determines the 'used' set as {P[a], P[b]}, mapping the first label to the pair and the second to the singleton.",
      "The expansion phase of normalize_four is a critical mechanism that ensures the clearance spares are always chosen from the full palette, making the initial root state beyond ranks a and b irrelevant.",
      "The clearance logic deterministically routes the pair and singleton to p0 and p1. The condition a=1 and b>=2 is the unique topological configuration where the pair is preserved at p1 while the singleton is cleared to p0, inverting the canonical [11, 5] input.",
      "The second call's behavior is a direct consequence of the 'middle' transport logic in _normalize, which requires 6 edits to swap roles when the pair is at p1 and the singleton at p0, but 0 edits when they are already at p0 and p1 respectively.",
      "The regressions provided in the python script perfectly cover the equivalence classes of the clearance logic, including the non-canonical initial state, moved pair, and exterior variations, confirming the analytical boundaries."
    ],
    "counterexamples": [],
    "findings": [
      "The target width for the ternary child on the Z template is always 2 for both outer r=1 and r=2. Because the minimal feasible palette size k is 2, the ternary child must receive both available labels, making its target strictly [p0, p1] independent of exterior tie-breaks.",
      "The first recursive call to the ternary child normalizes it such that the first available label (rank a) becomes the pair (mask 11) and the second (rank b) becomes the singleton (mask 5), regardless of their initial roles or the presence of excess labels.",
      "The expansion phase of the outer planner adds all palette labels to the child root. This decouples the subsequent clearance phase from the initial root state, making it dependent only on the 'used' set {P[a], P[b]}.",
      "Clearance deterministically routes the pair and singleton to p0 and p1. The only scenario where the singleton precedes the pair in the final [p0, p1] allocation is when a=1, forcing the pair to occupy p1 while the singleton is cleared to the first spare p0.",
      "The second call receives [5, 11] exactly when a=1 and b>=2, resulting in 6 edits due to the middle-ternary transport logic swapping the roles. In all other cases, it receives [11, 5], resulting in 0 edits.",
      "The exterior (outer leaves and tie-breaks) cannot influence the target [p0, p1] or the 'used' set, ensuring strict exterior invariance for the second call's input and edits."
    ],
    "limitations": [],
    "missing_assumptions": [],
    "verdict": "ACCEPTED"
  },
  "files": {
    "identity.json": "b2a97412e03c15e97a53a0710aac370a2d02123834889d602492a198db21efa6",
    "internal_clearance_rank_boundary.json": "846327fd8b23fe69138f5d3a13433a9d7971c1f701c20599492868b987412da5",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "0ea965e18777e94d53d43d8e7e8806fa51cb8077e2b824114226dc4a85a51a25",
    "replay.json": "dc3aa6834b8dacd06ec0aa9e29292297d0bc3570c20f0a273cb8583076c08302",
    "request.json": "f0dd3f646fcbf38f7cfb8679a2083bed5c4c48201fda72d9c537b2ece3b286cd",
    "response.json": "591257c3a703cfa5cf1c171b70262813fb43c96a46b2015dfbaa7a723b8b1c67",
    "review.txt": "b5b75b9513e2094b054e057b3823f6ff0dacabafc108213f34a4289ae9d9849a",
    "verdict.json": "d5fcebf89bd14e592640c3296ccd4b78d262ef5e55b6f0a76e9fd8f5f7eb2ea5"
  },
  "review_zip": "d4d4ffd235c74e2db81d9a7b6d44c70d788152f19e087e2702081bbadadb938b",
  "publication_zip": "8bd6c3844aa312b355a3d29e93edd48df84ce21e829c69869a2ec47f1debeaee"
}
```
