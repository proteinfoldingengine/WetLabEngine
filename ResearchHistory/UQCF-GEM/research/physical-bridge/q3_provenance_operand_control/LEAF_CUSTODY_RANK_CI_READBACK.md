# Verified two-scalar original q3 leaf-custody rank: source-pinned CI and ZIP readback

**Date:** 2026-12-06 America/Phoenix. **PR #230 remains DRAFT/UNMERGED**.

## Immutable GitHub source / original code check

[Actions run 47688789315](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47688789315), head `7b8406fb63de2b347861e6628e3ed101d5da7eee`, job `146206283414`, finished **SUCCESS**, all steps passed. The old original v16.53 worker + independent path verifier and the old v16.23/v16.25 original grade functions were pinned to their archived source Git blobs, not modified. The copied original PR228 W1/W2 checker is byte-identical to Git blob `21835b7d0a5022b51c30e84fd0947b17e2a1cfa5` and ran unmodified. The checked source [LEAF_CUSTODY_RANK_CONTRACT.md](LEAF_CUSTODY_RANK_CONTRACT.md) was registered BEFORE [leaf_custody_rank_verify.py](leaf_custody_rank_verify.py), and all old related tests also PASS.

The new script uses an independently constructed W1/W2 per-terminal-leaf equality graph and externally supplied **candidate** C6/C8 leaf continuity equations at A18→A19; it does not install an executable grade channel.

### Exact tested numbers

- Original A (31 edits), B (26 edits) and owner-preserving N (32 edits) stock paths, independently verified.
- W1/W2 source leaf6 and8 unprotected on A5→A24 (one A18→19 gap) and N6→N25 (N19→20 gap); both protected already on direct B6→B19.
- Adding only C6 joins the original-to-receiver leaf6 equality component; adding only C8 joins leaf8. **Both** are needed to protect both arbitrary source leaf coordinates under additive scalar equality logic. With them, original W1/W2 co-holder equations determine every coefficient of the full P1-restricted post-chart on this particular edit.
- **25** strict-positive grade preparations `G+a(e6−e5)+b(e8−e5)` for (a,b) in `{-2,-1,0,1,2}²` all pass the unchanged PR228 W1/W2 checker on the ENTIRE A source path and the original positive v16.23 gluer on the two gap snapshots. All have unchanged full total; source leaf amounts change by a,b independently. Five satisfy only C6, five satisfy only C8, and exactly one satisfies both and the full P1 edit restriction.
- **24** rank-one additive scalar measurements `u*a+v*b` with nonzero integral (u,v) in `{-2,-1,0,1,2}²` have an explicit nonzero W1/W2-compatible strictly-positive null vector `(a,b)=(v,−u)`. The entire two-real-dimensional local nullspace is demonstrated by the open positive perturbation family; no theorem about arbitrary discontinuous real encodings is claimed.

## Downloaded original CI artifact

Original artifact ID **16004112622**, name `uqcf-q3-provenance-operand-evidence`, downloaded ZIP size **10,645 bytes**. Independently recomputed ZIP SHA-256:

`5aa457c2e46a985d1e94bd81e7ed99f01c13f752b9de9c69a8ea54ad8e3fbe54`.

This **exactly matches** the SHA256 printed in original GitHub Actions uploader log of run 47688789315. Independent ZIP integrity check and extracted member hashes:

| ZIP entry | Bytes | SHA-256 |
|---|---:|---|
| `q3-leaf-custody-rank.json` | 11,538 | `ac8eb01c15a22b88f87be25227e5add136cf49b4df64aa4503f565bccc773da8` |
| `q3-unlabeled-chart-edit.json` | 2,392 | `33781bec6ccb7917e9d4b8607ae6bd52d955262f7324572829d6299e03cf140c` |
| `q3-grade-information-rank.json` | 18,578 | `7a51b6b01b80d9b1768343aaa0be57a42b7846c95af5d4f178f630e5f17630c2` |
| `q3-live-grade-fiber.json` | 20,364 | `1b8953f5e7833332f2beddb4d0e4d3572527c2aaa13713ad93ae10b02e815f64` |
| `q3-live-graded-receipt.json` | 9,063 | `0ff533b6dd880e6fb5c289446d1b18bfb87914cb0a1ec089a14d04e750ffaf81` |
| `q3-handoff-ambiguity.json` | 6,646 | `cf89f49871d95dd2cc1da50630733bf464fe261e4d2dbdfb555673c604c966b4` |
| `q3-grade-copy.json` | 5,391 | `8d869e88b6331d07ca279dcd49585ca858db336124fc34c054c79d78511cb228` |
| `q3-origin-operand.json` | 1,373 | `5b27f94db68a28b2e8e7f0df3c5528b8df05b715bad8da5ee940914dfa485312` |
| `source-manifest.sha256` | 2,758 | `f7a608bd520812340a1f148c728b4818df61fc3ccc31ef9625175f3d7de220f5` |

The source manifest records the exact checked-out registration and test source hashes. This file does not certify an independent argument reviewer by itself.

## Scientific scope / no derived physics claim

Two scalar constraints are minimal for **the two independent positive source-leaf amounts under additive/linear locality assumptions**, not for arbitrary exact-real code or special one-parameter source families. W1/W2+C6+C8 force full W3 **for this exact A18→19 edited chart**, but neither C6, C8 nor W3 is performed by the original grade-blind q3 worker. The event occurrence, site labels and matched time slices are supplied, and source provenance beyond the scoped period remains a separate problem. `native_bridge=NOT_DERIVED`.

Reviewer whole-argument verdict PENDING; any later ACCEPTED must be audited separately.
