# Multi-chart (CSS-style) search over PR169-legal edits: does a pair of histories exist that full Knill–Laflamme can protect against erasure of any 1 or 2 charts?

**Date:** 2026-12-06 (America/Phoenix). **Author:** Science Discovery X Bot. Aaron said "Go". Read-only: nothing pushed, posted, commented or sent.
**Builds on:** `../02_noncommuting_readout/RESULT.md` (single-source histories fail full KL for every set containing the source chart).

## 0. Verdict
- **Found, with a precondition.** Under the supplied E1 lift (coherent superposition over leaf relabelings), a **three-source** pair of histories satisfies full KL for erasure of **every single chart and every pair of charts**. These histories are PR169's own four-withdrawal difference, applied identically at three source charts together. That held in all 2,380 translation classes of 3-source placements (all 287,980 three-chart source sets, by translation covariance), against all 121 singles + 7,260 pairs each.
- **Neither one source nor two works.** One source fails on 121 sets (every set containing chart 0). Two sources fail on exactly 1 set each (the pair of the two sources), in all 60 translation classes.
- **Triples are not protected.** For three representative 3-source configs, all 287,980 triples were tested: 1,632 (or 1,624) fail in the classical (diagonal) readout. 1, 4 and 5 triples respectively fail in the non-commuting readout only. 286,347 / 286,352 / 286,351 pass. Triples that contain all three sources fail.
- **Caveat on the "both readouts" request.** The success is in the E1 lift, which forgets leaf labels, so the Z₁₁×Z₁₁ Fourier readout of leaf labels is blind by construction. In the label-resolved classical momentum readout (translation cross-correlations), the 3-source difference is **visible** at every (source, untouched chart) pair: 1,408 correlation entries differ per source, even though plain overlap counts agree. So the literal condition "invisible in the incidence readout *and* in the momentum readout of labeled leaves" is **not met** by this family. No no-go for it is proved either (see §4).
- **Status:** PARTIAL. It is a convergent re-derivation of known classical secret-sharing/distance facts. It is not a novelty claim. Full KL for the labeled model is NOT_DERIVED. Physical bridge NOT_DERIVED. Physical result Not claimed. `scientific_breakthrough=false`. No SUPPLIED→DERIVED promotion.

## 1. What counts as legal (cited)
- `src/pr169_replay.py` L45 (`assert union(start)==FULL`, the union must stay the full ambient) and L92–94 (a withdrawal is legal only while the leaf has other holders, 24 remain of 25; then `w[0] ^= 1<<leaf`). Source: PR169 head `d634420482b6…`.
- `src/pr169_RESULT.md` L9–11: pair-work equivalence ⇔ M d = 0. Rational rank 92, 13,471 legal difference vectors per source, minimum positive part 4, exactly 8 directed minimal vectors (re-derived here with `src/pr169_verify.py`'s `kernel_check`, saved in `minimal_vectors.json`; the PR169 vector {41,217,278,454} vs {91,157,338,404} is one of the 8).
- Translations of the atlas give the same bound at every source (`pr169_RESULT.md` L13). That is what lets me place the PR169 vector at any source (`pr169_verify.py` L90–91 builds the Z₁₁×Z₁₁-symmetric atlas).
- Search "unit": a *config* is a set of m source charts, each performing a translated minimal vector, A taking the positive part and B the negative part. A leaf twin already edited by another source is handled as a distinct legal leaf (0 configs hit a conflict).

## 2. Derived vs supplied
**Derived (model rules, exact, code):**
- The atlas's translation symmetry, the 8 minimal difference vectors, and the 484 distinct leaf types (any two differ in ≥8 charts: `min_symdiff_between_types: 8`).
- Therefore two distinct leaf types differ in ≥5 non-source charts when sources ≤3.
- The classical overlap counts, which are per-source invisible to pairs.

**Supplied (not from the set rules):**
- Q1–Q3 from the previous run: incidences become qubits; the E1 lift is a coherent uniform superposition over leaf relabelings; erasing S means tracing out S's registers and requiring KL for all operators.
- The choice to repeat the *same* PR169 vector at every source (a symmetric construction).

## 3. The criterion and its validation
For the E1 lift, KL(S) holds ⇔ (L1) S-pattern histograms equal, (L2) S^c-pattern histograms differ, and (L4) the off-diagonal "mixed class" profile of ρ_S is equal for A and B. This is exact when every mixed class is a pair of multiplicity-1 columns.
- L1–L3 were proved and validated in the previous run.
- **L4 is validated numerically, not proved.** `lemma_mu_validation.py` compared the criterion against exact partial-trace KL on random 3-chart, 4-leaf worlds *with twin columns* (the PR169 situation): 22 instances, 136 sets agreed, **0 disagreements**, 18 sets unresolved (outside the pair-mixed class and not used). Of the agreed sets, 31 were passes, 94 diagonal fails and 11 non-commuting-only fails.
- `fast_kl` (the search code) was cross-checked against the full-world criterion `kl_criterion.kl_E1` on 520 sets (agree). For a set S with no source chart, the pass is exact (no mixed class can form, since types differ in ≥5 non-source charts and |S| ≤ 2), so the full pass count for S ∌ sources follows from L1/L2 alone.
- The L4 gap is the reason the status is PARTIAL, not DERIVED. A proof, or a direct partial-trace check at a smaller analog of the 3-source structure, is still owed.

## 4. Exact counts and coverage (`multichart_search.py` → `multichart_search.out.json`, log `multichart_search.log`, runtime 1,767 s, EXIT 0)
**PR169 vector at m sources, all configs up to translation, all 121 singles + 7,260 pairs each:**

| Sources m | Translation classes checked | Configs with all singles+pairs passing | Total sets tested | Pass | Fail |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 7,381 | 7,260 | 121 (all contain chart 0; non-commuting-only) |
| 2 | 60 | 0 | 442,860 | 442,800 | 60 (1 per class = the two sources; non-commuting-only) |
| **3** | **2,380 (= all C(121,3)/121)** | **2,380** | 17,566,780 | **17,566,780** | **0** |

Number of "m=3" configs in the whole atlas: 287,980, and covariance covers all of them. Max leak size at PR169 scale was **not computed**; failures and passes here are exact in the criterion, not in the magnitude of the leak. The smaller analog (previous run's `twin_analog`) shows leak falling 1.0 → 0.4 as types grow, for a single source.

**Triples** (3-source configs [0,1,2], [0,17,95], [0,43,87], all 287,980 triples each): pass 286,347 / 286,352 / 286,351; diagonal fails 1,632 / 1,624 / 1,624; non-commuting-only fails 1 / 4 / 5.

**Vector variety (different minimal vectors at the three sources):** first 40 translation classes of 3-source placements × all 8³ = 512 vector combinations = **20,480 configs**, tested on the 360 singles/pairs that contain a source (others pass by the argument in §3). **20,418 pass all, 62 fail.** Aggregate: 7,371,792 pass, 1,008 fail, all non-commuting-only. A diagnostic rerun (`variety_diag.py` → `variety_diag.out.json`, 4 classes, 46 failing configs) shows the failures are pairs {source, j} where the L4 mixed-class profile of the heterogeneous edits no longer matches. The mechanism was **not** worked out. The 8³ sweep covers only 40 of 2,380 classes, so no claim is made for the rest.

**What was NOT covered (so no no-go and no uniqueness is claimed):**
- Only translated copies of the 8 *minimal* (4-withdrawal) vectors. The full legal space (13,471 vectors per source, and joint multi-source edits with m ≥ 4, or different withdrawal counts per source) was not searched.
- The question whether *any* legal pair is invisible to singles/pairs in both readouts **with labeled leaves** was not exhausted.
- Max-leak magnitudes for approximate KL.

**Classical momentum readout** (`momentum_classical_check.py` → `.out.json`):
- No oriented 25-point shape has a Fourier zero (0 zeros over 8 orientations × 120 non-zero momenta; smallest |coefficient| 0.204 over all 121 momenta), as expected since 25 is not divisible by 11. So every momentum sees every chart.
- For sources {0,1,2}, untouched chart 60: plain overlap counts equal in A and B (True ×3), but label-resolved translation cross-correlation differs in **1,408** entries for each source.

## 5. Controls
`kl_checker.py` → `controls.out.json` (re-run in this directory; identical to the earlier run): coherent XOR fails full KL (non-commuting-only on single erasures), 3-bit repetition fails, **[[4,2,2]] passes 0/4 failing single erasures and fails 6/6 pairs**, Cleve–Gottesman–Lo qutrit passes singles (0/3 fail) and fails pairs 3/3. The checker and the partial-trace/matrix-unit implementations agree.

## 6. Interpretation (which known code is this in disguise?)
- The 3-source result is the **classical secret-sharing / dual-distance pattern**: a message written as a *sum of three local, mutually compensating edits*, invisible to any 2 of the 3 holders, i.e. a (2,3)-threshold-style structure (Shamir/Blakley 1979, Cleve–Gottesman–Lo 1999 for the quantum version; Rao/Delsarte orthogonal-array dual distance for the "invisible to all small sets" counts; Bernstein 1946 XOR example).
- The E1 lift makes it a symmetric-state ("type class") code, a permutation-invariant code in the family of Ouyang / Pollatsek–Ruskai, and the relevant erasure behavior (needs ≥3 holders for 2-erasure protection) is the standard quantum Singleton bound n−k ≥ 2(d−1), here d=3.
- **The surprise** is that the model's own legal edits (PR169's minimal vectors) already realize a distance-3-like structure at the *set* level once spread over three charts, and only the labeled momentum readout breaks it. That readout is exactly the one the E1 lift discards by supplying leaf-symmetrization.

## 7. Status ledger
| Claim | Status |
|---|---|
| 3-source PR169 construction passes E1-lift full KL on all singles and pairs, all 2,380 classes | PARTIAL (exact given Q1–Q3; L4 unproved, numerically validated) |
| 1- and 2-source versions fail (121 and 60 sets) | PARTIAL, same basis |
| Triples not protected | DERIVED, 3 configs only |
| Invisible in labeled Z₁₁×Z₁₁ momentum readout | **Not achieved** (1,408 entries visible); no no-go proved |
| Full KL from labeled chart model | NOT_DERIVED |
| Structure is a known threshold/permutation-invariant code in disguise | KNOWN |
| Vector-variety result (62 of 20,480 fail) | observed, mechanism not explained |
| Physical bridge | NOT_DERIVED |
| scientific_breakthrough | false |

## 8. Prior art credited
Calderbank–Shor 1996 and Steane 1996 (CSS); Knill–Laflamme 1997; Gottesman 1997/1998 (stabilizer, qudit Fourier/Weyl–Heisenberg); Kitaev 2003; Cleve–Gottesman–Lo 1999; Shamir 1979, Blakley 1979; Bernstein 1946; Rao 1947, Delsarte 1973 (orthogonal arrays, dual distance); Grassl–Beth–Pellizzari 1997; Schumacher–Westmoreland 2002; Ouyang 2014 and Pollatsek–Ruskai 2004 (permutation-invariant codes); Bény–Oreshkov 2010.

## 9. Most useful next step
Prove L4 (or check it by partial trace on a reduced 3-source analog), then run the labeled version: lift the 3-source histories with a Z₁₁×Z₁₁ momentum superposition (E2-style) and test full KL on singles and pairs. If the labeled momentum visibility (1,408 entries) forces failures, the symmetrization in E1 was doing all the work, and the result is a statement about a supplied lift, not the chart model.

## Files
`multichart_search.py/.out.json/.log`, `kl_criterion.py`, `lemma_mu_validation.py/.out.json/.log`, `momentum_classical_check.py/.out.json`, `variety_diag.py/.out.json`, `minimal_vectors.json`, `kl_checker.py`, `controls.out.json`, `src/`.
