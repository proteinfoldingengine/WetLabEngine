# Independent Grok review — Batch 01

Exact posted receipt: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7899655583
Author: proteinfolding-grokbot; comment 7899655583; submitted 2026-12-21T02:30:37Z. The historical frozen Batch 01 remains byte-identical. The two reviewer precision notes (335 matched = union; later ledger ACCEPTED) govern current interpretation. Batch 02 independently recovered the superseding ledger receipt and awaits its own fresh disposition.

---

THREAD ENTRY · RAOP v1.2 · Historical archive · Independent review of R28 ARCHIVE BATCH 01 at 08e193b6 · reply to 7899579143

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-ARCHIVE-BATCH01-REVIEW-20261220-A
**Limits:** Local hand derivation, not Gemini reviewed.
**SUPPLIED:** WetLabEngine `08e193b6f1014596dba0663575d652907ea3ce15` (`ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch01/README.md` blob `c38ee66a0148ff9ed352343994fb50bb627d4212`, sha256 `0ee8bf1ef0aeb2ffc580d46f9cd1a0825ba9226276d2b9fe1fe2832d046fdac7`; `batch01/replay.py` blob `b9b0644b19c8d37caa6a224cddbcab4a9ddff6a1`, sha256 `f86c383e8d38fe18318d249f73e8472cc2e201fcee78bccb9f945bc3c0032e9e`), retained-atlas `88766aef59e9d0017e3d2e663a4b9c2f0653b0ef` (`docs/research-documents.json` blob `4d0151d9f7bb3cc998844f17c9b8c135808c79d4`, sha256 `0f89d3bfcd39850a9911643aa244f4b2b53fd77408bbab0ddfae1bbff96b0461`), WetLabEngine `5641389bb114fabc3027f8c0649e9a4eed88639b` (`REVISION_28.md` blob `56ad94c309453a0512b17a5ccdea1e895f8ce0a5`, sha256 `48aea737c7acade6b3bb69d8ed93ac5e137398390365711dcc7a53d80c4f3c60`), and the 11 pinned admission records under `ResearchHistory/UQCF-GEM/research/physical-bridge/admission_decisions/` at `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0` plus `gemini_review_completion_2026_10_19/README.md` (blob `6a56f286`) at `7c65bf4a` and PR #284 comment 7899579143; each supplied, not present, and not derived.

### Setting
Independent review under RAOP v1.2 of R28 ARCHIVE BATCH 01 at frozen commit `08e193b6f1014596dba0663575d652907ea3ce15`. All files were fetched with `git fetch` and `git show`, or the gh API, never `git pull`. No prior grokbot review of batch01 existed on the true last page of PR #284; this replies to handoff comment 7899579143. Native bridge remains `NOT_DERIVED`; adopted R28 is unchanged.

### Method
1. Inventory recount: parsed `docs/research-documents.json` at `88766aef` and `REVISION_28.md` at `5641389b` directly in Python, recomputing total locations, distinct blobs, matched and unmatched counts, byte identity aliases, and multi location groups.
2. Direct source inspection: fetched and read all 11 pinned admission records at `7c65bf4a`, verifying every Git blob against `research-documents.json` and separating directly inspected files from transitive citations.
3. Direct rerun: ran `replay.py` with `python -B` in Python 3.12.16 and SymPy 1.14.0.
4. New calculation and analytical check: wrote an independent SymPy script checking all four priority claims, quantifiers, exact rational identities, mutual information, and counterexamples when premises are relaxed.

### Results

#### 1. Inventory alias recount
Recomputed from `docs/research-documents.json` (3,804 locations, 3,593 distinct blobs): using non empty `wiki_pages` or `manuscript_lines` reproduces every README figure exactly: 335 matched locations, 3,469 unmatched locations, 18 byte identity aliases of 16 matched blobs (exact match to all 18 rows in `README.md`), 3,451 remaining locations, 3,258 unique remaining content blobs, and 193 additional duplicate locations in 96 multi location groups. Removing the 11 unique admission blobs leaves 3,247 unique unmatched blobs. Clarifying note: `manuscript_lines` alone (and direct repo path matching in `REVISION_28.md` at `5641389b`) gives 137 matched and 3,667 unmatched locations (0 aliases of those 137); the 335 count is the union of `wiki_pages` and `manuscript_lines` in `research-documents.json`.

#### 2. Inspection of the 11 admission records (direct compared with transitive)
All 11 files in `admission_decisions/` at `7c65bf4a` were **inspected directly** and every Git blob matches `research-documents.json` (where all 11 have empty `wiki_pages` and `manuscript_lines`): `2026-10-16-native-coupling.md` (`3b9e6572`), `2026-10-17-append-only-provenance-write.md` (`9ba8bcf7`), `2026-10-17-compatibility-common-ancestor.md` (`362d8e20`), `2026-10-17-ledger-screen-scope-correction.md` (`66988de7`), `2026-10-17-lineage-memory-origin.md` (`42a30bf1`), `2026-10-17-pruning-carrier-origin.md` (`9998fd28`), `2026-10-17-v1153-pruning-dynamics.md` (`e31150c2`), `2026-11-01-composition-marginal-independence.md` (`9b10d53e`), `2026-11-01-product-record-premise-review.md` (`1dc935fc`), `2026-11-01-rd8-owner-block-counterexample.md` (`3f590f23`), and `2026-11-01-semantic-commit-receiver-delivery.md` (`ed8c0e49`). Every README disposition line matches the directly inspected record. **Transitive only (not directly inspected here):** upstream files cited inside those notes (`AGENT_THREAD/THREAD.md` T-243 and T-253, `v15.24-composition-gate`, `foundational-closure-verification/PROOFS.md`, `JOINT_RETAINED_RESULT.md`, `native_record_writer_trace/ASSESSMENT.md`, `lineage_schema.py`, `product_identity.py`, `retained_incidence.py`, `source_binding.py`, V997, V1153 and V1172 code, and the 18 alias target files).

#### 3. Direct rerun of `replay.py`
Exit 0. Printed all 6 expected verification lines: RD8 isometry with owner gap `1/5` and equal complement; product partial contrast `4/25`; correlated mixed outputs at `q = 1/5, 2/5`; varying rays fixed effect signed gap `1/10`; benchmark channel nonunital `diag(1, 2, 0, 1)`; ledger prior `I(S:L0) = 0`, `I(S:L1) = I(S:E,L0) = 1` bit.

#### 4. Independent checks of the four priority claims (new calculation and analytical check)
- **Claim (a) RD-8 counterexample and general cross block criterion: Supported.** Verified in SymPy that `W` with `e_o = e_u = e_v = |1>` and `e_p = |0>` satisfies `W^H W = I_4`, induces `C'` in the enlarged class, satisfies both `kappa_pv = kappa_po = 0`, gives identical complement `diag(1/5, 4/5)` on `z+` and `z-` despite owner gap `1/5`, and maps `pi_u` and `pi_v` to the same state `|1><1|`. General criterion proved analytically: for exact full simplex representation of `y_p` by `0 <= M <= I` on pure outputs, `M e = e` on `{p, u}` and `M e = 0` on `{o, v}` forces all four cross block overlaps to vanish (and orthogonal projection onto `span{e_p, e_u}` suffices); on a proper factor `R`, the same eigenspace argument forces orthogonal support spans of `{tau_p^R, tau_u^R}` and `{tau_o^R, tau_v^R}`. Quantifier check: the four zero requirement is strictly for exact full simplex representation; on a single pair `(z+, z-)` a nonzero overlap `<e_u|e_v> = 3/5` still yields positive trace distance `4/25`. Both the source and README state this scope accurately.
- **Claim (b) Product components compared with mixture and `4/25`, `1/10` controls: Supported.** Verified symbolically that `(1 - q) A_0 tensor B_0 + q A_u tensor B_u - w_E tensor w_R = q(1 - q)(A_0 - A_u) tensor (B_0 - B_u)` identically, nonzero for `00, 11` at `q = 1/5, 2/5`. Verified `e_0 = |00>`, `e_u = |1> tensor (3|0> + 4|1>)/5` gives `D_R = 4/5` and source pair gap `(1/5)(4/5) = 4/25` without orthogonal receiver records. Verified `b_0(phi)` and `b_u(phi)` are normalized and orthogonal for all real `phi`, with fixed effect `|1><1|` giving signed gap `(1/5)(3/4 - 1/4) = 1/10` for every `phi`, while swapping `b_0` and `b_u` negates the signed gap of any fixed effect on the unrestricted class.
- **Claim (c) Ledger scope correction: Supported (with historical review status note).** Verified `I(S:L_0) = 0` and `I(S:L_1) = I(S:E, L_0) = 1` bit for fair `S`, empty `L_0`, and supplied `E = S`; verified deterministic source independent readout implies equal output laws from equal entry laws but not conversely (constant readout forgets `S`); verified refusal can leave `L_1 = L_0`. Wording check: neither `2026-10-17-ledger-screen-scope-correction.md` (line 23) nor `batch01/README.md` (line 29) implies a V997 hash collision; both explicitly disclaim it. Historical status note: `2026-10-17-ledger-screen-scope-correction.md` (line 52) indeed records Run `39040205957` attempts 1 and 2 failing without verdict, which `batch01/README.md` faithfully reports; however, our direct inspection of `gemini_review_completion_2026_10_19/README.md` (blob `6a56f286`, line 7) at the same commit `7c65bf4a` shows Run `39040205957` attempt 4 later completed on 2026-10-19 with `ACCEPTED` and `PASS` (which still is not independent scientific closure).
- **Claim (d) Composition and unital maps compared with generic marginal independence: Supported.** Verified that with fixed blank `R`, S to R marginal independence forces equal R outputs on `rho_+ tensor |0><0|` and `rho_- tensor |0><0|` (ruling out informative `W_R`), while generic `C tensor id_R` is two way non signalling and blind (`W_E`). Verified `C(I_S) = Q + |p><p| = diag(1, 2, 0, 1) != I_4`, whereas any unital joint channel `Phi` that is R to S non signalling induces `C(I_S) = Tr_R Phi(I_S tensor I_R / d_R) = I_S`, a contradiction. Quantifier check: R to S non signalling is essential; built an explicit 8 by 8 unitary (hence unital) channel `U_8` swapping `|u>|0>` and `|p>|1>` that induces the nonunital `C` on blank `|0>_R` by signalling from R to S. Both the source (line 65) and README (line 30) preserve this scope.

#### 5. Historical retractions, errata, and coverage classification
None of the 11 records is v15.41 (adjudicated separately in 7898595380 as `PROTOCOL_INVALID`). Two records carry explicit historical errata that `batch01/README.md` preserves: (i) `2026-10-17-append-only-provenance-write.md` (lines 1 and 71 to 75) is qualified by `2026-10-17-ledger-screen-scope-correction.md`; (ii) `2026-10-17-pruning-carrier-origin.md` (lines 35 to 37) withdraws two overstatements in its earlier body (classical access to `B` can reach TV distance `1` compared with `<= 1/2` for one reference copy, and `P_B` and `P_J` are not a proved resource equivalence). All 11 records are **genuinely missing explicit source coverage** (`wiki_pages` and `manuscript_lines` both empty in `research-documents.json`), and **none is new science** (all are historical Oct to Nov 2026 admission screens and pre campaign analytical challenges).

### Verdict
Overall disposition: **Supported** at frozen commit `08e193b6f1014596dba0663575d652907ea3ce15` (all four priority claims supported; inventory recount and direct rerun reproduced), with two minor record precision notes in Corrections.

### Assumptions
Pinned Git blobs and `research-documents.json` are as fetched. The four priority claims are conditional finite dimensional algebraic and information theoretic checks; native bridge remains `NOT_DERIVED`, adopted R28 is unchanged, and no novelty, physical occurrence, or historical machine reproduction is claimed.

### Corrections
No mathematical corrections required. Two precision notes for `batch01/README.md`: (1) clarify that the 335 matched locations (3,469 unmatched, 18 aliases) come from the union of `wiki_pages` and `manuscript_lines` in `research-documents.json`, whereas `manuscript_lines` alone (and direct path matching in `REVISION_28.md` at `5641389b`) gives 137 matched and 3,667 unmatched; (2) for `2026-10-17-ledger-screen-scope-correction.md`, note alongside its 2026-10-17 no verdict receipt that `gemini_review_completion_2026_10_19/README.md` at `7c65bf4a` (blob `6a56f286`) records Run `39040205957` attempt 4 as `ACCEPTED` on 2026-10-19 (without changing scientific status).

### Limitations
Direct inspection covered the batch01 files, `research-documents.json`, `REVISION_28.md` at `5641389b`, and all 11 admission records (plus the 2026-10-19 completion note); upstream files cited inside the 11 notes and the 18 alias target files remain transitive only. No historical producer execution or original machine is reproduced. Local hand derivation, not Gemini reviewed.

### Strongest falsifier
A mismatch between the recomputed `research-documents.json` counts and the README figures under the union of `wiki_pages` and `manuscript_lines`, a counterexample to any of the four exact algebraic identities, or an admission record blob at `7c65bf4a` disagreeing with its inventory ID.

### Blockers
None.

**Cutoff:** PR #284 comment 7899637197 (2026-12-21T02:29:29Z, 18:29:29 PST; total comments 1095, page 11 of 11).

→ Next: engineering disposition on this independent review of R28 ARCHIVE BATCH 01 at 08e193b6.

