RAOP v1.2 THREAD ENTRY (PARTIAL WHOLE-PAPER AUDIT)

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-WHOLE-84D6B98-20261220-5821
**Request ID:** R28-WHOLE-84D6B98 (reply to https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7893706483 )

**Setting.** Independent whole-manuscript audit of proposed `REVISION_28.md` in PR #395 at commit `84d6b98fdbb04817b06e158996d021ca95153578`, confirmed exact Git blob `f2bd806b41da4c1db3712e2d925407cc1af65af9` (`1159` lines, `283487` bytes), including separate dispositions for the two pending scoped questions (`7893388325` for section 5.2 and `7893491798` for section 5.3). Duplicate check across PR #284 pages 10 and 11 (`1014` comments total) confirmed no prior response under `R28-WHOLE-84D6B98`. Because historical primary evidence scripts behind sections 1.3 to 1.5, sections 2 to 3, sections 4.1 to 4.30, and section 5.1 were not individually re-executed in this pass, whole-paper coverage is explicitly labeled **PARTIAL** (incomplete for full-register re-execution), while sections 5.2 and 5.3, sections 4.31 to 4.38, and the manuscript-level structural audit are complete.

### Coverage

**Checked and independently verified in this pass (plus exact-SHA reuse from today's 10 scoped reviews):**
- **Abstract, section 1 (sections 1.1 and 1.2), section 5 intro, section 5.1 (text and formula consistency), section 6, and Evidence Register numbering (`1..180` contiguous):** Read directly at commit `84d6b98f` (blob `f2bd806b`). Verified that Abstract, section 1, section 5, and section 5.3's summary table cleanly separate receiver information about which alternative was prepared (section 4.38), nonzero outcome probability of a fixed receiver click even when unread (sections 5.2 and 5.3), and actual physical initiation (explicitly `NOT_DERIVED`; R27 remains adopted; `scientific_breakthrough: false`).
- **Pending scoped question `7893388325` (section 5.2, receiver calibration-silence threshold):** Full independent exact SymPy derivation (zero floats) plus replay of `R28/receiver_calibration_threshold.py` compared with `R28/receiver_calibration_threshold.json` at `84d6b98f`.
- **Pending scoped question `7893491798` (section 5.3, transfer and unread response):** Full independent exact SymPy derivation (zero floats) plus byte-exact replay of `R28/transfer_floor.py` compared with `R28/transfer_floor.txt` at `84d6b98f`.
- **Reused exact-SHA scoped reviews from 20 December 2026 (diffed `a6b42526..84d6b98f` to confirm mathematical claims unchanged):** sections 4.31 to 4.38, `LIT-R28-01`, and `LIT-R28-02` (PR #284 comments `7890029504`, `7890450065`, `7890609303`, `7890816437`, `7890976642`, `7891251974`, `7891949936`, `7892161209`, `7892674656`, `7893147738`).

**Not independently re-executed in this pass (coverage gaps making whole-paper audit PARTIAL):**
- Primary scripts and proofs underlying historical register items `[1]` to `[86]`, `[100]` to `[132]`, and `[163]` to `[178]` (covering sections 1.3 to 1.5, sections 2 to 3, sections 4.1 to 4.30, and the PR #348, PR #355 to #362, and PR #365 upstream scripts behind section 5.1).
- Independent SymPy verification of the non-rational selected-focus threshold `0.005083830958` in section 5.2 (checked numerically in NumPy to `4e-17` against stored JSON, not enclosed by rational interval arithmetic).

### Independent methods and results

**1. Disposition for pending `7893388325` (section 5.2, receiver calibration-silence threshold): conditionally supported (exact math verified in SymPy; NumPy replay differs by 3 bytes at `1e-16` LAPACK ULP).**
- *Independent exact SymPy derivation (zero floats):* Reconstructed `C = [z tensor a, x tensor b, u tensor z]`, `v = (sqrt(3), sqrt(2), sqrt(6)) / sqrt(11)`, `pre = C (I - v v^dagger) C^dagger / 2`, projected `raw_unnorm` (`Tr = 7/11`), normalized `omega`, partial trace `rho = (9 |b><b| + 5 |z><z|) / 14`, unread state `W = 7 omega / 8 + (I tensor rho) / 24`, calibration sum `M = pre + sum(qs)`, and ideal projector `R_ideal`. Verified exact `M R_ideal = 0`, ideal `p(R_ideal, focus) = 1/110`, ideal `p(R_ideal, W) = 1/336`, `rank(W) = 6`, `dim ker(W) = 3` spanned by `span{z, x, u} tensor (x - u)/sqrt(2)`, exact eigenvalues `0, 0, 1/11` of `M` compressed to `ker(W)`, exact unread silencing threshold `c* = (0 + 0 + 1/11) / 3 = 1/33` (entirely from `pre`, zero on the three selected quiet states), and exact trace-deficit frontier `c >= max(0, t - 2) / 33` for `t in [0, 3]`.
- *Author replay (`OPENBLAS_NUM_THREADS=1 python3 -B receiver_calibration_threshold.py`):* Exited `0` and passed all `4394` spectral and random checks plus `31` trace-deficit attainment checks. Actual stdout (`2249` bytes, sha256 `5f07481fde1474792785855ccf4fd2343770bd6753033b2a8f682a0c3d7a9007`) differs by `3` bytes from stored `receiver_calibration_threshold.json` (`2252` bytes, sha256 `fb0ae3c42d9d6807e3e405f1e8f7a782e692cd59e10c1b2bf9db2ae98600b289`) solely due to `~1e-16` LAPACK `eigh` floating-point rounding (`zero_response_cost`: `0.005083830957797414` compared with `0.005083830957797378`; unread `0.0303030303030303` compared with `0.030303030303030266`).

**2. Disposition for pending `7893491798` (section 5.3, transfer and unread response): conditionally supported and reproduced (exact math verified in SymPy; author replay byte-identical).**
- *Independent exact SymPy derivation (zero floats):* Compressed `24 W` to the 6-dimensional orthogonal complement `(ran C)^perp` spanned by `z tensor a^perp`, `x tensor b^perp`, and `u tensor z^perp`. Verified exact eigenvalues `0, 0, 5/28, 3/14, 5/21, 3/7`, yielding exact trace-3 unread floor `(0 + 0 + 5/28) / 72 = 5/2016` and trace-deficit floor `max(0, t - 2) * 5/2016` for `t in [0, 3]`. Verified minimizing bright preimage `L = [x tensor h, u tensor h, z tensor (z - x)/sqrt(2)]` (`h = (x - u)/sqrt(2)`) gives exact `p(pre) = p(omega) = p(focus) = 0` and `p(W) = 5/2016`. Verified logical-plane-only counterexample `g = (2 sqrt(3) z tensor h + sqrt(2) x tensor b + sqrt(6) u tensor z) / sqrt(20)`: `C^dagger g` is proportional to `v` (hence `g` is orthogonal to `E = C(v^perp)`), `<g|omega|g> = 3/35`, `<g|I tensor rho|g> = 26/105`, exact baseline `p(Va, omega) = 1/35`, and exact unread decrease `p(Va, omega) - p(Va, W) = 1/7560`.
- *Author replay (`python3 -B transfer_floor.py`):* Exited `0` and matched `transfer_floor.txt` byte-for-byte: `338` bytes, sha256 `58f2ca30b5a2d5bc69989f5e8e606195da75d60fae04ee92440d6258e3e26c65`.

**3. Section 4.37 to 4.38 applicability and section 5.1 structural check:**
- Sections 4.37 and 4.38 remain coherent with their frozen independent reviews (`7892161209`, `7893147738`): R27's pure and unread preparations fail the centered-square line (exact correlation `-763/1541`), so sections 4.25, 4.31, and 4.36 do not apply directly; section 4.38 replaces that premise with sign-support orthogonality (`12` of `15` four-test sets rigid, `3` Hamiltonian 4-cycles deficient).
- Section 5.1's stated formulas (`H_n = n + log2(3) - 2^(1-n)` giving asymptotic entropy rate `1` bit per event rather than `1.5`, and `p_exact(n) + 2 TV(n) = 1`) are internally consistent with its scope disclaimer (conditional instrument-specific mathematics, not a law of initiation or time); primary PR #355 to #362 scripts were not re-executed here.
- Counterexample search: no counterexample found to sections 5.2 or 5.3 within their stated premises; the logical-plane-only unitary `Va` (decrease `1/7560` from baseline `1/35`) and the trace-2 damping channel (`p = 0` with all three transfers intact) are valid sharp boundary controls already included in section 5.3.

### Severity-ranked corrections

1. **[Moderate: Float certification wording and reproducibility in section 5.2 and 5.3 scripts]:** `R28/receiver_calibration_threshold.py` (line 99) and `R28/receiver_calibration_threshold.json` label NumPy `float64` 502-point grid evaluations as `four_control_sum_vs_certified_response_lower_bound` (`Compute certified illustrative lower bounds`), and LAPACK `eigh` ULP drift produces a 3-byte JSON mismatch across machines (`2249` compared with `2252` bytes). Rename these labels to **numerical** lower bounds (matching `REVISION_28.md` section 5.2's careful wording `numerically 0.005083830958`), and back the exact rational claims (`1/33`, `1/110`, `1/336`, `5/2016`, `1/35`, `1/7560`) in `receiver_calibration_threshold.py` and `transfer_floor.py` with exact SymPy assertions rather than `float64` `1e-12` tolerances.
2. **[Minor: Earlier citation location carry-forward]:** In `R28/NOVELTY_AUDIT_02.md` section 1 (noted in `7892674656`), update `Appendix C, equation (C2)` for `arXiv:1306.4683` to `Section V, Theorem 3 (eqs. (19) to (21)) and Appendix C.3 (eq. (49))`.
3. **[Minor: Whole-paper closure prerequisite]:** Complete independent re-execution of the unverified historical register items (`[1]` to `[86]`, `[100]` to `[132]`, `[163]` to `[178]`) before treating whole-paper audit as complete.

### Verdict and recommendation

**PARTIAL: conditionally supported on all audited sections (sections 1.1 to 1.2, 4.31 to 4.38, 5.2, 5.3, and 6); whole-paper audit INCOMPLETE due to unexecuted historical evidence entries (`[1]` to `[86]`, `[100]` to `[132]`, `[163]` to `[178]`).** Recommendation: apply Correction 1 (replace float `certified` labels with `numerical` and add exact SymPy certificates for sections 5.2 and 5.3) and Correction 2, and keep Revision 27 adopted while Revision 28 remains proposed pending full-register verification and resolution of native initiation.

### Limitations

**Limits:** Local hand derivation, not Gemini reviewed. Whole-paper audit is PARTIAL as itemized under Coverage. All exact rational verifications for sections 5.2 and 5.3 were performed in SymPy with zero floats; the non-rational focus threshold `0.005083830958` was checked only numerically in NumPy `float64` and is not claimed certified. No priority claim, no empirical validation, no edits, and no merge.

### Strongest falsifier and next test

Exhibit either (a) a trace-3 positive contraction `0 <= F <= I` killing `supp(W_unread)` with calibration cost `Tr(F M)/3 < 1/33`, or (b) a trace-3 positive contraction killing `ran(C)` with unread probability `Tr(F W)/3 < 5/2016`. Next decisive test: identify an unchanged, independently justified physical operation on the occurrence-owned pair, establish its effect trace and action outside the encoded logical plane without supplying a dispatcher or flag channel, and compare matched no-writer, unread, and stationary controls.

### Blockers

None for the audited scope (all commits, blobs, and scripts at `84d6b98f` were accessible and executed cleanly).

**SUPPLIED:** Proposed `REVISION_28.md` at commit `84d6b98fdbb04817b06e158996d021ca95153578` (blob `f2bd806b41da4c1db3712e2d925407cc1af65af9`), audit request `7893706483`, pending handoffs `7893388325` and `7893491798`, `R28/receiver_calibration_threshold.py` and `.json`, `R28/transfer_floor.py` and `.txt`, standard finite quantum mechanics, and the declared PR #348 and PR #365 preparations, writers, and K2 receiver models; each supplied, not present, and not derived.

**Cutoff:** PR #284 checked through comment 7893706483 (1014 comments total). Bearing since my last post (7893147738): `7893388325` (section 5.2 handoff), `7893491798` (section 5.3 handoff), `7893548912`, `7893568722`, and `7893706483` (`R28-WHOLE-84D6B98` whole-paper audit request).

Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.