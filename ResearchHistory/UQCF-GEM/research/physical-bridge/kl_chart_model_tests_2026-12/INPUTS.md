# Source files the scripts depend on (not copied into this package)

All come from WetLabEngine PR #169 (`gpt/equal-population-receiver-writes`), head commit
`d634420482b634c6d23304ae63be7a190561e5a0`, directory
`ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/`.
The runs read them from a local `src/` folder under the names in the second column. Git blob SHAs were checked equal to the
copies used in the original runs.

| Path under the directory above | Local name in `src/` | git blob SHA-1 |
|---|---|---|
| `equal_population_receiver_writes/verify.py` | `pr169_verify.py` | `49091e4fcfe67406e21c90d5ca934e50b77ed208` |
| `equal_population_receiver_writes/replay.py` | `pr169_replay.py` | `96f4436608d080bc1f3441b3f3eb64560b0a7aab` |
| `equal_population_receiver_writes/RESULT.md` | `pr169_RESULT.md` | `ee503bf7c374b4ff426388938fb6c56b5b0e3291` |
| `equal_population_receiver_writes/SCOPE.md` | `pr169_SCOPE.md` (cited only in run 01) | `45dc06b5ad4e4aa63b4ada5c113d50717a16a6a8` |
| `equal_population_receiver_writes/SOURCE_SCOPE.md` | `pr169_SOURCE_SCOPE.md` | `eed46358bc5136568e6d2af3f5fc935a8d21e341` |
| `equal_population_receiver_writes/results.json` | `pr169_results.json` | `3ad90a58350dc9537360e906040fe81a0fdabda4` |
| `orbit_exchange/probe.py` | `orbit_probe.py` | `45eaeb0df71e6f6a5d9e205332f3bc015fcb4c8b` |

Only `pr169_verify.py` is executed (via `runpy`) by `momentum_classical_check.py`, `multichart_search.py` and `labeled_lift.py`.
The others are cited by line number in the RESULT.md files. Run `bash fetch_pr169_inputs.sh` to fetch and verify them
into `03_multichart_search/src/` and `04_labeled_lift/src/`.
Runs 01 and 02 rebuild the atlas from the 25 shape coordinates inline and need no input files.
