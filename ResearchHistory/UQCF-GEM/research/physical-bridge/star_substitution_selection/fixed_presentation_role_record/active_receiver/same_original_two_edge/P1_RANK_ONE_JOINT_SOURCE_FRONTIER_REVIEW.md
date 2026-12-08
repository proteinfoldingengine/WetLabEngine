# Independent review and audit: rank-one joint source frontier

Gemini **ACCEPTED** [the stock canonical-endpoint theorem](P1_RANK_ONE_JOINT_SOURCE_FRONTIER.md) in [run 47676746549 attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47676746549/attempts/1). Independent review checked first-role preservation for arities 2/3 and 4, the collapse to the first role's initial view, the exact two-order counterexample, and both original reader control families. Both review and separate publication jobs succeeded.

The terminal reader can accept an altered source. For the 5-site example every individual site lies in someone's successful initial-first view, but the two specified leaves do not lie together in either view, so choosing another stock order cannot rescue that mixture at the canonical endpoint. This is not a no-go for arbitrary paths or transient reads, and no grade dispatch or physical acquisition is shown. The conditional grade mapping and actual membership execution are distinct.

Separate artifact audit: downloaded artifacts 15999495442 and 15999126903, checked both ZIP hashes against GitHub and nine raw member hashes; checked pinned-source prompt and exact local replay against request; verified raw returned response/model, workflow head, run and attempt.

```json
{
  "identity": {
    "attempt": "1",
    "model": "gemini-3.1-pro-preview",
    "model_requested": "gemini-3.1-pro-preview",
    "prompt_sha256": "1020fe06420022619f08f729531fe996494fe5efd3e73f96a318e188bc9e5d71",
    "response_sha256": "4325dc64d3a7452dcbb5639e36594fca2315f9f94cd50eb88308e876dadc339e",
    "run_id": "47676746549",
    "science_sha": "ace2ba1257b4e6059473da5194c43661928c4c9c",
    "verdict": "ACCEPTED",
    "workflow_git_oid": "b161b71dd3d6df128abdf57f042b7264434e051e",
    "workflow_head": "b161b71dd3d6df128abdf57f042b7264434e051e"
  },
  "verdict": {
    "constructive_analysis": [
      "The analysis correctly identifies that the jointly recoverable source sets are the downward closure of the initial views of the roles that appear first in a successful order.",
      "The exact stock counterexample demonstrates the fundamental limitation of the current rank-one normalization in recovering mixtures, even when individual points are recoverable.",
      "The independent rank-one four-child regression confirms the initial-first-view rule on the arity-4 worker branch, strengthening the generalizability of the result across the stock grammar."
    ],
    "counterexamples": [],
    "findings": [
      "The first-role induction holds for both arity 2/3 and arity 4 branches; the first role is never erased from its initial holdings, making its persistent view exactly its initial view.",
      "The reduction to the canonical endpoint correctly implies that the joint reader reconstructs the P1 push of the source onto the first role's initial view, with zeros elsewhere.",
      "The one- and two-point reader controls exactly match the provided JSON output, confirming that individual points are recoverable but the half-and-half mixture is not recoverable at either canonical endpoint.",
      "The two-order counterexample is verified, showing that the joint terminal reader accepts but yields a shifted grade for the mixture."
    ],
    "limitations": [
      "The result applies only to the canonical endpoints, not necessarily to transient frames.",
      "The palette order is supplied externally, not chosen by a physical trigger or existing operation based on source information.",
      "The grade evaluation is attached separately and not part of the stock membership execution."
    ],
    "missing_assumptions": [],
    "verdict": "ACCEPTED"
  },
  "files": {
    "identity.json": "5b5f01855247076c07be4f20d0b8958454eaba05576ead7fd856b241ec80d042",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "1020fe06420022619f08f729531fe996494fe5efd3e73f96a318e188bc9e5d71",
    "rank_one_joint_source_frontier.json": "2ce40f899f8d78ae98c7b97cf5ae234aa33db05f459871deeecf6959bc3768a0",
    "replay.json": "d17e3652d6847c1747c8bdf179734dbe1c3a529a89e520845625e41b67c4ec62",
    "request.json": "8754069590f6aed7d0f8069ea62ba31da5bd258d5b98a9461fc44ccb234a54f0",
    "response.json": "4325dc64d3a7452dcbb5639e36594fca2315f9f94cd50eb88308e876dadc339e",
    "review.txt": "be8716bb201a88896e8fa4196f7cf74d60c53fb6be00fbd4e3f9eeee604d51fb",
    "verdict.json": "f683b344f982a625372c55da905249add6f04b87b5ad2fdf6d3a580c791bd78f"
  },
  "review_zip": "a066935a6ec472e32a0c58e8a1db7322849cd94dbc5aa9181b0e0ff3bf991565",
  "publication_zip": "7f070a4b182bbeed46765a23620810c0c4cb7919e7eae7a60e3bbec09f871332"
}
```
