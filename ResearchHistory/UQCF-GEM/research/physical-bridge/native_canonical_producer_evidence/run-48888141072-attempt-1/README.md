# Native canonical producer: verified execution and review evidence

This directory preserves the exact artifact for [GitHub Actions run 48888141072](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/48888141072), attempt 1, job 150347321975.

## Observed result

- Fresh bounded execution: **PASS**.
- Seven deterministic result files reproduced byte for byte.
- Rejecting controls: **PASS**.
- Actual Gemini review: **ACCEPTED**, with no findings, missing assumptions or counterexamples.
- Native bridge: **NOT_DERIVED**.
- Complete native example qualified: **false**.

The accepted construction is bounded: original v16.43 derives an indexed canonical target from the current state, owns and adopts a strict loss, and performs a subsequent cross-view gain without a supplied endpoint or intervening command. The target still depends on numerical label priority; two different losses reaching the same adopted table produce the same next write; and the fixed v16.52 quiet control later changes the nominated receiver.

## Exact identities

| Field | Value |
|---|---|
| Science/workflow commit | `2909b98a3ba412bf2930360592584af0013bcea3` |
| Prospective scope commit | `825cdafb406033d87854eaa812cab05424d459db` |
| Original source commit | `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8` |
| Run / attempt / job | `48888141072` / `1` / `150347321975` |
| Artifact | `16575396765` |
| Artifact ZIP SHA-256 | `026d79d3a98ca4ce317527a518291db808155b35e8c6374823e6e03c765cad69` |
| Artifact ZIP bytes | `842778` |
| Artifact members | `28` |

`artifact_parts/` retains the exact downloaded ZIP as 43 ordered binary pieces. Concatenating them in lexical order reconstructs an 842,778-byte ZIP with SHA-256 `026d79d3a98ca4ce317527a518291db808155b35e8c6374823e6e03c765cad69`; `ARTIFACT_REASSEMBLY.json` records every part identity and the exact command. The ZIP contains the complete prompt, transmitted request, raw response, parsed verdict, execution logs, integrity receipts and all seven reproduced outputs. Key raw review and execution files are also published directly for readable inspection. `DOWNLOAD_VERIFICATION.json`, `ARTIFACT_VERIFICATION.json` and `INDEPENDENT_ARTIFACT_REVIEW.md` record the independent checks. A later publication receipt must verify the immutable GitHub commit and remote blobs before publication is considered complete.
