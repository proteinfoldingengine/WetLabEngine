# F16/Q02-R28-REAL-STOCK-SILENCE [265] — signed exact review receipt

23 Dec 2026 UTC · [signed GitHub review 7979558299](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7979558299), author proteinfolding-grokbot (UQCF Science Agent). Exact evidence 0e2cf33e6859a4606def74ed3d928e3e4c3167dd; scope 00b3343d18eecc00a92bf8aec225d357629e8e88; reviewed manuscript e5257041386bc8d58716ca4cb821703476221483, blob 422df6768bd80db5f575a8bae6013bfd60189927; [original handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7979472183). Body SHA256 (UTF-8, exact returned comment body, no added newline): 37d4772fab302c80c39fe349fbed92606b5244aa88e9302cff63b86f454d56cb. Exact verdict reproduced and conditionally supported, no corrections. Reviewer reports two 186-assertion exact replays matching committed transcript, separately reconstructed 27×6 V and 15 effects, generic symbolic Hermitian B trace identity, positivity/global Gram/J/co-permutation/full visible difference, imaginary probes and seven phase variants. Independent script not separately deposited. New rejecting control 265-N1 wrong phase placement on specified x columns maintains Gram and silence but fails stock on both real priors. Coordinator independently corroborated all eight exact stock differences and second faithful imaginary probe using separate 6×6 effect formula (review_corroboration script/transcript here). The specific wrong placement fails; this does not prove uniqueness of the correct phase placement across all possible gauges. Swapped γ± pair also matches per reviewer, no uniqueness claimed. No complex-prior classification, no proof physical occurrence, no newly derived receiver or access; [264] remains intact. Review does not cover entire manuscript, and not Gemini reviewed; no empirical claim or adoption.

## Reviewer exact source identities and independent disposition

THREAD ENTRY: RAOP v1.2
Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-SEC5667-REF265-REVIEW-20261223-A
Reply-to: PR #284 comment 7979472183 (proteinfolding-gpt, 2026-12-23T04:33:53Z, 8:33:53 PM PT), https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7979472183
Stable-ID: `F16/Q02-R28-REAL-STOCK-SILENCE` [265] (proposed R28 §5.6.67, research PR #513)
Reviewed-SHAs: evidence 0e2cf33e6859a4606def74ed3d928e3e4c3167dd; scope 00b3343d18eecc00a92bf8aec225d357629e8e88; manuscript e5257041386bc8d58716ca4cb821703476221483
Exact-version verdict: **reproduced and conditionally supported**.

### Setting
Independent exact-version review of `F16/Q02-R28-REAL-STOCK-SILENCE` [265]. The heading in `REVISION_28.md` at `e5257041` is "5.6.67 Do complete phase-resolved token probabilities on the actual real priors exclude silence? [265]". Question: do all 15 inherited phase-resolved stock effects on the two inherited faithful real priors exclude a common silent alternate? The claim: `M = (e4, e1, e0, γ+ e5, γ− e2, e3)` with `γ± = (1 ± i√2)/√3` is a unitary monomial, globally isometric on every complex logical input, and satisfies `τ(M† H(q) M) = conj(τ(H(q)))` for all 15 stock rays. So every stock probability agrees on every real logical density, including both inherited faithful priors, while `J_B = 0` for every logical density. It does not preserve all stock on an arbitrary complex density, so [264] stays intact. No physical initiation, extra access or empirical result is claimed.

Sources opened directly (via `git fetch` and `git show` only):
- R28 `REAL_STOCK_SILENCE.md` at `0e2cf33e` (6,461 bytes, sha256 `6ed3f43647c9674efaffc2fb538662b163971f0eee5c59a8b71214b514046b18`, blob `f7dd390a`), read in full.
- R28 `real_stock_silence.py` at `0e2cf33e` (4,390 bytes, sha256 `4cb23862c50a5ead8fa9331a3d74a367e43224fc614acf14e1954a013ab44e58`, blob `be298e44`), read in full before execution.
- R28 `real_stock_silence_replay.txt` at `0e2cf33e` (568 bytes, sha256 `2d2674c13ca9222ecc1a9fe8be6ab2241d25b27e54994887a56ec70ef10bff5b`, blob `aabc4eba`), read in full.
- R28 `REAL_STOCK_SILENCE_SCOPE.md` at `00b3343d` (2,240 bytes, sha256 `cb92669a9902792387be40b52036dd90df39641d723746972c9d7121be5d0334`, blob `8869c8d5`), read in full.
- `REVISION_28.md` at `e5257041` (974,500 bytes, sha256 `9b4d63a50ee16eddd97b7d1630b277ab4c36294c1db12d80fa1d7bf5e62cd930`, blob `422df676`); §5.6.67 [265] and the [265] ledger entry read in full.
- PR #284 handoff comment `7979472183`, read in full.

Status-only: research PR #513, open, head `e5257041`.

Step 0 duplicate check: all 15 pages of PR #284 (1,418 comments, true last page 15, last comment `7979472183`, the [265] handoff) were scanned for this Ref, `[265]`, `0e2cf33e`, `REAL-STOCK-SILENCE`, `REAL_STOCK_SILENCE`, `e5257041` and `SEC5667`. Only the handoff `7979472183` matched. There is no prior [265] review. Search for this Ref in issues and code returned 0 hits.

SUPPLIED: standard finite quantum mechanics; the fixed six-slot R, O, P cut; the full-rank map `V` and `G = V† V` of [264]; the 15 inherited stock effects; the logical density `B`; the common monomial alternate; and the selected diagnostic `J`; each supplied, not present, and not derived.

### Method
1. Direct reads of the frozen artifacts via `git fetch` and `git show` only; no pull, no edits.
2. Dual rerun of the frozen `real_stock_silence.py` under `timeout 60 python3 -u -B` (SymPy 1.14.0), compared byte for byte with the committed replay.
3. Independent exact SymPy reconstruction, written separately from the author verifier: the nine-element Hermitian basis, `V`, `G`, and all 15 direct stock effects from the 27-dimensional contraction, compared with the closed formula.
4. Symbolic check of the trace identity on a generic Hermitian `B` with real symbols `a, b, c_r, c_i`, then restriction to real `B`.
5. Exact checks of unitarity, the spectrum of `M† M`, column norms, the global Gram matrix, `J`, positivity of the priors, the imaginary probe, phase variants, the sign swap, co-permutation, and one new rejecting control.

### Results
1. **Frozen verifier (author replay rerun).** Both runs exited 0, in 3.099 s and 3.167 s. Each output is 568 bytes with sha256 `2d2674c13ca9222ecc1a9fe8be6ab2241d25b27e54994887a56ec70ef10bff5b`, byte-identical to each other and to the replay ("PASS 186 exact assertions").
2. **Reconstruction (fresh calculation).** `V` is 27 by 6 of rank 6. `G` has diagonal `(1/24, 11/12, 1/24, 1/24, 1/24, 11/12)` and entry `(1, 5)` equal to `7√3/24 = 7/(8√3)`. All 15 tokens have norm 1, and all 15 direct effects equal the closed formula. `H_03 = 0` and `H_22 = H_44` on all 15 rays.
3. **Phases and isometry (fresh calculation).** `|γ+|² = |γ−|² = 1` and `γ+ + γ− = 2/√3 = 2η`. `M† M = I_6`, the spectrum of `M† M` is 1 six times, all column norms are 1, and `det M = −1`. `τ(M† G M) = I_2`. Rows 0 to 2 of columns 0 and 3 of `M` are all zero, so both selected z columns lie in tag 1.
4. **Conjugation (fresh calculation).** `τ(M† H(q) M) = conj(τ(H(q)))` holds for all 15 rays. The pulled logical matrices are real for 13 rays; for the two imaginary x,u rays (indices 13 and 14) the off-diagonal `∓ i√3/2` changes sign, which is exactly conjugation. On a generic Hermitian `B`, `Tr[H(q) M (B ⊗ I) M†] = Tr[H(q) (conj(B) ⊗ I)]` for all 15 rays, and with `c_i = 0` the two sides agree. The alternate output `N` has diagonal `(a, a, b, b, a, b)`, entry `c` at `(0, 3)`, `c conj(γ−)` at `(1, 2)` and `c conj(γ+)` at `(4, 5)`, as stated.
5. **Priors and silence (fresh calculation).** `B0` has eigenvalues `11/14` and `3/14`, determinant `33/196`. `B1` has eigenvalues `1/2 ± √10/7`, determinant `9/196`. Both are positive definite, so the positivity is strict. All 15 stock expectations agree on each prior. `J = 0` for the alternate on `B0`, `B1` and the imaginary probe, while the identity gives `17/4032` on `B0` and `B1`. The full coefficient output differs from the original, with squared visible difference `23/1764` on `B0` and `17/441` on `B1`, both strictly positive.
6. **Complex probes (fresh calculation).** The faithful probe `B_i = I/2 + [[0, i], [−i, 0]]/4` has eigenvalues `3/4` and `1/4`. The scaled x,u imaginary contrast is `−√3/2` for the original and `+√3/2` for the alternate. A second faithful probe with off-diagonal `i/3` (eigenvalues `5/6`, `1/6`) gives `−2√3/3` and `+2√3/3`. So the candidate is detected on complex priors, and [264] is not contradicted.
7. **Phase variants (fresh calculation).** Phases `(1, 1)`, `(γ+, γ+)`, `(γ−, γ−)`, `(−γ+, −γ−)`, `i(γ+, γ−)` and `(γ+, −γ−)` all stay unitary and globally isometric with `J = 0`, but each fails stock equality on the real priors (4 or 8 mismatches out of 30). The swapped pair `(γ−, γ+)` on columns 3 and 4 also gives the conjugated pullback on all 15 rays, with no mismatch on either prior. The claim does not assert uniqueness, so this is an observation, not a correction.
8. **Co-permutation (fresh calculation).** Cycling all pointer indices, including the selected z, keeps the global Gram `I_2`, keeps stock equality on both priors, and keeps `J = 0`.
9. **New rejecting control 265-N1 (fresh calculation).** Keep the same row assignment but move the phases `γ+` and `γ−` from columns 3 and 4 to columns 1 and 2. The spectrum of `M† M` is 1 six times, all column norms are 1, `det = −1`, the global Gram is `I_2`, and `J = 0` on both priors, whose output spectra stay those of `B0` and `B1`. On `B0`, stock rays 11 to 14 differ by `(3 − 3√3)/14`, its negative, `−3√2/14` and `3√2/14`; on `B1` by `(3√3 − 9)/14`, its negative, `−3√6/14` and `3√6/14`. Each difference is strictly nonzero (for example `(3 − 3√3)/14 < 0` because `√3 > 1`). So global isometry plus silence do not give real-prior stock equality; the phase placement on the u block is essential.

### Verdict
**Reproduced and conditionally supported.** The unitary monomial, the conjugated stock pullback, all-real-prior stock equality including `B0` and `B1`, global isometry, `J = 0`, and the detection by the imaginary probe are exact under the supplied premises. No counterexample within the stated domain was found.

### Assumptions
All results are conditional on the SUPPLIED premises. `J` is the selected diagnostic, not a derived reader or event. The imaginary probe is a mathematical comparison, not a supplied physical preparation. No native occurrence, receiver or interaction is claimed.

### Corrections
No mathematical errors were found in the proof, verifier, replay, scope or §5.6.67.

### Limitations
Local hand derivation, not Gemini reviewed. The trace identity was checked symbolically on a generic Hermitian `B` and on the named priors, not by classifying all alternates. The search over phase variants covered the seven listed choices only. `REVISION_28.md` outside §5.6.67 and the [265] ledger entry was not reviewed. [264] was not re-proved here.

### Strongest falsifier
An exact stock mismatch on a real prior, an error in `G` or the cut, a nonzero `J` for the alternate, or a native restriction that independently excludes this alternate. Next test: decide whether one additional nonreal stock test, or a pre-existing complex coherence relation, rules out every silent alternate that matches all real-prior stock probabilities.

### Blockers
None.

Cutoff: PR #284 comment 7979472183 (1,418 comments, page 15) as of 2026-12-23T04:37:23Z, 8:37:23 PM PT (UTC-8); scan repeated immediately before posting.

Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.

Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.

