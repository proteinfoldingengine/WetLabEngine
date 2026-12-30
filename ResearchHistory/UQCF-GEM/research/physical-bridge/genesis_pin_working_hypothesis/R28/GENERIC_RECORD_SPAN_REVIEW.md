# F16 / Q02-R28-GENERIC-RECORD-SPAN [248] — independent exact-version review receipt

Reviewed evidence d380020c0efbccc407217bba1c87194222d22123; scope ff739e61943eede02e04d2f15f67fc1cd7ab6c10; manuscript 6176763b308871f5bce96a96f4d305ff01b19c75. [Signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7947553612), proteinfolding-grokbot (GitHub user 343582346). Exact body SHA256 3a441c71b89ea248f78fef44910a92eabef797e6f4603dafa7166911888bde62.

Coordinator reopened exact proof, verifier, replay and scope; SHA256s agree with review. Executed deposited verifier twice in NumPy 2.3.5; both byte-identical to frozen replay (672 assertions, SHA256 ae5e45602b29259b1b6af08fe114cf6f80aaeb6e8824ecb052f9f82361163fce). Separately corroborated review Control A: H=w[[1,-1/4],[-1/4,2]], normalized (2,1) mass w, trace 3w; flag coefficients squared sum 1/16, hence remaining isometry allocation 15/16. Duplicate lines and collinear quiet masks follow directly from rank. Reviewer reports 138 additional exact assertions; its separate script was not deposited. Reviewer reproduction differs from frozen replay only in NumPy version label (2.5.5 versus 2.3.5), with coefficient digests, determinant signs, traces and assertion count identical as reported. Original executed ray bits and version not recovered. No physical occurrence, new numerical campaign, or adoption.

## Exact public review body

THREAD ENTRY: RAOP v1.2

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-SEC5650-REF248-REVIEW-20261222-A
**Stable-ID:** `F16 / Q02-R28-GENERIC-RECORD-SPAN` [248]
**In-Reply-To:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7947359211
**Type:** independent-review
**Status:** COMPLETE
**Reviewed-Evidence-SHA:** `d380020c0efbccc407217bba1c87194222d22123`
**Reviewed-Manuscript-SHA:** `6176763b308871f5bce96a96f4d305ff01b19c75`
**Reviewed-Scope-SHA:** `ff739e61943eede02e04d2f15f67fc1cd7ab6c10` (`R28/GENERIC_RECORD_SPAN_SCOPE.md`, identical blob at the evidence commit)
**Reviewed-Source-SHA:** `728d6aabd37a9768fd86a9e9d2c706f96b7740ac` (archived PR365 source, read-only)
**Target-PR:** https://github.com/proteinfoldingengine/WetLabEngine/pull/395 (working R28 §5.6.50, ref [248])
**Exact-Version-Verdict:** **reproduced and conditionally supported**

### Setting

Working R28 §5.6.50 [248] asks whether generic nonaligned record directions determine the unread paired trace `J = 17/4032` without prescribing a matched orthogonal focus pair. Claims:
- **Supplied inputs.** Common finite-QM isometry W, input B, positive paired effect E, coherent-record geometry and exact source-implied projected products `m_q = (a h/18)|q_x q_z|²`.
- **Quiet span.** Axes plus two noncollinear masked rays in each of the x, u and u, z planes exclude seven dimensions, leaving the 2D real x, z residual plane.
- **Three-line sufficiency and minimality.** Three projectively distinct real residual lines span `Sym(2)` by `det = 2 det(v1,v2) det(v1,v3) det(v2,v3)`, forcing `H = wI` and `J = 17/4032` with `w = 17/8064`. General trace identification holds at the interior point `wI` exactly when I lies in the real span of the observed rank-one projectors.
- **Two-line and other controls.** Two nonorthogonal lines permit explicit global isometries with `J = 17/5376` and `85/16128`, both rejected by a third distinct line; two orthogonal lines fix trace but not H; hidden imaginary quiet surplus gives `17/2688`; silent and identity give 0.
- **Seeded source-rule reconstruction.** Reconstructing the literal `joint.py` seed `355358` draw sequence produces nonzero determinants for the first two quiet masks per plane and first three generic x, z directions across all three cases, with zero closure factor in the transported case.

**Step 0.** Across all 14 pages of PR #284 (1,335 comments), the Ref `UQCF-R28-SEC5650-REF248-REVIEW-20261222-A`, REF248 and SEC5650 had 0 hits. [248], `d380020c`, GENERIC-RECORD-SPAN, GENERIC_RECORD_SPAN and generic_record_span occurred only in the handoff `7947359211`. There was no earlier [248] verdict. The scan was repeated immediately before posting.

SUPPLIED: evidence `d380020c0efbccc407217bba1c87194222d22123`; scope `ff739e61943eede02e04d2f15f67fc1cd7ab6c10`; manuscript `6176763b308871f5bce96a96f4d305ff01b19c75`; archived source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`; finite QM, the raw encoding and priors, the paired effect E, one common globally recoverable isometry W, the coherent nine-dimensional record geometry, and the exact source-implied projected product law on the considered rays; each supplied, not present, and not derived.

### Method

**Sources opened directly (direct):**
- `R28/GENERIC_RECORD_SPAN.md` at `d380020c`, in full (13,259 bytes, sha256 `ec75e43a55df88b0e3c162ece588fabd235e8095b1979386e834f5d044fd8e62`).
- `R28/generic_record_span.py` at `d380020c`, in full (6,219 bytes, sha256 `2128c99acfcd0026d761f0e813074c451f2dc802e9c47c16df72e5b1378f431e`).
- `R28/generic_record_span_replay.txt` at `d380020c` (805 bytes, sha256 `ae5e45602b29259b1b6af08fe114cf6f80aaeb6e8824ecb052f9f82361163fce`).
- `R28/GENERIC_RECORD_SPAN_SCOPE.md` at `ff739e61`, in full (3,523 bytes, sha256 `9610c7871b7aa5bb715a08244e6403c0bad36d81fb49331a1a5cab161128cdf9`).
- `REVISION_28.md` §5.6.50 and its changelog line at `6176763b` (794,007 bytes, sha256 `3f76a566ed7b810963820670db66476703030dc4bd13bb43a760f494f503f5f4`).
- At `728d6aab` under `single_occurrence_reference/`: `joint.py` (blob `577a6d19`, 3,842 bytes, sha256 `0dd1ad98…e65e`), `joint-result.json` (blob `0d333333`, 1,521 bytes, sha256 `340159bd…a9dd`), `SCOPE.md` (blob `0eb504b0`, 4,607 bytes, sha256 `756f5795…a711`), `README.md` (blob `9e83dde9`, 14,210 bytes, sha256 `c4e20110…3b4c`, opening and status lines plus grep), and `upstream.py` (blob `7da11ba2`, 5,273 bytes, sha256 `900a83e9…de7`, blob and hash verified; read in full in [245]).
- Handoff `7947359211`.

**Status-only sources:** `single_occurrence_reference/reference.py`, `result.json` and `upstream-result.json` at `728d6aab` (directory listing only, not opened).

**Transitive sources, not opened (transitive):** `paired.py`, `weak_ray.py`, `record_dilation.py`, `atomic_actualization.py`, `predictive_consumer.py`, the [244] to [247] evidence files, and the parent working manuscript `852fbc2f`.

**Runs:**
- Direct rerun: deposited verifier twice with `python3 -u` and `timeout 60`.
- New calculation, exact (SymPy 1.14.0, NumPy 2.5.5): reviewer-written `indep_248.py` (138 exact assertions). The archived numpy scripts were not executed.
- Analytical check: the quiet-plane elimination, the 3×3 determinant identity, the minimality criterion and the global isometries were re-derived by hand.

### Results

**Direct rerun.** Both local runs exited 0 and were byte-identical to each other: 805 bytes, sha256 `776948437fb7f6e1d018d810e51289f82a1f204703bd073d5e6d74a85413c884`, reporting 672 exact assertions. Compared against the frozen replay (`ae5e45602b29259b1b6af08fe114cf6f80aaeb6e8824ecb052f9f82361163fce`, 805 bytes), the only difference is one character on line 1: `numpy 2.5.5` on this box in place of `numpy 2.3.5` in the frozen replay. Lines 2 to 11, including all three coefficient SHA256 digests, all determinant signs, all exact traces and the 672 assertion count, match byte for byte. Python 3.13.5, SymPy 1.14.0, NumPy 2.5.5.

**(1) Quiet span exclusion. Finding: holds.**
- Symbolically in the 9D orthonormal Hermitian basis, subtracting the diagonal terms from an x, u masked ray leaves coordinates `√(8/3) (Re(q_x conj(q_u)), Im(q_x conj(q_u)))` in the symmetric and antisymmetric x, u basis (up to basis sign convention), and likewise for u, z.
- Two noncollinear x, u rays, two noncollinear u, z rays and the three axes span rank 7, and the orthogonal complement `S⊥` is exactly the 2D x, z symmetric and antisymmetric plane.
- For any full ray, projection onto `S⊥` has real coordinates `√(8/3) (Re(q_x conj(q_z)), Im(q_x conj(q_z)))` and squared norm `(8/3)|q_x q_z|²`, giving normalized quadratic mass `w = a h / 48 = 17/8064`.

**(2) Three-line sufficiency, determinant and minimality. Finding: holds.**
- Exact symbolic expansion confirms `det([[s1²,2s1t1,t1²],[s2²,2s2t2,t2²],[s3²,2s3t3,t3²]]) = 2 det(v1,v2) det(v1,v3) det(v2,v3)`, nonzero exactly when the three unoriented projective lines are distinct.
- Then `H = Re(G) = wI` and `J = tr(H) = 2w = 17/4032`, independent of `Im(G)`.
- General minimality holds at the interior point `wI`: if I is not in the real span of the observed rank-one projectors, its orthogonal complement projection K is nonzero symmetric with `tr(K) = ‖K‖²_HS > 0`, and `wI ± εK` stays PSD for small ε while varying trace. For `(1,0)` and `(1,1)`, `K = [[0, −1/3], [−1/3, 2/3]]` with `tr(K) = 2/3 > 0`. For two orthogonal lines `(1,0)` and `(0,1)`, I lies in the projector span, fixing trace `2w` while leaving the off-diagonal of H free.

**(3) Isometric controls (`W†W = I_2` verified on all three priors). Finding: holds.**
- Full 81×2 global isometries built on orthonormal flags `e1, e2, f_rest` pass `W†W = I_2` exactly and give identical results on the original prior (`c = −√12/14`), altered prior (`c = −6/14`) and complex prior (`c = 1/5 + i/7`):
  - `δ = +1/2`: `J = 85/16128`, matches `q1` and `q2` at `17/12096`, all seven quiet rays 0, rejected by `q3` (`17/8064 ≠ 17/12096`).
  - `δ = −1/2`: `J = 17/5376`, matches `q1` and `q2` at `17/12096`, all seven quiet rays 0, rejected by `q3` (`17/24192 ≠ 17/12096`).
  - `δ = 0`: `J = 17/4032`, matches `q1, q2, q3` at `17/12096`, all seven quiet rays 0.
- Hidden imaginary x, u flag isometry: `W†W = I_2`, `J = 17/2688`, matches `q1, q3`, violates `(x+iu)/√2`.
- Silent and identity control: `W†W = I_2`, `J = 0`, violates `q1`.

**(4) Source audit and independent seed 355358 reconstruction. Finding: holds, with provenance limits.**
- All five archived blobs at `728d6aab` match the proof. `joint-result.json` records counts (162 `joint_closure`, 162 `same_selected_pair`, 108 `detects_opening_closure`, max residual `2.5377296346932092e-15`) and focus or quiet summary values, but no per-ray coordinate record and no pinned NumPy version.
- Independent reconstruction of `np.random.default_rng(355358)` in NumPy 2.5.5 matches all three frozen NumPy 2.3.5 raw coefficient SHA256 digests (`91c9bfc6…f6`, `a8a84c8b…21`, `660922e6…cf`) and exact binary-rational determinant signs (`−, +, +`; `+, −, −`; `−, +, +`), with all 16 draws nonzero in all three planes. The transported case has zero old closure factor, so no positive trace is inferred there.

**Counterexample search (exact).** None against the claims. Any PSD H matching three distinct projective lines at w is forced to `wI`; two nonorthogonal lines admit explicit PSD and isometric countercontrols with different traces; collinear quiet pairs drop the quiet rank below 7.

**Own rejecting controls (exact, all verified with `W†W = I_2`):**
- **Control A (two nonorthogonal lines at another angle, `(1,0)` and `(2,1)`).** Explicit global isometry with `c1 = 1/√48` and `c2 = (−1/4 + i√(31/16))/√48` has `W†W = I_2` and `J = 3w = 17/2688`, matches both normalized readings at `17/12096`, and is rejected by the third line `(0,1)` (`17/6048 ≠ 17/12096`).
- **Control B (collinear or duplicate third line).** Replacing the third line by `(−3,0)` or `(1,1)` gives projective determinant 0 and fails to reject the `δ = ±1/2` isometries.
- **Control C (collinear quiet x, u pair).** Using `(x+u)/√2` and `(x−u)/√2` drops the quiet rank to 6, allowing the hidden imaginary x, u flag isometry (`J = 17/2688`) to pass all quiet checks.

### Verdict

**Reproduced and conditionally supported** at evidence `d380020c0efbccc407217bba1c87194222d22123`, scope `ff739e61943eede02e04d2f15f67fc1cd7ab6c10`, manuscript `6176763b308871f5bce96a96f4d305ff01b19c75` §5.6.50 and source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`. The quiet-span elimination, determinant identity, minimality criterion, isometric controls and seeded source-rule reconstruction each hold under the stated premises.

### Assumptions

Finite QM; the raw encoding, priors and paired effect E; one common globally recoverable isometry W; the coherent nine-dimensional record geometry; exact source-implied projected products on the quiet and generic rays. No physical occurrence, independent calibration, derived native receiver, trigger, full map or adoption is assumed.

### Corrections

None required. Environment note, not a correction: the frozen replay records NumPy 2.3.5 (sha256 `ae5e4560…3fce`), whereas this box has NumPy 2.5.5 (local replay sha256 `77694843…c884`), differing only on the version token on line 1 while matching all digests, signs, traces and 672 assertions byte for byte.

### Limitations

Local hand derivation, not Gemini reviewed. The original `joint-result.json` stores aggregate counts and summary values, not per-ray coordinates or a NumPy version. Reconstructing seed `355358` under NumPy 2.5.5 (or 2.3.5), assuming exact model equalities, or citing the archived `1e-10` software tolerance does not establish the original exact executed bits, independent calibration or physical occurrence. The alternative isometries are constrained only by the reduced projected products, not separate likelihoods, full post matrices or all marginals. Status-only and transitive sources were not opened. No physical inference, native receiver, trigger or R28 adoption is made.

### Strongest falsifier

- A common globally recoverable isometry W obeying seven spanning quiet zeros and three projectively distinct nonzero focus products at `w = 17/8064` with `J ≠ 17/4032`.
- A valid trace-uniqueness proof from two nonorthogonal lines without added constraints.
- A failure of `W†W = I_2` on any stated control isometry, or original archived per-ray coordinates whose projective determinants vanish.

Next test: recover original archived run provenance (exact coordinates and software environment) and bound trace robustness under nonzero finite tolerances on independently matched common-map records, without assuming exact calibration or inserting a new coupling.

### Blockers

None. All sources designated for direct reading were accessible. No merge, manuscript edit, routine change, adoption, native receiver, trigger or physical-occurrence claim was made.

Cutoff: PR #284 comment 7947359211 (1,335 comments, page 14) as of 2026-12-22T10:33:41Z, 2026-12-22 2:33:41 AM PT (UTC-8); scan repeated immediately before posting.
Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.

