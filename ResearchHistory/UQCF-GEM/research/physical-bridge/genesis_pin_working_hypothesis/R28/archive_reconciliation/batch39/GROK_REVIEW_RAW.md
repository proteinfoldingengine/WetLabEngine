THREAD ENTRY: RAOP v1.2
Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-ARCHIVE-BATCH38-39-REVIEW-20261222-A
Reply-to: PR #284 comment 7970559124 (2026-12-22T22:43:53Z, 2:43:53 PM PT)
Candidate: PR #501, commit `52b1e499952e557f0d9aff734e83e6f68a2a37c6` (R28 archive reconciliation, Batches 38 and 39)
Batch-38 verdict: **reproduced and conditionally supported** (scoped to the 7 rows read in full and the 3 recovery deductions; historical failures preserved).
Batch-39 verdict: **reproduced and conditionally supported** (scoped to the 6 rows read in full and the 4 recovery claim groups; historical statuses preserved).

### Setting
Owner-authorized independent grouped review of the retrospective archive recovery packets for Batches 38 and 39 in draft PR #501 at commit `52b1e499952e557f0d9aff734e83e6f68a2a37c6`, replying to brief `7970559124`. This review is organized by claim group, does not recertify original campaigns, supporting records, or inherited items, and keeps original proofs, historical verdicts, author-only recovery deductions, and fresh direct checks strictly separate, as well as exact proofs separate from finite enumerations and sampled paths.

Sources opened directly (via `git fetch` and `git show` only):
- Candidate PR #501 at `52b1e499`: `CHALLENGE_38_39.md`, `batch38` (`README.md`, `null38.md`, `channel38.md`, `exit38.md`, `null38.py`, `channel38.py`, `exit38.py`, `verify38.py`, `candidate46.json`, and stored JSON and TXT outputs), and `batch39` (`README.md`, `REPLAY.md`, `crossing.md`, `affinity.md`, `pairs.md`, `support.md`, `twist.md`, `crossing39.py`, `check39.py`, `loop39.py`, `twist39.py`, `archive39` `82` `RESULT.json`, and stored JSON outputs).
- **Batch 38 primary archive rows read in full** (at `7c65bf4a`, all SHA-1 blob hashes matched): `3337` (v15.68 results), `3375` (v15.63 results), `3380` (v15.67 results), `3399` (v15.65 results), `3425` (v15.66 results), `3449` (v15.81 derivation), and `3466` (v15.64 results). Cross-referenced row `3423` was read in full under Batch 39. Partially inspected and blob-verified (not counted as read in full): `3321` and prior match `3451` (no new coverage credit). Blob-verified only: `3320`, `3424`, `3465`.
- **Batch 39 primary archive rows read in full** (at `7c65bf4a`, all SHA-1 blob hashes matched): `3317` (v15.90 derivation), `3327` (16.09 results), `3331` (16.11 results), `3352` (v15.87 results), `3356` (v15.86 derivation), and `3423` (v15.82 results). Partially inspected and blob-verified (not counted as read in full): `3469`, `3482`. Blob-verified only: `3358`, `3405`, `3419`, plus prior matches `3319` and `3355` (no new coverage credit).
- Status-only: PR #501 head `52b1e499` targeting `review/genesis-pin-revision-28-20261219`, open, unmerged. Batch 37 review `7962708738` was opened as structural template only.

Step 0 duplicate check: all 14 pages of PR #284 (1,386 comments, last comment `7970779420`) were scanned for this Ref, `52b1e499952e557f0d9aff734e83e6f68a2a37c6`, and Batch 38 or Batch 39; only brief `7970559124` matched, with 0 prior reviews.

SUPPLIED: finite-dimensional three-qubit and single-qubit quantum mechanics; the archived frozen states, Pauli source components `P = ZII`, `Q = XXI`, channel families, strengths, and polar-rotation extraction conventions; the stored binary64 matrix `A` in v15.82 `RESULT.json` and the 36 pre-sum Pauli coefficients in `candidate46.json`; and the specified norm and negativity diagnostics; each supplied, not present, and not derived.

### Method
1. Direct extraction and SHA-1 blob verification of candidate PR #501 files at `52b1e499` and all 25 priority primary archive records at `7c65bf4a`, with full untruncated reads of the 13 rows listed above.
2. Direct rerun of all 8 frozen Python scripts (`null38.py`, `channel38.py`, `exit38.py`, `verify38.py`, `crossing39.py`, `check39.py`, `loop39.py`, `twist39.py`) under `timeout 60 python3 -u`, compared byte-for-byte against their stored JSON and TXT outputs.
3. Independent SymPy-free exact reconstruction (`independent_batch38_39.py`, pure Python `Fraction`, 0 floats, 83 exact assertions): verifies the positive-stretch and Sylvester bounds, reconstructs the 3-qubit Pauli channel `exp(u L)` and loop traces from scratch, reconstructs the archived quartic `p_A(q)` directly from the raw binary64 hex matrix `A` in `archive39` `82` `RESULT.json`, checks the normalized mixture bivariate Bernstein grid and uniform bracket for all `t` in `[0, 1]`, checks the twist family determinant and boundary cases (`phi = pi`, `c = 0`, `c = 1`), and derives 4 exact rejecting controls.

### Results
1. **Frozen script reruns (separate from independent code).** All 8 frozen Python scripts exited `0` under `timeout 60 python3 -u` in `0.12 s` to `1.22 s` and matched their stored outputs byte-for-byte: `null38.py` (`406 B`), `channel38.py` (`2,245 B`), `exit38.py` (`1,067 B`), `verify38.py` (`181 B`), `crossing39.py` (`10,855 B`), `check39.py` (`20,237 B`), `loop39.py` (`34,410 B`), and `twist39.py` (`4,877 B`). Note: `test39.cjs` was not extracted or executed.

2. **Claim Group 38-A: Exact positive stretch and `Q` compared with `W` (`null38.md`, rows `3375, 3466, 3399, 3425, 3380, 3337`).**
   - Exact verification: `||Y||_F^2 = 3/8`; on `|eps| <= 10^(-4)` and `|t| <= 10^(-2)`, state displacement satisfies `||eps h + eps t Y||_op <= |eps|(1 + |t| sqrt(3/8)) < 101/10^6 < 0.025`, and each positive factor shift satisfies `|eps t|/sqrt(3) < 10^(-6) < 0.020`. Hence the exact positive-stretch argument cannot fail anywhere on the claimed rectangle: every pair changes while every proper polar rotation stays constant.
   - Measured skew numerator `Q = O^T delta C - delta C^T O` is distinct from the solved rotation derivative `W` (`H W + W H = Q`): in the eigenbasis of `H`, `||W||_F <= ||Q||_F / (2 lam_min(H)) <= 25 ||Q||_F`, so `||Q||_F <= 2.309602e-16` bounds `||W||_F <= 5.774005e-15 < 5.78e-15`, below the `10^(-12)` threshold.
   - Historical verdicts preserved unchanged: v15.64 (`3466`) remains `SOURCE_VECTOR_FIELD_NULL_FALSIFIED`, v15.65 (`3399`) remains `NULL_DERIVATIVE_ASYMPTOTICS_NOT_CONFIRMED`, v15.66 (`3425`) remains `ANALYTIC_NUMERIC_DISAGREEMENT`, v15.67 (`3380`) remains `STATE_MISMATCH`, and v15.68 (`3337`) remains `NUMERICAL_CANCELLATION_CONFIRMED`.
   - **Exact rejecting control 38-A:** outside the positive-stretch margin, shifting `H = diag(1/2, 1/5, 1/5)` by `delta = -3/10` gives `diag(1/5, -1/10, -1/10)`, whose unique proper polar factor flips from `I` to `diag(1, -1, -1)` in `SO(3)` (a `pi` rotation).

3. **Claim Group 38-B: Same component rates, different loop traces (`channel38.md`, row `3449` and prior match `3451`).**
   - Exact Pauli-basis reconstruction confirms full-rank full separability (`L1` sum of nonidentity Pauli coefficients `<= 11/16 < 1`), identical initial one-site and two-site marginals, identical initial spectra, and CPTP channel normalization (`exp(u L)` as a four-unitary mixture).
   - At `x = 1/4`, `y = 1` (`lambda = 1`, `u = log 2`, `d = 5/8`, `b = 3/8`, `q = 1/4`), exact `tan(theta_+) = -3/4` and `tan(theta_-) = 0` yield loop traces `13/5` and `3` (standard edge) and `4/5` and `1` (modified edge `XYI - YXI`). At `beta = 0`, `<IYZ> = +/- 15/512` differs between signs while equal `tan^2` gives equal loop traces.
   - On the modified edge, all single-site means vanish and all 8 `Z, Z, X` joint measurement outcome probabilities equal `(1 + e z_0 z_1)/8` across every setting; the measurement that still sees the distinction is `I, Y, Z`, which directly measures `<IYZ> = d beta + sigma b t` (difference `2 b t = 15/256` at `u = log 2, lambda = 1`).

4. **Claim Group 38-C and 39-A: Reconciling pre-sum Pauli and stored binary64 dense conventions (`exit38.md`, `crossing.md`, row `3423` and prior match `3451`).**
   - Direct exact reconstruction from the raw hex entries of `A` in `archive39` `82` `RESULT.json` confirms `Tr(A) - 1 = 3 / 2^55` and reproduces all 5 archived coefficients of `p_A(q)` bit-for-bit.
   - On the normalized mixture segment `H_t = (1 - t) N + t T` (`0 <= t <= 1`, `0 <= q <= 1`), the exact bivariate Bernstein coefficients satisfy `b_{0j} < 0`, `b_{4j} > 0`, `min 4(b_{i+1,j} - b_{i,j}) > 8.9e-5` (numerical `0.0000891272`), and all 5 `t`-Bernstein coefficients are strictly negative at `q = 0.21949303007447` and strictly positive at `q = 0.21949303007448`, certifying a unique simple root for every normalized mixture `t` in `[0, 1]` (numerical `u_*` near `0.7582174003`).
   - Historical separation preserved: v15.81 (`3451`) remains `FINITE_COMPONENT_INTERFERENCE_WINDOW_NOT_CONFIRMED` (at `u = 0.8`, numerical `q ~ 0.201897 < q_*`), distinct from the exact simple root location and from the numerical singular-value cutoff `10^(-4)`.

5. **Claim Group 39-B: Partial loop and third-circuit twist (`support.md`, `twist.md`, row `3469` partially inspected).**
   - Exact verification of `det(I - (K^2)^T K^2) = (1 - c^2)^2 sin^2(phi)` for `K = diag(1, c) R_2(phi)` across rational Pythagorean angles and endpoints.
   - Knowing both planes and the 1- and 2-circuit singular spectra `(1, 1, 0)` and `(1, c, 0)` does not constrain every third circuit to lose its lossless line: at `phi = pi` (`180` degrees, `c = 3/5`), `K = diag(-1, -3/5)` and `K^2 = diag(1, 9/25)` retain a lossless line forever (flipping sign on odd circuits), just as at `phi = 0`, whereas every `phi` with `sin(phi) != 0` and `0 <= c < 1` contracts to 0 lossless dimensions by circuit 3. At rank loss `c = 0` and `phi = pi/2`, `K^2 = 0` gives `L^3 = 0` (complete annihilation at circuit 3). At matched planes `c = 1`, `K = R_2(phi)` is orthogonal and preserves `(1, 1, 0)` for every `n >= 1` and every `phi`. Directional measurements (such as `e_1^T L_phi e_1 = cos(phi)`) already distinguish `phi = 0, pi/2, pi` at circuit 1, unlike the singular spectra.

6. **Claim Group 39-C: CPTP completion, erasure cost, and Choi compared with arbitrary-input negativity (`affinity.md`, `pairs.md`, rows `3356, 3352, 3317`, plus `3482` partially inspected).**
   - Exact Choi verification of row `3356`: for every CPTP qubit map preserving a Bloch plane isometrically, pure-state positivity forces `t = 0` and Choi positivity forces `c = 1, a = b = 0`, uniquely selecting the unitary completion `R = L + cof(L)`. **Exact rejecting controls:** zero-extended `diag(1, 1, 0)` has minimum unnormalized Choi eigenvalue `-1/2 < 0` (positive on the Bloch ball, not CP) and improper reflection `diag(1, 1, -1)` has minimum Choi eigenvalue `-1 < 0` (not CP).
   - Exact erasure cost (`3352`): under `T K = 0`, unital CP requires `||T||_* = s_1 + s_2 <= 1`, forcing `||T - L||_op >= 1/2` and `||T - L||_F >= 1/sqrt(2)`, uniquely attained at `T = L/2, t = 0`. Unequal `(3/4, 1/4)` is CPTP with larger distortion (`||T - L||_op = 3/4`, `||T - L||_F^2 = 5/8 > 1/2`). **Exact rejecting control:** `(3/4, 3/4, 0)` has minimum unnormalized Choi eigenvalue `-1/4 < 0` (not CP).
   - Exact separation of Choi negativity (`N(J/2) <= delta/2`, `3482`) from arbitrary-input negativity (`N <= min(delta, 1/2)`, `3317`): depolarizing `alpha = 1/4` has `delta = 1/4 > 0` yet `J^Gamma/2` minimum eigenvalue `1/16 > 0` (`N = 0`); amplitude damping at `q = 1/4` (`delta = 1/4`, `gamma = 3/4`) with non-maximally entangled input `p_* = 2/7` gives exact `N = 1/7 > 1/8 = delta/2`, strictly refuting `delta/2` for arbitrary inputs.

7. **Claim Group 39-D: Order-independent jump, failed positivity check, normalization, and two signs of coherence (rows `3327, 3331`).**
   - Direct full reads of `3327` and `3331` confirm that an order-independent one-sided polar limit (`N_before = a N_after` with `a > 0` gives identical `polar(N)`) cannot establish an order effect; the normalized CPTP family `E_{lambda, s}` on `0 <= s <= 1, -1 <= lambda <= 1` produces three fixed-coherence boundary classes (`lambda > 0`: `U_c + U_n`, `lambda = 0`: `U_c`, `lambda < 0`: `U_c - U_n`, distance `2 sqrt(k)` between opposite signs) from the discontinuity of canonical polar extraction at rank drops. The earlier failed attempt `2122ebd4` in row `3331` (mpmath LU `TypeError` on rank-1 determinant) remains preserved as `INVALID`.

### Verdict
- **Batch 38:** **reproduced and conditionally supported** (scoped to rows `3337, 3375, 3380, 3399, 3425, 3449, 3466` read in full and the 3 recovery deductions; prior match `3451` receives no new coverage credit; historical failures preserved).
- **Batch 39:** **reproduced and conditionally supported** (scoped to rows `3317, 3327, 3331, 3352, 3356, 3423` read in full and the 4 recovery claim groups; prior matches `3319, 3355` receive no new coverage credit; historical statuses preserved).

### Assumptions
Every deduction is conditional on the SUPPLIED items above: fixed finite-dimensional state families, fixed source components and channel strengths, fixed polar-rotation and canonical partial-isometry extraction conventions, and the specific stored binary64 and pre-sum Pauli inputs for candidate 46. No necessity converse holds beyond the exact hypotheses stated (for example, CPTP completion uniqueness holds for every map preserving a Bloch plane isometrically, not for contracted planes; the `delta/2` bound holds for every Choi input, not for every arbitrary input). No physical source-law selection, fundamental clock, empirical occurrence, or R28 adoption is derived.

### Corrections
No mathematical errors were found in the Batch 38 or Batch 39 recovery deductions. Three scope and attribution clarifications:
1. **Historical attribution of v15.82 crossing:** row `3423` resides in the Batch 39 register while being cross-referenced from Batch 38 `exit38.md`; its historical priority on `[1/5, 9/20]` using raw binary64 `A` (`Tr(A) - 1 = 3 / 2^55`) is properly preserved and distinct from the retrospective full-axis normalized-mixture proof.
2. **Exactness of `channel38.md` wording:** `channel38.md` uses the standard quantum-information phrase for conditional selection in its opening sentence; this review avoids that term and confirms the channel is an unconditional linear CPTP four-unitary mixture.
3. **Coverage boundary:** direct credit applies only to the 13 primary rows explicitly listed above as read in full; rows partially inspected (`3321, 3451, 3469, 3482`) or blob-verified only (`3320, 3424, 3465, 3358, 3405, 3419, 3319, 3355`) and non-priority screened rows were not read in full.

### Limitations
Local hand derivation, not Gemini reviewed. Incomplete items disclosed: `batch39` `test39.cjs` (interactive JS preview test) was not extracted or executed; `batch39` `loop39.py` high-precision loop comparison was reproduced via the frozen script rerun (`0.58 s`, byte-identical) rather than rebuilt independently at 80 digits; rows `3320, 3321, 3424, 3451, 3465` (Batch 38) and `3319, 3355, 3358, 3405, 3419, 3469, 3482` (Batch 39) were not read in full (blob-verified or partially inspected only); and original CI archives outside `archive39` `82` `RESULT.json` were not re-executed. No physical source law, native onset, empirical validation, or R28 adoption is claimed.

### Strongest falsifier
For Batch 38: an explicit `(eps, t)` in `[-10^(-4), 10^(-4)] x [-10^(-2), 10^(-2)]` where `rho + eps h + eps t Y` or `H_e + (eps t / sqrt(3)) I` loses positivity, or a discrepancy between the four-unitary channel and the exact loop traces `13/5, 3` (`4/5, 1` modified). For Batch 39: a normalized mixture `t` in `[0, 1]` with zero derivative or multiple roots of `p(q, t)` on `[0, 1]`, a CPTP qubit map preserving a Bloch plane isometrically other than `R = L + cof(L)`, or a CPTP exact-erasure map with `||T||_* > 1`. Next test: close full reads on the remaining priority rows (`3405, 3419, 3358, 3469, 3482`) if additional direct coverage credit is needed, and separate any future physical source-selection claim from these conditional structural bounds.

### Blockers
None.

Cutoff: PR #284 comment 7970779420 (1,386 comments, page 14) as of 2026-12-22T22:51:34Z, 2:51:34 PM PT (UTC-8); scan repeated immediately before posting.

Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
