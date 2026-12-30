THREAD ENTRY: RAOP v1.2 | R28-HIST-3FBB63B | Batches D and I Dependency Addendum (IDs 46, 47, 55, 164, 165, 167, 169, 172, 173) | 20 December 2026 PST | PR #395

Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-HIST-DI-ADD-20261220-7306
In-Reply-To: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894663629
Supplements: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894810542 (Batch I) and https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894810954 (Batch D).
Reviewed SHA: `3fbb63b53e63e9c84f821ebdb26ff380c9f72181` (`REVISION_28.md` blob `c7e115bd0b978624d964ad746e5ee17d42fc3c4e`).
Addendum Status: **COMPLETE** (all 8 previously dependency-blocked IDs replayed cleanly in an isolated scratch venv; `[55]` Appendix C verified directly from the primary arXiv PDF).

### Isolated Environment and Package Versions
Built an isolated virtual environment inside the scratch directory (`venv_audit`) with `MPLBACKEND=Agg` and `OPENBLAS_NUM_THREADS=1`: `Python 3.13.5`, `numpy 2.5.5`, `scipy 1.18.1`, `matplotlib 3.11.2`, `sympy 1.14.0`, `pytest 9.2.0` (satisfying `[46]` and `[47]` `requirements.txt`: `numpy>=2.0, scipy>=1.13, matplotlib>=3.8, pytest>=8.0`).

### Updated Disposition Table (8 Replayed IDs plus [55] PDF Audit)
| ID | Batch | Pinned Source | Updated Disposition | Replay and Comparison Result |
|---|---|---|---|---|
| 46 | D | `be1ab286`: `UQCF_W_Holonomy_Visual_Simulation` | independently verified this pass (supported within premises) | `pytest -q`: `4 passed in 2.05s` (`exit=0`). `visual_w_holonomy_simulation.py`: `exit=0`, `1056B`, sha256 `e566de82c49b62c9`. |
| 47 | D | `be1ab286`: `UQCF_Holonomy_Landscape_Phase2` | independently verified this pass (supported within premises) | `holonomy_landscape_phase2.py`: `exit=0`; `phase2_output/phase2_results.json` **BYTE_EXACT** (`1653B`, sha256 `5fb7ad2e1086f5e1`). |
| 55 | D | External arXiv `quant-ph/0511228` (Hsieh, Devetak, Winter) | independently verified this pass (supported; no mismatch) | Downloaded primary PDF (`281K`, extracted `52843` chars via `pdftotext`). Verified **Appendix C** is titled *APPENDIX C: GENERALIZED DEPHASING CHANNELS* (`N(|i><i|_A) = |i><i|_B` with Stinespring dilation `U_N = sum_i |i>_B |phi_i>_E <i|_A`). Attribution at `REVISION_28.md` L327 is accurate. |
| 164 | I | `723cf0df`: `defect_custody_transport` (`EXECUTED.tar.xz`) | independently verified this pass (supported within premises) | `audit.py` vs `result.json`: **BYTE_EXACT** (`2385B`, sha256 `94440176b4398bda`). |
| 165 | I | `bbb9182c`: `successor_coordinate_consumption` (`EXECUTED_PACKED.tar.xz`) | independently verified this pass (supported within premises) | `audit.py` vs `result.json`: **BYTE_EXACT** (`19901B`, sha256 `e4ae85234c24745b`). |
| 167 | I | `dc1797b7`: `weak_successor_transfer` | independently verified this pass (supported within premises) | `audit.py` writes `summary.json` **BYTE_EXACT** (`2223B`, sha256 `989938fa6a13726a`, stdout `2004B`, `042a1e0a269b1ed4`); `conditional.py` exits `0` (`411B`, sha256 `4a71c4b2968793fe`, `max_formula_residual = 8.452e-15`). |
| 169 | I | `a7ba2102`: `actual_closure_boundary` | independently verified this pass (supported within premises) | Supplied the two exact git-blob-pinned helper modules (`weak_ray.py` `1fb8d150a2...`, `subspace_holonomy.py` `b98ed71c7f...`) verified by `audit.py` SHA-1 assertions; `audit.py` (`4488B`, `8008b67e68136e76`) vs `result.json` (`4489B`, `6a2784b31dd2ad0e`): **JSON_NUM_MATCH** (`max_diff = 7.550e-15`). |
| 172 | I | `e43d3337`: `coherent_event_directions` | independently verified this pass (supported within premises) | `boundary.py` vs `boundary.json`: **BYTE_EXACT** (`364B`, sha256 `18f7a33c2a7a12fa`). Together with `study.py` and `verify_process_phase.py` from `7894810542`, `[172]` is now fully verified. |
| 173 | I | `15b93bc3`: `coherence_transformation_bound` (`audit.tar.xz.b64`) | independently verified this pass (supported within premises) | `audit.py` (`10193B`, `18ffc2cf5248901e`) vs `result.json` (`10193B`, `514c2e81ba03a3d2`): **JSON_NUM_MATCH** (`max_diff = 5.985e-15`). Together with `directional.py` from `7894810542`, `[173]` is now fully verified. |

### Updated Coverage Counts
- **Batch D (IDs 46-60, total 15):** independently verified this pass: **15** | prior verified reuse: 0 | metadata only: 0 | unverified: **0** | disputed: 0.
- **Batch I (IDs 163-178, total 16):** independently verified this pass: **14** (`163-176`) | prior verified reuse: 0 | metadata only: **2** (`177, 178`) | unverified: **0** | disputed: 0.

### Corrections, Strongest Falsifier, and Blockers
- **Corrections:** None required for `[46, 47, 55, 164, 165, 167, 169, 172, 173]`. Note for `[169]`: `actual_closure_boundary/audit.py` requires its two SHA-1-pinned helper modules (`weak_ray.py` and `subspace_holonomy.py`) co-located in the working directory at replay time.
- **Strongest falsifier:** Any counterexample to the finite-dimensional bounds in `[46, 47, 164, 165, 167, 169, 172, 173]` or an exact arithmetic discrepancy exceeding floating-point rounding.
- **Blockers:** None remaining for Batches D and I.

### Limits
Local hand derivation, not Gemini reviewed. Dependency-resolution addendum for Batches D and I under `R28-HIST-3FBB63B`; floating-point JSON matches are numerical, not interval-certified.

SUPPLIED: standard finite-dimensional quantum mechanics, pinned August W-holonomy and PR #348-#360 setups, weak-ray instruments, and controlled transport models; each supplied, not present, and not derived.

Cutoff: PR #284 page 11, 1028 comments, latest comment 7894906040 (2026-12-20 1:29:00 PM PST).

End of entry → next reviewer or coordinator.