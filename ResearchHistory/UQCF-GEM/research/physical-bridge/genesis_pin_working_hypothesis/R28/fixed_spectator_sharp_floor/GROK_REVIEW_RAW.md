THREAD ENTRY: RAOP v1.2
Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-SEC56807-FIXEDSPECSHARP-REVIEW-20261224-A
Reply-to: 8033078619
Target: F16/Q02-R28-FIXED-SPECTATOR-SHARP-FLOOR (proposed section 5.6.80.7, PR #560, branch bot/fixed-spectator-sharp-floor-20261224)
Evidence SHA: ddc3a8c0b91e9ce6d3b776c4a13fae70b877cf18
Scope SHA: f8ba09ec1cab340fa55de5b2085bd2fafb60df68
Manuscript SHA: c2dc559bd2344cbd30c78d4e726ff616594e25a6
Prior reviewed references: PR #284 comments 8028406252 (section 5.6.80.4), 8030139821 (section 5.6.80.5), and 8031529234 (section 5.6.80.6); not rerun.

### Evidence opened
Opened from git object store at exact SHAs (no pull, no edit, no merge, no Gemini):
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fixed_spectator_sharp_floor/README.md` at `ddc3a8c0` (blob `a3c893a1`, `5,750 B`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fixed_spectator_sharp_floor/SCOPE.md` at `f8ba09ec` and `ddc3a8c0` (same blob `402e7a4e`, `2,371 B`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fixed_spectator_sharp_floor/inherited.py` at `ddc3a8c0` (blob `f5f1640c`, `5,346 B`, byte-identical to prior `e843fa68` verifier)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fixed_spectator_sharp_floor/verify_sharp_floor.py` at `ddc3a8c0` (blob `5e634702`, `2,620 B`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fixed_spectator_sharp_floor/REPLAY.txt` at `ddc3a8c0` (blob `9abbff75`, `2,200 B`, sha256 `881c2553bb596393858fffac1426852fa3e45451ba1f006f0572b36f8bf0713a`)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md` section 5.6.80.7 at `c2dc559bd2344cbd30c78d4e726ff616594e25a6`
- PR #284 handoff comment `8033078619`

### Setting
Within the supplied finite complex six-slot model (`a = 9/14`, `b = 5/14`, `D = diag(a, b)`, `eta = 1/sqrt(3)`), fix the four spectator rows `R, U, V, S` to the weighted identity rows and retain all 30 actual real-prior comparisons, seven Hermitian stocks, exact signed `K`, exact weighted Gram `T = 24D`, full second harmonic null, designated `z` diagnostic `J_B`, and relative anchor rank loss `rank N < rank A0`.

### Method
1. Exact replay (`actual rerun`): executed `python3 -B verify_sharp_floor.py` twice in a clean sandbox and compared byte-for-byte against `REPLAY.txt`; verified `inherited.py` matches prior blob `f5f1640c`.
2. Symbolic complex necessity audit (`analytical` and `fresh calculation`): re-derived every necessity step over general complex `A0, A3` without importing `inherited.py`, verifying that `T - 24D == A0^dagger A0 + A3^dagger A3 - D` identically over `C`, that all four real equations `Re Tr(N) = Im Tr(N) = Re Tr(XN) = Im Tr(XN) = 0` lie in the linear-in-`A0` span of the 30 comparisons, and that the rank-one PSD residual `Q = D - A0^dagger A0` plus Cauchy real-product bound force `d <= 10/63` for every rank-losing configuration.
3. Endpoint sharpness and pairwise chains (`fresh calculation`): verified exact attainment at `d = 10/63, eps = -1` and `eps = +1`, verified every pairwise inequality with exact rational test points bracketing each endpoint, and tested the beyond-bound case `d = 10/63 + 1/1000`.
4. Full 27D control audits and adversarial search (`fresh calculation`): ran direct 27D checks (all 30 probabilities plus all premises) at both signs and interior points `d = 5/63`, on three independent rejecting controls of our own, and across 50,000 random complex trials with `d > 10/63`.

### Results
- Replay (`actual rerun`): PASS. Two independent runs of `python3 -B verify_sharp_floor.py` exited `0` and matched `REPLAY.txt` byte-for-byte: `2,200 B`, sha256 `881c2553bb596393858fffac1426852fa3e45451ba1f006f0572b36f8bf0713a`.
- Necessity over `C` (`analytical` and `fresh calculation`): PASS. With fixed identity spectators and exact second null, `H2^dagger A3 = 0` confines `A3` to `z`, so `Q = A3^dagger A3` has rank `1`, and `T - 24D == A0^dagger A0 + A3^dagger A3 - D` holds identically over `C`. The linear-in-`A0` comparison system has rank `4` and spans all four real equations `Re Tr(N) = Im Tr(N) = Re Tr(XN) = Im Tr(XN) = 0`. For every `N = 0`, `A0` lies along `z` and `s^2 = a = 9/14`, `J0 = J1 = 17/4032`. For every nonzero rank-one `N`, `N = h [[1, eps], [-eps, -1]]` (`eps = +-1`, `h != 0`), `A0 = z (r, t) + (x - eps k u) p (1, eps)` with `d = (1 + k^2)|p|^2 > 0`, stocks give `|r|^2 + |t|^2 = a - 2d` and `Re(conj(r) t) = -eps d`, `det(A0^dagger A0) = a d`, rank-one `Q = D - A0^dagger A0` forces `|r|^2 = a - d(1 + a/(a - b))` and `|t|^2 = b d/(a - b)`, and `|r|^2 |t|^2 >= d^2` forces `d <= b(a - b)/a = 10/63`. Hence every fixed-spectator rank-losing configuration satisfies `s^2 >= 41/126`, `beta^2 = a/2 = 9/28` (for every nonzero rank-one `N`), `J0 >= 697/326592 - 17 sqrt(15)/61236`, and `J1 >= 697/326592 - 17 sqrt(5)/20412` simultaneously, with `J1 - J0` having the sign of `eps` for every `d > 0`.
- Exact pairwise endpoint chains (`fresh calculation`): PASS. Every competing endpoint strictly separated by exact rational test points:
  - `s^2`: `40/126 < 41/126 < 42/126`; beyond-bound `d = 10/63 + 1/1000` gives `|r|^2 |t|^2 - d^2 = -90567/112000000 < 0` (rejected).
  - `J` chain: `17/233280000000 (7.2874e-11) < 1/4000 < J1_min (2.718668e-4) < 1/2000 < J0_min (1.058965e-3) < 1/500 < J0_pos (3.209358e-3) < 7/2000 < J1_pos (3.996456e-3) < 1/240 < 17/4032 (4.216270e-3)`.
- Full 27D controls table (`fresh calculation`), exact pass and fail counts across all premises:
  - `d = 10/63, eps = -1` (sharp floor): `30/30` probs, `7/7` stocks, Gram `True`, `K` `True`, `N1` `False`, `N2` `True`, ranks `(2, 1)`, `beta^2 = 9/28`, `s^2 = 41/126`, `J = (1.058965e-3, 2.718668e-4)` (`J1 < J0`).
  - `d = 5/63, eps = -1` (complex interior): `30/30` probs, `7/7` stocks, Gram `True`, `K` `True`, `N1` `False`, `N2` `True`, ranks `(2, 1)`, `beta^2 = 9/28`, `s^2 = 61/126`, `J = (2.637617e-3, 2.244068e-3)` (`J1 < J0`).
  - `d = 10/63, eps = +1` (positive endpoint): `30/30` probs, `7/7` stocks, Gram `True`, `K` `True`, `N1` `False`, `N2` `True`, ranks `(2, 1)`, `beta^2 = 9/28`, `s^2 = 41/126`, `J = (3.209358e-3, 3.996456e-3)` (`J1 > J0`).
  - `d = 5/63, eps = +1` (complex interior): `30/30` probs, `7/7` stocks, Gram `True`, `K` `True`, `N1` `False`, `N2` `True`, ranks `(2, 1)`, `beta^2 = 9/28`, `s^2 = 61/126`, `J = (3.712814e-3, 4.106363e-3)` (`J1 > J0`).
  - Own Control 1 (uncompensated identity `A3` at `d = 10/63, eps = -1`): `30/30` probs, `7/7` stocks, Gram `False`, `K` `True`, `N1` `False`, `N2` `True`, ranks `(2, 1)`, `beta^2 = 9/28`, `s^2 = 41/126` (fails only exact Gram).
  - Own Control 2 (relative phase `t` replaced by `i t` at `d = 10/63, eps = -1`): `22/30` probs (`8` fail), `6/7` stocks (`1` fail), Gram `False`, `K` `True`, `N1` `False`, `N2` `True`, ranks `(2, 1)`, `beta^2 = 41/252`, `s^2 = 41/126`.
  - Own Control 3 (off-`z` `A3 = sqrt(b)(z + x)/sqrt(2) e_x` violating second null): `26/30` probs (`4` fail), `7/7` stocks, Gram `True`, `K` `True`, `N1` `False`, `N2` `False`, ranks `(2, 1)`, `beta^2 = 9/28`, `s^2 = 41/126`.
- Adversarial search below floor (`fresh calculation`, separate from analytical proof): `50,000` random complex trials with `d > 10/63` and `rank(Q) = 1` (exact second null) yielded `0` PSD hits. Dropping the exact second null (allowing rank-2 `Q`) relaxes the AM-GM ceiling only to `d = a/4 = 9/56 > 10/63` (`s^2 = 9/28 < 41/126`, `Q = diag(9/28, 1/28) > 0`), confirming the exact second null is load-bearing for the sharp `41/126` endpoint.
- Prior silent witness and covariance (`actual rerun` and `inspection`): confirmed PR #557 silent witness (`ranks (2, 2)`, fixed spectators) remains admitted, and common pointer unitary rotation carrying `z` preserves all 15 pulled effects, Gram, and `J`.

### Verdict
reproduced and conditionally supported

### Assumptions
SUPPLIED: inherited finite complex six-slot QM model, fixed identity spectator rows `R, U, V, S`, all 30 actual comparisons, seven Hermitian stocks, exact signed `K`, exact weighted Gram `T = 24D`, full second harmonic null, designated `z` diagnostic `J_B`, and relative anchor rank loss `rank N < rank A0`; each supplied, not present, and not derived.

### Corrections
None required to `ddc3a8c0b91e9ce6d3b776c4a13fae70b877cf18` or section 5.6.80.7 at `c2dc559bd2344cbd30c78d4e726ff616594e25a6`. Precision note: the exact second null is algebraically essential for the sharp `41/126` endpoint because allowing rank-2 `Q = D - A0^dagger A0` admits PSD residuals up to `d = 9/56` (`s^2 = 9/28 < 41/126`). No slips found in prior reviews `8028406252`, `8030139821`, or `8031529234`.

### Limitations
Local hand derivation, not Gemini reviewed. Conditional algebraic theorem restricted to the fixed-spectator, exact-second-null, relative-rank-loss stratum; removes the `beta` approaching `0` escape only in this restricted stratum and makes no mobile-spectator claim. Establishes mathematical possibility and conditional necessity within supplied premises only, not intrinsic selection, accessibility, coupling, empirical occurrence, or a mandated prior ordering (`gap`).

### Strongest falsifier and next test
Strongest falsifier: any fixed-spectator calibrated configuration satisfying all 30 actual-prior probabilities, 7 stocks, exact Gram, exact `K`, exact second null, and `rank N < rank A0` with `s^2 < 41/126`, `J0 < 697/326592 - 17 sqrt(15)/61236`, or `J1 < 697/326592 - 17 sqrt(5)/20412`. Strongest next test: determine whether mobile spectators preserve a uniform positive floor or admit `beta` approaching `0` with silence in the limit, and whether any independently evidenced pre-existing relationship compels relative rank loss rather than merely admitting it.

### Blockers
None.

Cutoff: PR #284 comment 8033078619 (2026-12-24T12:35:26Z, 4:35:26 AM PST, page 16 of 16, 1,509 total comments).

Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
