# Matched-trim run 46522594813: preserved operational failure

This directory preserves the adverse evidence from [Actions run
46522594813](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/46522594813),
job `142215073708`, at scientific commit
`e708a113ded4e853b860564010c0484171ff693a` and workflow commit
`43cf396e7664a99f00e2b351e0a940a566d3acaf`.

The frozen matched-trim producer and independent checker completed before the
failure.  Artifact `15428321307` contains `producer.json` and `checker.json`;
its original ZIP is `matched-trim-campaign.zip` (1,808 bytes, SHA-256
`2648b3033da5061ec8ac9f235a26f0ecf4ff883c79927796575989344c168340`).
The complete decoded job log is `job-142215073708.log` (30,759 bytes, SHA-256
`0604c2e22ea7774b2ab7cbec67f2580cbe64db19d76e6340d0ffb3a55d160a76`).

The run stopped when the inherited v16.52 integrity phase executed
`git show -s --format=%P 693d0a77a83dbc2f162ad3bf655b386dc92a764e`
and the 64-commit shallow checkout returned `fatal: bad object`.  The
independent-review and publication jobs were skipped, and no Gemini request or
scientific verdict was produced.  This is therefore an operational
shallow-history failure, not acceptance or rejection of the frozen theorem.

The additive repair changes only the campaign checkout to `fetch-depth: 0`.
It does not alter the prospective freeze, producer, checker, bounded theorem,
or pinned scientific SHA.  Any later successful run is a separate evidence
event and does not replace this record.
