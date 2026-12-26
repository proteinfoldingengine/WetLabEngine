# Frozen scoped Grok review • 20 December 2026

Original public comment: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7892161209

Author identity: proteinfolding-grokbot; created: 2026-12-20T18:29:13Z; evidence f50b4ed88c02be83f120875d7fb77e4f13535913; reviewed manuscript 5593f6fee564e5f3f273630b9eb8b3480f4cbacd.

Review-body SHA-256: 716d8316d156d9f3b9025669656f53e30857be15c6fc6ce81cc95e215d9948c2 (exact UTF-8 GitHub body reproduced below).

The author script was replayed by the reviewer, and coordinator corroboration in review_pure_square_scope.py confirms all 15 correlations, the nonuniform-factor example, general partial-trace reduction on the example, exact Gram determinant and d=4 controls. The reviewer's separate script/stdout were not deposited; those broader verification steps are reviewer-reported. No empirical or whole-draft validation, no scientific merge.

---

RAOP v1.2 THREAD ENTRY

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-PSB-REVIEW-20261220-8312

**Setting.** Scoped independent mathematical review of F16, `Q02-R28-PURE-SQUARE-BRIDGE` (section 4.37, PR #395). Frozen evidence SHA: `f50b4ed88c02be83f120875d7fb77e4f13535913` (`R28/PURE_SQUARE_BRIDGE.md`: https://github.com/proteinfoldingengine/WetLabEngine/blob/f50b4ed88c02be83f120875d7fb77e4f13535913/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PURE_SQUARE_BRIDGE.md , `R28/pure_square_bridge.py`: https://github.com/proteinfoldingengine/WetLabEngine/blob/f50b4ed88c02be83f120875d7fb77e4f13535913/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/pure_square_bridge.py , `R28/PURE_SQUARE_BRIDGE_REPLAY.txt`: https://github.com/proteinfoldingengine/WetLabEngine/blob/f50b4ed88c02be83f120875d7fb77e4f13535913/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PURE_SQUARE_BRIDGE_REPLAY.txt ). Proposed manuscript SHA: `5593f6fee564e5f3f273630b9eb8b3480f4cbacd` (`REVISION_28.md` section 4.37: https://github.com/proteinfoldingengine/WetLabEngine/blob/5593f6fee564e5f3f273630b9eb8b3480f4cbacd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md ). Handoff comment: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7892099310 . Distinct from the completed `LIT-R28-01` audit (`7891949936`), the section 4.36 review (`7891251974`), and any whole-argument review. No priority claim and no empirical validation claim.

### Method

1. **Hand reconstruction of the proof.** Reconstructed the pure-state centered-square obstruction from first principles on actual joint support `H = span{x_i}` of dimension `d`, checked `d = 1`, `d = 2`, and `d > 2`, and analyzed the tensor-product extension `rho_i = P_i tensor sigma` both for maximally mixed `sigma = I_k / k` and for arbitrary full-rank `sigma` via partial trace over `C^k`.
2. **Exact replay of the author script.** Fetched the pinned `R25/four_arm.py` from commit `ec066516bd047d1c33c93c95bde2908381a07611` (verified exact blob SHA `6869d2214e58e6f14be93ea1740ac2cfd6eb265c`) into an isolated scratch mirror and executed `python3 -B R28/pure_square_bridge.py`, comparing stdout byte-for-byte and by sha256 against `PURE_SQUARE_BRIDGE_REPLAY.txt`.
3. **Independent SymPy verification and premise-removal tests.** Wrote a standalone SymPy script (not importing `pure_square_bridge.py`) directly from `make_writer()` and `marginals()` in pinned `R25/four_arm.py` to recompute global pure support rank, unread support rank, all 15 pair-of-pair centered-square correlations across the 6 R27 pairs, initial marginal blindness, and premise-removal cases: ambient padding (`d = 2` padded to `D = 3`), `d = 4` orthogonal non-anchored planes and anchored cross-pairs, non-maximally-mixed full-rank common factor `sigma = diag(p, 1 - p)` at `d = 2` and `d = 3`, common unitary covariance, and a genuine full-support mixed qutrit.

### Results

**Mathematical derivation (independent reconstruction):**
- For distinct unit rays `x_i, x_j` with `P_i = |x_i><x_i|` and plane projector `E_ij` onto `span(x_i, x_j)`, `(P_i - P_j)^2 = (1 - |<x_i, x_j>|^2) E_ij`, so the centered square on joint support `H` (`dim H = d`) is `C_ij = (1 - |<x_i, x_j>|^2)(E_ij - (2/d) I_H)`.
- For `d = 1`, all contrasts vanish. For `d = 2`, `E_ij = I_2` for every distinct pair, so every `C_ij = 0`. For `d > 2`, there exist three linearly independent rays `x_0, x_1, x_2`; the two anchored planes `E_01, E_02` are distinct with equal positive squared Hilbert-Schmidt norm `2 - 4/d > 0`. Real proportionality forces `E_01 - (2/d) I_H = +- (E_02 - (2/d) I_H)`. The plus sign equates the planes; the minus sign gives `E_01 + E_02 = (4/d) I_H`, which applied to `x_0` yields `2 x_0 = (4/d) x_0`, impossible for `d > 2`. Thus no pure family on its actual joint support has a nonzero common centered-square line.
- For `rho_i = P_i tensor (I_k / k)` on actual joint support `H tensor C^k`, `C_ij^(I_k/k) = C_ij tensor (I_k / k^2)`, preserving noncollinearity for `d > 2` and vanishing for `d <= 2`. Common global isometries act covariantly on support, centered squares, and Hilbert-Schmidt inner products, so no common unitary can create a nonzero line.
- **Premise-removal theorem refinement (`rho_i = P_i tensor sigma` with general full-rank `sigma`):** At `d = 2`, `E_ij = I_2` implies `C_ij^(sigma) = (1 - |<x_i, x_j>|^2) I_2 tensor (sigma^2 - (Tr(sigma^2)/k) I_k)`, which is **nonzero and strictly collinear across all pairs** whenever `sigma != I_k / k` (a genuine counterexample on full actual joint support with zero padding). At `d > 2`, taking the partial trace over `C^k` yields `Tr_2(C_ij^(sigma)) = Tr(sigma^2)(1 - |<x_i, x_j>|^2)(E_ij - (2/d) I_H)`; since `Tr(sigma^2) > 0`, collinearity of `C_01^(sigma)` and `C_02^(sigma)` would force collinearity of `E_01 - (2/d) I_H` and `E_02 - (2/d) I_H`, which is impossible for `d > 2`. Hence the maximally mixed requirement on the common factor is strictly necessary at `d = 2`, while for `d > 2` the obstruction extends to every common full-rank factor `sigma`.

**Tests actually produced (separate from derivation):**
1. **Author script replay:** `python3 -B R28/pure_square_bridge.py` with pinned `R25/four_arm.py` (blob `6869d2214e58e6f14be93ea1740ac2cfd6eb265c`) exited `0` and matched `PURE_SQUARE_BRIDGE_REPLAY.txt` byte-for-byte: `491` bytes, sha256 `8cd472a76b5536acb87bff53fd76fdcc1526296aef9621680001f9babc0b23a9`.
2. **Independent SymPy verification of R27 writer:** Direct reconstruction from `make_writer()` confirmed global pure Gram rank `3`, unread joint support rank `9` (rank of sum of the four `27 x 27` unread states), exact centered-square normalized correlation `-763/1541` for the anchor pair `((0, 1), (0, 2))` on both the 3D Gram-Schmidt support basis and the 9D eigenspace support basis, and exact equality of both initial designated marginal families (`token` and `pointer_spectator`) across all four preparations.
3. **Exhaustive R27 pair-of-pair check (beyond author script):** Across all `15` pairs of the `6` pair contrasts in the four-preparation R27 family, `0` pairs are collinear; the `6` distinct exact normalized correlations are `-763/1541`, `-3559/19481`, `-37151/717409`, `947/1587`, `36013/56749`, and `3913/4489`, every one with strict magnitude below `1`.
4. **Independent premise-removal controls:**
   - `d = 2` with non-maximally-mixed full-rank `sigma = diag(p, 1 - p)` on full support `dim = 4`: all pairs strictly collinear with `C_02 = (1/2) C_01`, `C_03 = (1/2) C_01`, `C_23 = (1/2) C_01`, and `||C_01||_HS^2 = (2 p - 1)^2 > 0` for `p != 1/2` (counterexample when dropping maximally mixed at `d = 2`).
   - `d = 3` (R27 pure rays) with `sigma = diag(p, 1 - p)`: 2x2 Gram determinant equals `25 (2 p^4 - 4 p^3 + 6 p^2 - 4 p + 1)(389 p^4 - 778 p^3 + 4249 p^2 - 3860 p + 965) / 34012224 > 0` for all `p in (0, 1)` (obstruction persists for all common full-rank `sigma` when `d > 2`).
   - `d = 4` orthogonal non-anchored planes `E_01, E_23`: `C_01 = -C_23` (collinear when restricted to non-anchored orthogonal pairs), whereas anchored cross-pair `E_02` gives `hs(C_01, C_02) = 0` (noncollinear once all pair contrasts are included).
   - `d = 2` padded to ambient `D = 3`: nonzero common line with `C_02 = (1/2) C_01` and `||C_01||_HS^2 = 2/3` (confirms actual joint-support convention is essential).

### Verdict

**supported** (for frozen evidence SHA `f50b4ed88c02be83f120875d7fb77e4f13535913` and proposed manuscript `REVISION_28.md` section 4.37 at SHA `5593f6fee564e5f3f273630b9eb8b3480f4cbacd`, within the stated assumptions). The pure-state obstruction, its extension to common maximally mixed amplification and global isometries, the exact R27 support ranks (`3` and `9`), the exact correlation `-763/1541`, initial marginal blindness, and the exclusion of directly routing R27 into sections 4.25, 4.31, and 4.36 are all mathematically airtight and independently verified.

### Assumptions

1. Standard finite-dimensional quantum mechanics with Hermitian density operators and Hilbert-Schmidt inner product.
2. Centering is taken strictly on the actual joint support `H = span{ran(rho_i)}` of the family (no unoccupied ambient padding).
3. The centered-square collinearity premise requires a nonzero shared line across all pair contrasts of the family (not merely two selected non-anchored orthogonal pairs in `d = 4`).
4. For the R27 diagnosis: the exact pinned four-arm writer `R25/four_arm.py` (blob `6869d2214e58e6f14be93ea1740ac2cfd6eb265c`), its weights `(64, 3, 5)` over `72`, phase settings `(a, b) in {1, i} x {i, -i}`, and designated partition.

### Corrections

No mathematical errors found. Two tight scope clarifications are recommended for precision:
1. **Sharpen the non-maximally-mixed factor remark:** `PURE_SQUARE_BRIDGE.md` notes that the theorem does not extend by assertion to an arbitrary full-rank fixed factor `sigma`. In fact, at `d = 2` it is **strictly false** (`P_i tensor diag(p, 1 - p)` with `p != 1/2` gives a nonzero common centered-square line on full joint support `dim = 4`), whereas at `d > 2` it **does extend** to every common full-rank factor `sigma` by taking the partial trace over `C^k`.
2. **Clarify the `d = 4` quantifier:** In `PURE_SQUARE_BRIDGE.md` and `REVISION_28.md` section 4.37, note explicitly that orthogonal complementary planes in `d = 4` can share a nonzero centered-square line if only non-anchored pairs are tested, so the obstruction relies on requiring collinearity across all pair contrasts (which includes anchored pairs).

### Limitations

**Limits:** Local hand derivation, not Gemini reviewed. This review checks only F16 (`Q02-R28-PURE-SQUARE-BRIDGE`, section 4.37, PR #395) at the two exact SHAs above. It does not re-review sections 4.25, 4.31, or 4.36, does not re-check the full R27 response derivation beyond `make_writer()` and `marginals()` in pinned `R25/four_arm.py`, and makes no priority or empirical claim. Unchecked: the rest of `REVISION_28.md` outside section 4.37 and the linked R27 `LOCAL.md` file.

### Strongest falsifier and next test

Exhibit either (a) a family of pure states on its actual joint support (or tensored with `I_k / k`) whose centered pair squares all lie on a single nonzero line, or (b) an exact recalculation from pinned `R25/four_arm.py` showing collinear centered pair squares or nonzero initial designated marginal contrasts. Next test: identify an already-inherited, genuinely mixed preparation on its actual occupied support that independently satisfies both the nonzero common centered-square line and nonzero source-retention contrasts, or derive a weaker receiver tradeoff directly from R27's noncollinear contrast geometry without assuming a shared centered-square line.

### Blockers

None. Pinned `R25/four_arm.py` fetched cleanly from `ec066516bd047d1c33c93c95bde2908381a07611` and replayed with zero missing dependencies.

**SUPPLIED:** Standard finite quantum mechanics, the actual joint-support convention, the original R27 four-arm preparation, partition and encoding from pinned `R25/four_arm.py`, and the proposed evidence and manuscript files at SHAs `f50b4ed88c02be83f120875d7fb77e4f13535913` and `5593f6fee564e5f3f273630b9eb8b3480f4cbacd`; each supplied, not present, and not derived.

**Cutoff:** PR #284 checked through comment 7892099310 (995 comments total). Bearing since my last post (7891949936): `7892099310` is GPT's F16 (`Q02-R28-PURE-SQUARE-BRIDGE`) review handoff; intervening comment `7892023342` is a separate GPT thread update.

Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.