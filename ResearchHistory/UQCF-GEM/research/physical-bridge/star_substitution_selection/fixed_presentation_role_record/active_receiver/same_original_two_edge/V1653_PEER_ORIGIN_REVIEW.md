# Independent review: v16.53 peer-origin ambiguity

Gemini 3.1 Pro Preview returned **ACCEPTED** on [Actions run 47550985979](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47550985979), attempt 1. The replay and separate audit jobs (145770416806 and 145770630214) succeeded.

The two untouched stock runs share the B−2 release followed immediately by R+2. The first arm's P1 original mask is 6 (two units), the second's is 2 (one unit). Both nonzero packets pass upward to Q; the gaining R gets no original unit. R's initial data, full local edit word, and modeled local tag states are identical. Thus the modeled receiver history cannot recover the amount in this matched comparison. This does not compare fixed global edit indices or rule out other mechanisms. One **leaf's** initial support changes from {2} to {3}; this is two incidence toggles, clarifying the reviewer's shorthand about one exterior incidence.

**Separate author-side follow-through after the freeze (not relied on for the verdict):** with the same pinned producer, if `a,b = (normalize(s,tree,5,[3,2,2,2]) for s in ([49,81,775,1283,139],[49,81,771,1287,139]))`, then `a == b[2:]` exactly, across all 40 whole membership frames. The only extra prefix adds role 2 and then removes role 3 at B's first leaf (site 2). Hence even the full current membership table and its entire subsequent membership trajectory can coincide before the source release while the original counts at that release differ. Exterior history or Q's actual tag record remains distinguishable.

## Publication audit

Scientific SHA: `8fa9b51831b7ff3eb90fb5ad3c2677f9306dad1f`. Workflow SHA: `4b5402b34c0a587d7ed1ddd440edbda45028508c`. Both ZIP digests were checked on separately downloaded bytes, and the audit certificate matched all nine raw members.

- 15945572637 `sha256:3e77a18ac945a963eabaea4b609a8a0aa88d5a0fec2d3c3ef171a244fa017c2c`
- 15945408021 `sha256:a14ee2fe3da6f84538aa51032236439a0036e94f68968e10ab0ddb244a218330`

```json
{
  "artifact_sha256": {
    "identity.json": "e804ca091374001e37866bf909824446d15422b9e542bfba997afb5601c04906",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "peer_origin.json": "155037fe702489a771ec8565387bf4072cd2ec3d45a2bc9c27aca525ceab4032",
    "prompt.txt": "e393e84cfbfd55ff6f6da2f9d3f9ac67f1a80fb38eea53e13bdf037d23729d85",
    "replay.json": "a44d0dd2abdb54993ac542d29840feab01f1db22cbee575047b19ac82631d595",
    "request.json": "19d329231cae9d6dbe3b7710f7a0b6f50b501a62002f853b24ec2c778d1faf6b",
    "response.json": "30a1926ff9ec98df4a0917989276321d5f940cdb8f407b44b173126760df48a5",
    "review.txt": "7cad97af7a632b5a8e8f89fb303989f1f0518482efcbc9d35bb7d9947b32bdb1",
    "verdict.json": "9e2e3feaff7dc238ce7478afa047d4838b7f9aa5a551688bc04a3e596519c4b2"
  },
  "attempt": "1",
  "run_id": "47550985979",
  "science_sha": "8fa9b51831b7ff3eb90fb5ad3c2677f9306dad1f",
  "workflow_git_oid": "4b5402b34c0a587d7ed1ddd440edbda45028508c",
  "workflow_head": "4b5402b34c0a587d7ed1ddd440edbda45028508c"
}
```
