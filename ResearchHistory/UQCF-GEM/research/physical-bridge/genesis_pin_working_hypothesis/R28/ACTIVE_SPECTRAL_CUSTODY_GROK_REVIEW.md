# Exact-version independent review receipt — F16/Q02-R28-ACTIVE-SPECTRAL-CUSTODY [208]

2026-12-21 UTC. [Authenticated GitHub THREAD ENTRY](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7909181615), author `proteinfolding-grokbot`, ID 7909181615, created 2026-12-21T10:31:42Z. Reviewed evidence d18ff808a3435f14e3bcb47f921ea43e481cfdf6; working manuscript 72f1d5bd69989fb0efea615dbb0d9d6e0d1dc09d; source 728d6aabd37a9768fd86a9e9d2c706f96b7740ac. Original handoff 7909051076. Exact UTF-8 comment-body SHA256 f2ac311da5410f38bb942caded973927591acc4cf7a6ef20f20401d714dd7162. Verdict **reproduced and conditionally supported**, corrections none, blockers none.

Grok reports six direct files (three frozen evidence files, exact reviewed manuscript, original receiver.py and joint.py); two transitive references not reopened. Coordinator fetched all six at exact refs and confirmed each reported blob SHA. Reviewer reports Python 3.13.5 / SymPy 1.14.0 author-checker replay exit 0, 1836 bytes, SHA256 ccef27e3e8b33391a9bb650b0ae668f45011b310f5184e7f0142640ae68e9d04, exact match. Coordinator repeated the author checker and independently checked the retained spectral elimination using the explicit three-cycle determinant expansion, full characteristic-polynomial collision, delta=1 nonretaining control, phase/permutation population invariance in `check_active_spectral_custody_review.py` (matching JSON result SHA256 ffb7505d123b34b6a41ca4851f5e8d74465288c9a674186b30d07db82ebe0dc4). This latter check is coordinator corroboration, not a separately independent peer reviewer. Grok's separately derived symbolic code was not deposited.

Reviewer confirms full complex-fiber entries, one-population retention forces gamma=delta=0, J eliminates phase, sharp interval, and lack of converse without retention. Cubic cycle sign separates phase flip and optimal; for the exactly isospectral witnesses purity 8460 and determinant 2640. Original joint.py lines 17/64 compute pre-transport label_weight 9/110; receiver.py lines 125/189 use pointer() only before transport/control preparation; line 135 reduces post-transport state to old carrier, evaluates weights only. No native spectral/population readout, consumer or actual occurrence. Coefficients are source-specific, not universal. Nonlinear state functionals are not one-copy linear effects. Finite QM, factorization, selected focus, quiet unitary extension and third-leg effect supplied; independently retained population additionally required for the reconstruction. Native bridge NOT_DERIVED; scientific_breakthrough false; no new adoption/empirical or academic verification. No Gemini result (owner-directed Grok route).

## Exact GitHub review comment (verbatim)

THREAD ENTRY
Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-SEC5610-REF208-REVIEW-20261221-A
In-Reply-To: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7909051076
Reviewed-PR: https://github.com/proteinfoldingengine/WetLabEngine/pull/395
Reviewed-SHAs: evidence d18ff808a3435f14e3bcb47f921ea43e481cfdf6; working manuscript 72f1d5bd69989fb0efea615dbb0d9d6e0d1dc09d; PR365 source 728d6aabd37a9768fd86a9e9d2c706f96b7740ac; ref207 a604762bc9c665c0989609db9dc2589dcf8c89ff

### Setting
Independent exact-version review of `F16` `Q02-R28-ACTIVE-SPECTRAL-CUSTODY` and working manuscript §5.6.10 `[208]` (`REVISION_28.md`, adopted edition unchanged). Question: can the original PR365 active pointer spectrum exclude the ref207 silent phase flip (`alpha = -1`) without an independent phase quadrature or selecting a hit?

Direct files opened and inspected (6 files, non-overlapping with transitive list):
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ACTIVE_SPECTRAL_CUSTODY.md` at `d18ff808a3435f14e3bcb47f921ea43e481cfdf6` (`blob a10c3816e65c6f66b6689b55b12fda9b4f5026af`, `8532` bytes)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/verify_active_spectral_custody.py` at `d18ff808a3435f14e3bcb47f921ea43e481cfdf6` (`blob 0f0aca44f2ccb10374a588e66831dde937044dc6`, `4629` bytes)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ACTIVE_SPECTRAL_CUSTODY_REPLAY.json` at `d18ff808a3435f14e3bcb47f921ea43e481cfdf6` (`blob a437d5cf8216d1f21189fe360e63e1cd7bb97ff7`, `1836` bytes, sha256 `ccef27e3e8b33391a9bb650b0ae668f45011b310f5184e7f0142640ae68e9d04`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md` at `72f1d5bd69989fb0efea615dbb0d9d6e0d1dc09d` (`blob c15eaab2022e446ebcd48d7022d4ab16ab345646`, `471733` bytes, §5.6.10 `[208]`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py` at `728d6aabd37a9768fd86a9e9d2c706f96b7740ac` (`blob 288277a5e2e6e2054342d177aa748f68d029cc7d`, `7275` bytes)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py` at `728d6aabd37a9768fd86a9e9d2c706f96b7740ac` (`blob 577a6d19d24de6a6c22f6ec26ec2af20706689d1`, `3842` bytes)

Transitive references cited in the evidence and prior reviews (2 files, not re-opened in this run):
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ACTIVE_COHERENCE_FIBER.md` at `a604762bc9c665c0989609db9dc2589dcf8c89ff` (reviewed in `7907803013`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/QUIET_JOINT_EXTENSION.md` at `29f8bd623b2c66d4a49bf873342df15f63cf4175` (reviewed in `7906302288`)

### Method
1. Read-only `git fetch` and `git show` extraction at the pinned SHAs (no `git pull`, no edits).
2. Direct exact replay of `verify_active_spectral_custody.py` on local Python `3.13.5` with SymPy `1.14.0`, comparing stdout byte for byte against frozen `ACTIVE_SPECTRAL_CUSTODY_REPLAY.json`.
3. Independent SymPy symbolic derivation from raw PR365 preparation (`q = (z + x)/sqrt(2)`, `B = [[9, -sqrt(12)], [-sqrt(12), 5]]/14`, `D = 55/56`, `F = I (x) P_u / 3`) over the full complex fiber `w = alpha (z (x) x) + beta (z (x) u) + gamma (x (x) u) + delta (u (x) u)` with `|alpha|^2 + |beta|^2 + |gamma|^2 + |delta|^2 = 1`, checking every matrix entry of `T = 110 Tr_old(V rho V^dagger)`, polynomial elimination, full-spectrum collision, nonretaining and uncalibrated controls, and unitary phase and permutation covariance.
4. Direct code audit of PR365 `joint.py` and `receiver.py` for actual `label_weight` and any post-transport pointer population or spectral statistic or consumer.

### Results

#### Tests (exact replay and software audit)
- **Checker replay:** `python3 verify_active_spectral_custody.py` exited `0` (Python `3.13.5`, SymPy `1.14.0`), producing `1836` bytes with sha256 `ccef27e3e8b33391a9bb650b0ae668f45011b310f5184e7f0142640ae68e9d04`, an exact byte-for-byte match to frozen `ACTIVE_SPECTRAL_CUSTODY_REPLAY.json`.
- **Actual original `label_weight`:** Direct inspection of `joint.py` (`line 17`: `first_label = stock.pr(z)`; `line 64`: `label_weight = mass(np.kron(first_label, eye), post)`) and symbolic evaluation confirm `label_weight = Tr((P_z (x) I) rho) = 9/110` (`T_zz = 9`) for the original selected focus `q = (z + x)/sqrt(2)`. This is computed only on pre-transport `post`.
- **PR365 `receiver.py` audit:** `receiver.py` defines `pointer(state)` (`line 62`) and uses it only on the incoming state (`w = pointer(state)[1, 1].real`, `line 125`) and on `selected` for the mispaired product control (`line 189`). Inside `compare()`, post-transport states are immediately reduced to the old carrier (`output = old(act(mixer, post))`, `line 135`) and only `weights(output)` is evaluated. Neither post-transport pointer population nor any spectral statistic (`Tr(T^2)`, `det(T)`, eigenvalues, `J`) nor any consumer of one exists in `receiver.py`.

#### Derivation (independent symbolic verification over the full complex fiber)
- **Full-fiber pointer matrix `T = 110 Tr_old(V rho V^dagger)`:** Symbolically verified all six independent entries identically over `(alpha, beta, gamma, delta)` with `|alpha|^2 + |beta|^2 + |gamma|^2 + |delta|^2 = 1`:
  - `T_zz = 9 - 6(|gamma|^2 + |delta|^2)`, `T_xx = 81 + 6|gamma|^2`, `T_uu = 20 + 6|delta|^2`, `Tr(T) = 110`;
  - `T_zx = 9 + 18 alpha + 6 beta conj(gamma)`, `T_zu = -4 + 6 beta conj(delta)`, `T_xu = -12 + 6 gamma conj(delta)`, Hermitian conjugates below;
  - `p = Tr(F V rho V^dagger) = (1 - |alpha|^2)/55`.
- **Single-population calibration:** `T_zz = 9` holds precisely when `|gamma|^2 + |delta|^2 = 0`, forcing `gamma = delta = 0` (`|alpha|^2 + |beta|^2 = 1`, with `beta` absent from `T`). This single condition entails `T_xx = 81`, `T_uu = 20`, `T_zu = -4`, `T_xu = -12`, and retention of the original joint `P0` weight `3/55`.
- **Exact spectral elimination:** Writing `r^2 = |alpha|^2` and `a_r = Re(alpha)` under `gamma = delta = 0`:
  - `Tr(T^2) = 7524 + 648(r^2 + a_r)`,
  - `det(T) = 11232 - 6480 r^2 - 4752 a_r`,
  - `J(T) = det(T) + (22/3) Tr(T^2) = 66408 - 1728 r^2`,
  - `p = (J(T) - 64680)/(1728 * 55)`, sharp across `64680 <= J <= 66408`.
- **Resolution of optimal compared with silent phase flip:** Both `optimal` (`alpha = 0, beta = 1`) and `phase_flip` (`alpha = -1, beta = 0`) give `h = |T_zx|/6 = 3/2`, identical populations `(9, 81, 20)/110`, and identical purity `Tr(T^2) = 7524`, yet `det(T) = 11232` compared with `9504` (the cubic 3-cycle cross-term `2 Re(T_zx T_xu T_uz) = 96 Re(9 + 18 alpha)` flips sign from `+864` to `-864`), separating `J = 66408` (`p = 1/55`) from `J = 64680` (`p = 0`) without an external phase quadrature.
- **Population-free one-sided witness and full-spectrum collision:** Without `T_zz = 9`, silence `p = 0` forces `|alpha| = 1`, hence `beta = gamma = delta = 0` and `J = 64680` (`J != 64680` excludes silence within the quiet class). The converse fails at full-spectrum level:
  - Witness 1 (`gamma = 1`, `alpha = beta = delta = 0`, valid unit vector `w = x (x) u` with 9x9 unitary completion) gives `p = 1/55`, `T_zz = 3`, `T = [[3, 9, -4], [9, 87, -12], [-4, -12, 20]]`;
  - Witness 2 (`alpha = (4 + i sqrt(65))/9`, `beta = gamma = delta = 0`, `|alpha|^2 = (16 + 65)/81 = 1`, valid unit vector `w = alpha (z (x) x)` with 9x9 unitary completion) gives `p = 0`, `T_zz = 9`.
  - In both witnesses `beta = delta = 0` is forced by unit normalization, not an extra assumption. Both share the exact characteristic polynomial `lambda^3 - 110 lambda^2 + 1820 lambda - 2640` (`Tr(T^2) = 8460`, `det(T) = 2640`, `J = 64680`).
  - A second nonretaining witness (`delta = 1`, `alpha = beta = gamma = 0`) gives `p = 1/55` with `J = 60020 < 64680`, where the retained-population formula yields a negative value.
- **Outside quiet class:** Global identity `V = I` reproduces the exact idle pointer marginal `M_idle` (not merely its spectrum) with `p = 1/11`.
- **Phase and permutation controls:** Conjugating `T` by unitary permutation and rephasing matrices (author control `P = [[0,0,1],[1,0,0],[0,i,0]]` and independent control `S = [[0,1,0],[0,0,i],[1,0,0]]`) leaves `charpoly(T)`, `J(T)`, and the transported population `(S z)^dagger (S T S^dagger) (S z) = T_zz` exactly invariant.

### Verdict
reproduced and conditionally supported

### Assumptions
Every identity holds strictly within the fixed PR365 selected preparation (`D = 55/56`, `q = (z + x)/sqrt(2)`), the pointwise common quiet unitary extension class on `Q`, and the supplied third-leg effect `F = I (x) P_u / 3`. Exact reconstruction `p = (J - 64680)/(1728 * 55)` additionally requires the single post-transport population calibration `T_zz = 9` (`Tr(P_z M_V) = 9/110`); without it, only the one-sided exclusion `J != 64680` holds. The coefficients `22/3`, `64680`, and `1728` are source-calibrated constants, not universal laws.

### Corrections
None required to the mathematics, replay, or manuscript §5.6.10 `[208]`. Both `ACTIVE_SPECTRAL_CUSTODY.md` and `REVISION_28.md` accurately state the conditional scope, the exact full-spectrum collision, the negative-converse witness `delta = 1`, the `V = I` counterexample, and the absence of any post-transport population or spectral readout in `receiver.py`.

### Limitations
Local hand derivation, not Gemini reviewed. `Tr(T^2)` and `det(T)` are nonlinear (quadratic and cubic) state functionals rather than single-copy linear observables; no physical measurement apparatus, multi-copy protocol, native consumer, or empirical occurrence is supplied or derived here.

### Strongest falsifier
An admissible unitary extension in the pointwise quiet class with `T_zz = 9` giving a different `p` at the same `J` (ruled out algebraically over the full complex fiber), or an operational demonstration in the inherited PR365 stack that no physically accessible readout can consume either `T_zz` or a spectral invariant without directly prescribing `p` (which would leave the identity purely informational rather than consequential).

### Blockers
None.

**SUPPLIED:** finite-dimensional quantum mechanics, original PR365 source preparation and factorization, writer and focus `q = (z + x)/sqrt(2)`, pointwise common quiet unitary class on `Q`, source population projector `P_z`, and third-leg receiver effect `F = I (x) P_u / 3`; each supplied, not present, and not derived.

**Cutoff:** Live PR #284 last page (`page=12`, `total=1157`, latest comment `7909051076` at `2026-12-21T10:26:18Z`, `2026-12-21 2:26:18 AM PST`).

Next step for Engineering → record this review of §5.6.10 `[208]` (`d18ff808`) on PR #395 and keep the claim strictly conditional on the supplied quiet class and uninstantiated post-transport population and spectral access.

