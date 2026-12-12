# Native exchange comparison: execution evidence and pending review

The bounded comparison in [PR #289](https://github.com/proteinfoldingengine/WetLabEngine/pull/289) passed exact GitHub reproduction at scientific commit `1aa238535e35d934453f638cf5cdb264d2974ff1`. Both preserved attempts independently reran the unchanged original APIs, the separate reconstruction and all 38 rejecting controls, reproducing PACKET.json, VERIFICATION.json and CONTROLS.json byte for byte.

Gemini's generation request returned HTTP 429 in both attempts, with no response or verdict. The exact model was available, but the existing client did not preserve the error body; a temporary rate limit and quota exhaustion cannot be distinguished. One bounded retry was made after the first failure. No further repeated requests were issued.

| Attempt | Reproduction | External review | Evidence |
|---|---|---|---|
| 1 | PASS; all three files exact | HTTP 429; no verdict | [Original archive, logs and receipt](run-48910495792-attempt-1/README.md) |
| 2 | PASS; all three files exact | HTTP 429; no verdict | [Original archive, logs and receipt](run-48910495792-attempt-2/README.md) |

## Bounded finding awaiting analytical review

Across all 24 packed starts, the two original normalization routines agree on 46 completed exchanges and complete strict-loss receipts. Their next primitive differs in all 23 continuing cases. All 92 caller/receipt suffixes are reproduced from the adopted state alone. The designated quiet receiver still changes in all six fixed transported presentations. See the immutable [scientific packet](https://github.com/proteinfoldingengine/WetLabEngine/tree/1aa238535e35d934453f638cf5cdb264d2974ff1/ResearchHistory/UQCF-GEM/research/physical-bridge/native_exchange_comparison).

The positive result is an inherited software exchange. This packet has not established loss-record selection or quiet gating, and no physical identification is earned. `native_bridge_status=NOT_DERIVED`; `complete_native_example_qualified=false`; `full_stack_validation=false`; `automatic_physical_promotion=false`.

## Resume point

Resume external Gemini review of exact scientific SHA `1aa238535e35d934453f638cf5cdb264d2974ff1` after the provider restriction is resolved. Inspect the current run and review artifacts before retrying; do not treat local agreement or the two successful reproductions as independent analytical acceptance. The mathematical claims, source closure and frozen universe do not require alteration to explain HTTP 429. Keep both failed attempts append-only. Shared coordination is [Part 2 #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284), with [Part 1 #111](https://github.com/proteinfoldingengine/WetLabEngine/pull/111) as history.

The scientific continuation remains specific: find an unchanged inherited operation in which the source distinction affects selection or gating of an actual receiver consequence before that distinction is lost. A probabilistic or aggregate consequence can qualify; a unique first primitive is not imposed as a general requirement. This packet's fixed quiet control remains part of that restoration contract.
