THREAD ENTRY: RAOP v1.2 | R28-HIST-3FBB63B | Batch I (IDs 163-178, §5.1) | 20 December 2026 PST | PR #395

Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-HIST-BI-20261220-7301
In-Reply-To: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894663629
Reviewed SHA: `3fbb63b53e63e9c84f821ebdb26ff380c9f72181` (`REVISION_28.md` blob `c7e115bd0b978624d964ad746e5ee17d42fc3c4e`).
Batch Status: **PARTIAL** (all 16 pinned blobs verified; 8 entries independently replayed and verified, 2 historical receipt metadata entries verified against git, 6 entries unverified or partially unverified due to missing `scipy` on this box).

### Evidence Opened and Method
For all 16 entries `[163]`-`[178]`, verified every claimed Git blob SHA via `git rev-parse <sha>:<path>` (16 of 16 matched), extracted each pinned directory via `git show` or `git archive` into an isolated temp directory, unpacked archived bundles (`EXECUTED.tar.xz`, `EXECUTED_PACKED.tar.xz`, `audit.zip.b64`, `audit.tar.xz.b64`), replayed all executable Python and Node.js verifiers with `OPENBLAS_NUM_THREADS=1`, and compared outputs byte-for-byte or numerically against stored `.json` files. Historical Gemini Actions receipts (`[177]`, `[178]`, and issue comment `7679733415`) are reported strictly as metadata, separate from live replay.

### Disposition Table (Batch I: IDs 163-178)
| ID | Primary Source (Pinned SHA) | Disposition | Replay or Verification Detail |
|---|---|---|---|
| 163 | `83fefb66`: `coherent_first_loss_memory/README.md` (`98aeb2a471`) | independently verified this pass (supported within premises) | Unpacked `EXECUTED.tar.xz`; `audit.py` vs `result.json` **BYTE_EXACT** (`1911B`, sha256 `b1d369c6f6499a9a`). |
| 164 | `723cf0df`: `defect_custody_transport/README.md` (`483178eb4a`) | unverified (environment gap) | Blob verified; `EXECUTED.tar.xz` `audit.py` requires `scipy.linalg.block_diag` (absent on box). Historical metadata in `[177]` kept separate. |
| 165 | `bbb9182c`: `successor_coordinate_consumption/README.md` (`39cd21d84b`) | unverified (environment gap) | Blob verified; `EXECUTED_PACKED.tar.xz` `audit.py` requires `scipy.linalg.block_diag` (absent on box). Historical metadata in `[177]` kept separate. |
| 166 | `6c527218`: `successor_unitary_retention/README.md` (`5dace1f5e7`) | independently verified this pass (supported within premises) | `node audit.js` (`7714B`, `9031cf204bb690f4`) vs `result.json` (`7694B`, `86acae0ca37b516b`): numerical JSON match (`max_diff = 7.772e-16`). |
| 167 | `dc1797b7`: `weak_successor_transfer/README.md` (`c535ab5423`) | unverified (environment gap) | Blob verified; `audit.py` (`scipy.special.ndtri`) and `conditional.py` (`scipy.stats.qmc`) require `scipy` (absent on box). |
| 168 | `32146120`: `support_pair_transfer/README.md` (`7819c3721f`) | independently verified this pass (supported within premises) | `audit.py` (`2650B`, `7fcc8eb57ea6c43e`) vs `result.json` (`2652B`, `ca94b2bea95b1615`): numerical JSON match (`max_diff = 2.002e-13`). |
| 169 | `a7ba2102`: `actual_closure_boundary/README.md` (`ef3f0627be`) | unverified (environment gap) | Blob verified; `audit.py` requires `scipy.special.betainc` (absent on box). |
| 170 | `0cec2efc`: `pointer_rank_guard/README.md` (`2635914ca3`) | independently verified this pass (supported within premises) | Unpacked `audit.zip.b64`; `audit.py` (`1733B`, `ba760d4c879dd55f`) vs `result.json` (`1733B`, `c66a942bb795d3db`): numerical JSON match (`max_diff = 5.145e-16`). |
| 171 | `4fe6c981`: `joint_opening_continuation/README.md` (`a3ae074ac3`) | independently verified this pass (supported within premises) | `verify.py` vs `supplement.json` **BYTE_EXACT** (`232B`, `08263c5cea2d3790`); `paired.py` (`1714B`, `7c7760ead6b56068`) matches `result.json` numerically, differing only in `numpy` version string (`2.5.5` vs `2.3.5`). |
| 172 | `e43d3337`: `coherent_event_directions/README.md` (`57e2aa2ee7`) | unverified (partial; `scipy` gap on `boundary.py`) | `study.py` (`1206B`, `5b60048cced60e88`) matches `result.json` (`max_diff = 3.055e-15`) and `verify_process_phase.py` exits 0 (`580B`, `40b4c7a472ab442c`); `boundary.py` requires `scipy.integrate.quad`. |
| 173 | `15b93bc3`: `coherence_transformation_bound/README.md` (`7bc1cb64c5`) | unverified (partial; `scipy` gap on `audit.py`) | Unpacked `audit.tar.xz.b64`; `directional.py` (`2087B`, `f6ef6277f51806b1`) matches `directional.json` (`max_diff = 1.110e-16`); `audit.py` requires `scipy.integrate.quad`. |
| 174 | `483dba8d`: `coherent_access_boundary/README.md` (`4a54f2d8ba`) | independently verified this pass (supported within premises) | Unpacked `audit.tar.xz.b64`; `audit.py` (`14666B`, `0b8e9d28cd98d678`) vs `result.json` (`14666B`, `77a12fed16030676`): numerical JSON match (`max_diff = 4.457e-16`). |
| 175 | `d81ded36`: `one_bit_coherent_access/README.md` (`49b7a1bacd`) | independently verified this pass (supported within premises) | `cut.py` vs `cut-result.json` **BYTE_EXACT** (`831B`, `c974c6b357942a51`); `access.py` (`max_diff = 2.697e-15`); `endpoints.py` (`max_diff = 1.265e-16`). |
| 176 | `728d6aab`: `single_occurrence_reference/README.md` (`9e83dde941`) and `native_closure_entry/README.md` (`d46152aab4`) | independently verified this pass (supported within premises) | Full archive replay of all 5 scripts: `upstream.py` (`1719B`, `85649c9769c32820`) and `joint.py` (`1521B`, `340159bd14374867`) **BYTE_EXACT**; `reference.py` (`max_diff = 2.220e-16`), `receiver.py` (`max_diff = 3.558e-16`), `calibration.py` (`max_diff = 1.753e-16`). Comment `7679733415` confirms prior Gemini HTTP 402 billing failure; this pass supplies independent live replay. |
| 177 | `da98ac94`: `review_schedule_347_354_20261213/MERGE_RECEIPT.md` (`9999cda372`) | metadata only | Verified exact git blob; records historical Gemini Actions run `49151567356` (raw ZIPs not inspected; kept separate from live replay). |
| 178 | `a35f09ba`: `review_schedule_355_362_20261213/README.md` (`1d3ddb20ba`) and `actions/verdicts.json` (`3e5a2ab292`) | metadata only | Verified exact git blobs; records historical Gemini Actions runs `49138546487` and `49139526807` (kept separate from live replay). |

### Coverage Counts (Batch I)
Total: 16 | independently verified this pass: 8 (`163, 166, 168, 170, 171, 174, 175, 176`) | prior verified reuse: 0 | metadata only: 2 (`177, 178`) | unverified: 6 (`164, 165, 167, 169` plus partial `172, 173`, all due to `scipy` absent on box) | disputed: 0.

### Assumptions, Corrections, Strongest Falsifier, and Blockers
- **Manuscript alignment (§5.1):** Checked lines 763-775 of `REVISION_28.md` against `[163]`-`[178]`; claims are properly scoped as conditional finite-dimensional results, separating conditional response, outcome probability, and physical initiation (`NOT_DERIVED`). Floating-point JSON matches are numerical, not interval-certified.
- **Corrections:** None required in `[163]`-`[178]` text; `[164, 165, 167, 169, 172, 173]` require a `scipy`-equipped environment to complete full live replay.
- **Strongest falsifier:** Any re-execution of `[164, 165, 167, 169, 172, 173]` in a `scipy` environment that contradicts a quantitative claim in §5.1, or a counterexample to any conditional bound in `[163]`-`[176]`.
- **Blockers:** `scipy` is not installed in the box Python 3 environment (`numpy 2.5.5`, `sympy 1.14.0`, `node` available).

### Limits
Local hand derivation, not Gemini reviewed. Batch I receipt for `R28-HIST-3FBB63B` only; floating-point JSON replays are numerical, not certified. Historical metadata receipts (`[177]`, `[178]`) are not treated as fresh independent replays.

SUPPLIED: standard finite-dimensional quantum mechanics, pinned PR #347-#365 preparations, weak-ray instruments, controlled transports, coordinate channels, and K2 receiver definitions; each supplied, not present, and not derived.

Cutoff: PR #284 page 11, 1023 comments, latest comment 7894663629 (2026-12-20 1:13:38 PM PST; UTC 2026-12-20T21:13:38Z).

End of entry → next reviewer or coordinator.