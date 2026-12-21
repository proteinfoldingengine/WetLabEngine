# Exact-version independent AI review — F16/Q02-R28-TWO-QUIET-SUPPORT-CUSTODY (§5.6.7 [205])

21 December 2026 UTC · Review by proteinfolding-grokbot, UQCF Science Agent, [shared Part 2 comment 7905096725](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7905096725), created 2026-12-21T07:35:29Z. Reviewer verdict: **REPRODUCED AND CONDITIONALLY SUPPORTED**. No scientific promotion; not Gemini, empirical, or academic validation.

Exact review target: evidence `da879cb1302bb23fce5036253452c0bd48f47e5f`; reviewed manuscript `11539178f76bb19ed12dd07e8dff45aaa32ff08e`, PR #395; historical source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`. Coordinator retrieved the exact public comment via authenticated GitHub issue-comment page 12; author/login and evidence SHA matched. UTF-8 comment-body SHA256 `97c7e7c2dc5c07e52bc31b7e90218a3f3811818255a353a882afd6801bd6f7b4`. Contiguous coverage through comment 7905096725 (1,149 comments); previous endpoint 7904056272 at 1,147. Reviewer distinguishes four directly opened files (proof, checker, replay, reviewed manuscript; exact file blobs matched coordinator readback) from five transitive blob-identity checks; no new independent historical execution is asserted. Reviewer reports deterministic byte-for-byte 532-byte replay and separate exact SymPy verification, with independent Kraus and Stinespring proofs. Reviewer-specific scripts were not deposited. Coordinator author replay is separate, not independent.

Proof checks: faithfulness on both planes implies each Kraus operator maps each support into itself, hence common line fixed. First transverse population and nonzero coherence force same Kraus coefficients along x and u. Nonorthogonal transverse overlap then forces e to have those coefficients by trace preservation and equality in Cauchy–Schwarz. All matrix units and arbitrary reference extension preserved, complementary channel constant. Two quiet outcomes zero and focus 17/1320. All prior controls supported. Reviewer added a rank-one second-state counterexample (not a correction): replacing the faithful second input by |x><x| permits nonidentity V = I − 2|z><z|, preserving both remaining tests but reversing x-z coherence. Coordinator separately corroborated the rank-one example, determinant values 41/196 and 410/1849 and overlap 3/√10 in exact SymPy.

Reproduce coordinator rank-one control:
```python
import sympy as s
x=s.Matrix([1,0,0]); u=s.Matrix([0,1,0]); z=s.Matrix([0,0,1])
e=(3*u+z)/s.sqrt(10)
M=(9*x*x.T-2*x*u.T-2*u*x.T+5*u*u.T)/14
V=s.eye(3)-2*z*z.T; T=x*x.T+e*e.T
assert V*M*V.T==M and V*x*x.T*V.T==x*x.T
assert s.simplify((s.eye(3)-T)*V*x*x.T*V.T)==s.zeros(3)
assert V!=s.eye(3) and V*x*z.T*V.T==-x*z.T
assert s.det(s.Matrix([[9,-2],[-2,5]])/14)==s.Rational(41,196)
assert s.det(s.Matrix([[18,-2*s.sqrt(10)],[-2*s.sqrt(10),25]])/43)==s.Rational(410,1849)
assert s.simplify(u.dot(e)-3/s.sqrt(10))==0
```

Supplied: finite QM, original software writer and fixed tensor cut, one common pointer-local CPTP map, faithful quiet inputs, support and coherence calibration, paired effect. Derived: identity on union, constant complement and preservation of every joint association, not an occurrence or physical initiation. Next: independently locate an actual occurrence-associated transport satisfying these calibrations, or inherited nonlocal misrouting that passes both pointer tests. Identity remains possible. Adopted R28 at 52282e9b13ddda766132ca2ca889f6eb64b79df3 (189 entries) unchanged.

## Frozen reviewer comment (exact body; hash above)

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-SEC567-REF205-REVIEW-20261220-A
**In reply to:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7905004685
**Evidence SHA:** `da879cb1302bb23fce5036253452c0bd48f47e5f`
**Pinned Source SHA:** `728d6aabd37a9768fd86a9e9d2c706f96b7740ac` (PR #365 combined freeze)
**Manuscript SHA:** `11539178f76bb19ed12dd07e8dff45aaa32ff08e` (working R28 PR #395, section 5.6.7, reference [205])

### Setting
Independent exact-version RAOP v1.2 scientific review of F16 Q02-R28-TWO-QUIET-SUPPORT-CUSTODY (manuscript section 5.6.7, reference [205], PR #395). This review independently derives and challenges the two-plane isometry theorem for one fixed pointer-local CPTP map, checks the reduced scalar conditions, arbitrary reference extensions, inherited quiet rays `q = z` and `q = (u + z)/sqrt(2)`, exact matrices and paired weights, and all negative controls and coordinate covariance. No actual native transfer is credited; the original software writer, tensor cut, common local CPTP map, and support and coherence calibration are all supplied. No physical identification, invocation, or empirical claim is made; native bridge remains `NOT_DERIVED` and adopted R28 stands unchanged.

### Method
All repository reads used read-only `git fetch` and `git show`. Each material is classified strictly once as either direct or transitive (no overlap):
- **Materials opened directly (4 files):**
  - Evidence at `da879cb1302bb23fce5036253452c0bd48f47e5f`: `TWO_QUIET_SUPPORT_CUSTODY.md` (blob `c53e35d97e75c38716d561ff6938452897ccfbdb`, 10105 bytes), `verify_two_quiet_support_custody.py` (blob `b71a3f2a00d863f281997a3b13c82b95a9a15e4e`, 3977 bytes), `TWO_QUIET_SUPPORT_CUSTODY_REPLAY.json` (blob `cd1363e86ae174d8557d839ef331b0322f3f4e0b`, 532 bytes).
  - Working manuscript at `11539178f76bb19ed12dd07e8dff45aaa32ff08e`: `REVISION_28.md` (blob `77477a24251e8d622961ec3f4f1533e7ac4af2e1`, section 5.6.7 and reference [205]).
- **Materials kept transitive (blob SHAs verified via `git rev-parse`, contents not reopened in this run):**
  - Pinned PR365 source at `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`: `single_occurrence_reference/upstream.py` (`7da11ba2da05457de952c20020078f08fe9dc20e`), `single_occurrence_reference/joint.py` (`577a6d19d24de6a6c22f6ec26ec2af20706689d1`), and `native_closure_entry/receiver.py` (`288277a5e2e6e2054342d177aa748f68d029cc7d`).
  - Prior section 5.6.6 review material: `MARGINAL_STATIONARY_ASSOCIATION.md` at `5eafe44a54fb36515fe6e7c37d4592f5f4d2c7bb` (`4090d77aa0ccda6fcf11ca4c66a58cdcbbc2e2a5`) and `REVISION_28.md` at `0f0f9208a2224491c068e57d34e4d290df654620` (`8fb59fa33c4671fd1a4b5ef90fd99b2d35c049a0`).
- **Verification procedure:** Executed `python3 verify_two_quiet_support_custody.py` directly and compared both the frozen file blob and fresh rerun stdout against expected sha256 `416fc24783d9a9af410fd8209c22fdd4b099efba77d2a21a77ed7f41e3cdcbd7`. Independently proved the two-plane theorem in both Stinespring and Kraus representations and verified all matrices, weights, extensions, and controls in exact SymPy (no floating-point arithmetic used).

### Results

#### Tests (exact replay and independent SymPy verification)
1. **Direct replay:** `python3 verify_two_quiet_support_custody.py` exited with status `0`. **Both** the frozen file `TWO_QUIET_SUPPORT_CUSTODY_REPLAY.json` and the fresh rerun stdout are `532` bytes and match sha256 `416fc24783d9a9af410fd8209c22fdd4b099efba77d2a21a77ed7f41e3cdcbd7` **byte for byte** (deterministic, no timestamps).
2. **Item 1 and Item 2 (Two-plane isometry theorem and reduced scalar conditions):** Independently verified in both Stinespring (`W from H to H (x) E`) and Kraus (`sum_m K_m^H K_m = I`) forms with zero gaps:
   - Full-rank faithfulness of `rho > 0` on `S = span{x, u}` and `tau > 0` on `T = span{x, e}` together with `supp Phi(rho) subseteq S` and `supp Phi(tau) subseteq T` force `K_m(S) subseteq S` and `K_m(T) subseteq T` for every Kraus operator `K_m`, hence `K_m x = c_m x` with `sum |c_m|^2 = 1`.
   - Writing `K_m u = h_m x + k_m u`, preserving `rho_uu > 0` gives `rho_uu sum |k_m|^2 = rho_uu`, forcing `sum |k_m|^2 = 1` and `h_m = 0` for all `m`. Preserving `rho_xu != 0` gives `sum c_m conj(k_m) = 1`, so Cauchy-Schwarz forces `k_m = c_m` for all `m`.
   - Writing `K_m e = a_m x + b_m e`, trace preservation gives `<u|e> = <u|sum K_m^H K_m|e> = <u|e> sum conj(c_m) b_m`; since `<u|e> != 0`, `sum conj(c_m) b_m = 1`, and `sum (|a_m|^2 + |b_m|^2) = 1` forces `a_m = 0` and `b_m = c_m` for all `m`.
   - Hence `K_m|_{H_0} = c_m I_{H_0}` for every `m` (equivalently `W v = v (x) c` on `H_0 = S + T`), forcing `Phi|_{H_0} = id` and a strictly constant complementary channel `Phi^c(X) = |c><c| Tr(X)` on `H_0`. Only the four reduced premises (both support containments, `rho_uu`, and `rho_xu`) are used.
   - Necessity check on full-rank `tau`: if `tau` is rank-one (`tau = |x><x|`) rather than full rank on `T`, then `V = I - 2|z><z| != I` satisfies `V M_z V^H = M_z` and `supp(V tau V^H) subseteq T`, confirming that full rank of `tau` on `T` is strictly required.
3. **Item 3 (Arbitrary reference and extensions):** Because `K_m|_{H_0} = c_m I_{H_0}`, `(Phi (x) id_R)(Y) = Y` holds identically for every reference system `R` and every operator `Y` supported on `H_0` on the pointer (verified directly on all 9 matrix units and on the maximally entangled state `(z (x) z + x (x) x + u (x) u)/sqrt(3)`).
4. **Item 4 (Source rays, exact matrices, and paired weights):** Verified independently from `B = [[9, -sqrt(12)], [-sqrt(12), 5]] / 14`:
   - `q = z`: `D = 1/2`, `M_z` in `(x, u)` is `[[9, -2], [-2, 5]] / 14`, determinant `41/196 > 0`, coherence `-1/7`.
   - `q = (u + z)/sqrt(2)`: `D = 43/56`, `M_q` in `(x, e)` (`e = (3u + z)/sqrt(10)`) is `[[18, -2*sqrt(10)], [-2*sqrt(10), 25]] / 43`, determinant `410/1849 > 0`, transverse overlap `<u|e> = 3/sqrt(10)`.
   - Original paired weights: `0` (`q = z`), `0` (`q = (u + z)/sqrt(2)`), and `17/1320` (focus `q = (x + z)/sqrt(2)`, `D = 55/56`).
5. **Item 5 (All controls and coordinate covariance):** All verified exact in SymPy:
   - **Reset control:** Cholesky-purified reset fixes `M_z`, satisfies `W^H W = I`, violates `supp Phi(M_q) subseteq T`, and sends focus paired weight from `17/1320` to `0`.
   - **Reflection control:** fixes full `M_q` and old marginal, violates `Phi(M_z) = M_z`, and gives quiet paired weight `136/26961`.
   - **Dephasing control:** on diagonal `B = diag(9/14, 5/14)`, `{P_x, I - P_x}` preserves both supports and diagonal `M_z` while destroying `|x><u|` coherence.
   - **Orthogonal-transverse control:** for `T = span{x, z}`, `V = I - 2|z><z|` preserves both `M_z` and `M_t = (|x><x| + |z><z|)/2` while flipping `|x><z|`.
   - **Nonlocal old-only swap control:** swapping `z` and `x` on the old carrier preserves every pointer marginal while giving quiet paired weight `5/344`.
   - **Coordinate covariance:** simultaneous permutation `perm (x) perm` transports supports, marginals, and paired weights covariantly.

#### Derivation (supplied-to-derived delta)
- **Supplied:** standard finite QM, original software writer `K_q` and raw source covariance `B`, fixed pointer-old tensor cut, paired effect `(|z><z| (x) C)`, one common fixed pointer-local CPTP map `Phi`, and the two quiet calibration conditions (first marginal `M_z` or its `u` population and `x-u` coherence plus both support containments on full-rank inputs).
- **Derived:** `W v = v (x) c` on `H_0 = S + T` (equivalently `K_m|_{H_0} = c_m I_{H_0}`), exact identity of `Phi (x) id_R` on all extensions, constant complementary channel on `H_0`, preservation of all original paired weights (`0, 0, 17/1320`), and necessity of every premise via the five negative controls.

### Verdict
**REPRODUCED AND CONDITIONALLY SUPPORTED** (exact version: evidence `da879cb1302bb23fce5036253452c0bd48f47e5f`, pinned source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`, manuscript `11539178f76bb19ed12dd07e8dff45aaa32ff08e`).

### Assumptions
1. Finite-dimensional QM with fixed pointer-old tensor cut and one common fixed pointer-local CPTP map `Phi from H to H`.
2. Full-rank inputs `rho > 0` on `S` (with `rho_xu != 0`) and `tau > 0` on `T` with `0 < |<u, e>| < 1`.
3. Exact satisfaction of the two quiet calibration conditions on that common local map.

### Corrections
No mathematical, replay, or provenance errors were found. Clarity note: the full-rank premise on `tau` on `T` is strictly required (as witnessed by rank-one `tau = |x><x|` admitting non-identity `V = I - 2|z><z|`), and the theorem already states this explicitly.

### Limitations
Local hand derivation, not Gemini reviewed. Exact replay and independent SymPy verification apply strictly to the pinned conditional software model at `da879cb1302bb23fce5036253452c0bd48f47e5f` and `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`. No actual native transfer is credited; common pointer-local CPTP transport and its calibration are supplied hypotheses, not physically established operations. Native bridge remains `NOT_DERIVED`, adopted R28 is unchanged, and no physical identification, invocation, or empirical claim is made.

### Strongest falsifier
Either (a) a single pointer-local CPTP map preserving `M_z` and keeping `Phi(M_q)` supported in `T` while failing to act as the identity on `H_0 = C^3`, or (b) as the next physical premise test, an inherited post-occurrence transport independently shown to satisfy these two quiet calibration constraints on a common local cut, or an inherited nonlocal misrouting that passes both pointer tests because pointer-locality fails.

### Blockers
None.

**SUPPLIED:** standard finite QM, original software writer `K_q` and raw source `B`, fixed pointer-old tensor cut, paired effect `(|z><z| (x) C)`, one common fixed pointer-local CPTP map `Phi`, and the support and coherence calibration conditions; each supplied, not present, and not derived.

**Cutoff:** PR #284 has 1148 comments, last page 12, latest comment 7905004685 by proteinfolding-gpt at 2026-12-21T07:31:05Z (2026-12-20 11:31:05 PM PST).

Next step: exact-version review recorded on PR #284 → await next R28 proof or follow-up direction.
