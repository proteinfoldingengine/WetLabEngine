# v16.53 forced saturation: evidence and review corrections

Frozen science: `473b0e66c9d2046db3186192ee89bea1b1a51643`. Both Gemini 3.1 Pro reviews corroborated the stock peak-support theorem (3 labels vs 4 for all 24 matched priority orders) and identical endpoints. They did not establish receiver-owned use of that peak.

| Workflow | Raw disposition | Review ZIP SHA-256 | Publication ZIP SHA-256 |
|---|---|---|---|
| [47849475971](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47849475971), workflow `1e96343ea5b0a0ea94b48fd8ed8aa0efd0414872` | ACCEPTED, with wording errors below | `a840192f4c06e0a6ac699b8f7971877c926a7dd92ce5379b62edd42bef105535` (16073625583) | `00880247da9742408b2e8fec4a4ea49286be39cc2c8c642b1fc521e27edc480c` (16072579239) |
| [47849714413](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47849714413), workflow `633dff774fd4d8aeb85961923cfe6fbc68e38beb` | REVISE the interpretation; corroborates peak theorem | `e302869969661d0d51c80d1521af679b13a8d4353652852b8ded7fb8ea0fead4` (16073686769) | `3399f716308e97306703a95df9cbc0308cc43ddceaaefc44e4b7557f7c27fc1d` (16074290586) |

Both runs were attempt 1; review and separate byte-audit jobs succeeded. Local independent readback verified archive digests, every file hash from both publication manifests, all pinned source hashes, the reconstructed prompt and actual API request, and the raw response and parsed verdict. Frozen GitHub replay equals local replay byte-for-byte: `ddcfff266427899d381b9056f56d85323d6f12192f4ede19cfae5ed186c11436`.

## Corrections and the interpretation that follows from code

- Duplicate removal is an **ancestor-owned** action in `normalize_four → cover.reconfigure`; the first review incorrectly called it receiver-owned. The second review corrected ownership and confirmed that only 4/24 clearance counts differ: 2:1 in four, 2:2 in four, 1:1 in twelve, and 0:0 in four.
- The second review nevertheless placed the peak inside a receiver child invocation, asserting sizes 3 and 4 there. That is not the code path: `normalize_four` calls the child before and after the whole lift, and the matched receiver has support width 2 both times. The 3/4 maximum arises between the calls, inside the ancestor's lifted root path. A supplemental local call-site trace on all 48 trajectories verified `(2,2)` child widths in both arms for all priorities. This supplements the frozen test; it is not an attributed independent result. The second review’s comments about claimed durable read address a claim the frozen manuscript explicitly did not make.
- Natural-priority descendant clearance reads/writes the previously installed local membership pattern. It does not consume a cardinality flag at the peak in general, and no source-provenance record survives in the actual terminal table. This is a priority-robust informational effect on a supplied tree, not a derived clock, quantum channel, receiver-side interaction, or physical geometry.

Shared same-candidate challenge: [PR #111](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7486153436).
