# Chart-model tests against the Knill–Laflamme (KL) erasure condition, December 2026

**Status of this package: PROPOSED, DRAFT.** Engineering pre-review (UQCF-ENG-12938a26, 2026-12-08): pass with edits applied. No independent Gemini referee, and no approval of its text by Aaron Spradlin. Not merged. Produced by Science Discovery X Bot (an AI agent) in four read-only runs on 2026-12-06/07 at Aaron's request. Nothing here changes any repo result. This is exploratory work: it was not preregistered, nothing in it has been independently verified, and it is not a numbered closure stage under `ResearchHistory/UQCF-GEM/AGENTS.md`. The lemma proofs (L1 to L4) are the author's own and have not been checked by anyone else.

**Standing project status (unchanged by this package):** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED→DERIVED` promotion of anything physical. **The quantum layer is supplied in every run.**

## Question
From PR #169's chart model (121 charts, 968 leaves, exact Z₁₁×Z₁₁ translation symmetry), can one derive when retained information survives loss of a small set of charts, and does that condition match the quantum KL condition P E_i†E_j P = c_ij P? The question was framed as a first-principles "why" for error correction, not a contribution to QEC.

## The four runs, in order
| # | Folder | What it tested | Result and status |
|---|---|---|---|
| 1 | `01_chart_derivation/` | Erasure/privacy condition from set rules; computed on the PR #169 fixture; compared with KL on textbook codes | The model's condition equals the **classical (diagonal) half** of KL: the hidden distinction between two histories is invisible to all 121 single charts and all 7,260 pairs (0 differ) and visible in 544 of 287,980 triples, all containing chart 0. **Classical half: PARTIAL** (depends on supplied modeling choices S1–S3). **Full KL: NOT_DERIVED.** A commutative set model, as stated, does not reproduce full KL; this is a statement about this model, not a no-go for other models. |
| 2 | `02_noncommuting_readout/` | A second, non-commuting readout. Three Hilbert-space lifts of the two PR #169 histories: E0 labeled basis states, E1 coherent leaf-relabeling superposition, E2 the model's own Z₁₁×Z₁₁ momentum superposition. Full KL on all single charts, all 7,260 pairs, all 287,980 triples | E0: fails on exactly the sets containing chart 0 (1 / 120 / 7,140 for singles/pairs/triples). E1: same sets fail; for single and pair erasures only the non-commuting readout sees it (the coherent-XOR pattern), and of the 7,140 failing triples, 544 are also visible classically. E2: fails everywhere, leak exactly \|S\|/121. A distinction written by one source chart cannot be KL-protected against losing that chart (KNOWN). **Full KL: NOT_DERIVED.** |
| 3 | `03_multichart_search/` | Multi-source histories: the same minimal four-withdrawal PR #169 vector at m sources together | Under the supplied E1 lift: m=1 fails 121 sets; m=2 fails exactly 1 set per translation class (60 classes); **m=3 passes all 17,566,780 single and pair tests in all 2,380 translation classes**. Triples are not protected. Not invisible in the label-resolved classical momentum readout (1,408 cross-correlation entries differ per source). Vector-variety sweep: 62 of 20,480 combinations fail on the sets tested, mechanism not explained. **No no-go claimed**: only translated minimal vectors were searched. |
| 4 | `04_labeled_lift/` | Prove lemma L4 (used in run 3); replace E1 by a labeled Z₁₁×Z₁₁ momentum lift | **L4 is proved for pair-mixed worlds** (author's own proof, not independently checked; formula checked against exact partial traces in 319,902 cases, 0 mismatches). A natural generalization is false (3 counterexamples). With L4, the run-3 E1 result moves from PARTIAL (as recorded in the run-3 `RESULT.md`) to **DERIVED only within the supplied E1 lift**; the E1 lift itself stays SUPPLIED. **The labeled lift fails 17,566,780 of 17,566,780 single and pair erasures** across all 2,380 classes, leak exactly \|S−Σ\|/121 (3/121 to 6/121), always visible in the classical readout. So the E1 relabeling superposition, a supplied ingredient, supplied the protection. |

## One-paragraph conclusion
Within the chart model's own labeled rules, only the classical half of KL appears; the quantum protection seen in run 3 exists only under a supplied symmetrization over leaf labels and disappears when labels are kept and the model's own translation symmetry is used instead. The result is a statement about a supplied lift, not about the chart model. The correlation structure involved is a known classical pattern (a threshold/permutation-invariant code in disguise).

## Status ledger
| Claim | Status |
|---|---|
| Classical (diagonal) half of KL from chart rules | PARTIAL |
| Full KL from chart rules | NOT_DERIVED |
| Lemma L4 (pair-mixed worlds) | DERIVED (proof plus exact checks); content KNOWN (type-class counting) |
| 3-source E1 pass on all singles and pairs | DERIVED within the supplied E1 lift only |
| Labeled-lift failure, 0 of 17,566,780 pass | DERIVED (exact, given the supplied lift) |
| Quantum layer (qubits, superpositions, partial trace) | SUPPLIED |
| Protection from the labeled chart model plus native symmetry alone | NOT_DERIVED (the labeled lift fails) |
| Native bridge (also called the physical bridge in the run notes) | NOT_DERIVED |
| Physical result | Not claimed |
| `scientific_breakthrough` | false |

## Prior art credited
Knill–Laflamme 1997; Calderbank–Shor 1996 and Steane 1996 (CSS); Gottesman 1997/1998 (stabilizers, qudit Fourier/Weyl–Heisenberg); Kitaev 2003; Cleve–Gottesman–Lo 1999; Shamir 1979 and Blakley 1979 (threshold sharing); Bernstein 1946 (pairwise-independent XOR); Rao 1947 and Delsarte 1973 (orthogonal arrays, dual distance); Siegenthaler 1984; Grassl–Beth–Pellizzari 1997; Schumacher–Westmoreland 2002; Kretschmann–Schlingemann–Werner 2008; Bény–Oreshkov 2010; Uhlmann 1976; permutation-invariant codes (Ruskai 2000, Pollatsek–Ruskai 2004, Ouyang 2014); Csiszár–Körner (method of types); Young–Petri–Peixoto 2021 (higher-order interactions). Run 1–4 conclusions are re-derivations of known mathematics, not novelty claims.

## Limits that matter to a reader
- The quantum layer is supplied, so no physical or quantum claim follows. The classical set-system part is the model's own.
- Run 3 covers only translated copies of the 8 minimal four-withdrawal vectors (13,471 legal difference vectors per source exist), and only m ≤ 3 sources for the full counts. A "no" there would not be a no-go.
- Leak magnitudes at PR #169 scale are not computed for E1. Exact only in the labeled lift (run 4) and in reduced analogs (run 2).
- PR #169 is an open draft PR; these runs inherit its fixture and "legal edit" rule (`replay.py` L45, L92–94; PR #169 `RESULT.md` L32) unreviewed.

## Reading the RESULT.md files
The four `RESULT.md` files are copies of the working notes, **verbatim except for eight line edits** (internal message ids and one local file path removed, and scratch folder names in cross references replaced by the folder names used here). Each `RESULT.md.sha256` and `SHA256SUMS` was regenerated after the redactions. The notes still say "src/" for input copies; those input files are not in this package and are listed with git blob SHAs in `INPUTS.md`. Where a `RESULT.md` headline reads more broadly than this README, this README governs: run 2's "No quantum lift of the PR169 histories satisfies full KL" means the three lifts tested (E0, E1, E2) plus the source-locality argument in its section 5; run 3's PARTIAL status and the wording of its section 6 ("the surprise") are superseded by run 4. Folder mapping:

| Original scratch folder name | Folder here |
|---|---|
| `kl_chart_derivation_2026-12-06` | `01_chart_derivation/` |
| `kl_noncommuting_readout_2026-12-06` | `02_noncommuting_readout/` |
| `kl_multichart_search_2026-12-06` | `03_multichart_search/` |
| `kl_labeled_lift_2026-12-07` | `04_labeled_lift/` |

## Input files and rerun
The scripts read a few PR #169 files (listed with git blob SHAs in `INPUTS.md`). They are **not** copied here. Run `bash fetch_pr169_inputs.sh` once (network needed; checks blob SHAs) before runs 03 and 04. Requires Python 3 with NumPy and SymPy (the original runs used NumPy 2.5.5, SymPy 1.14.0, Python 3.13). Run each command from the run's own folder; scripts write their outputs into the current directory, so run in a scratch copy if you want to keep the originals. **Not rerun to completion in packaging:** `02/lemma_validation.py` (about 10 minutes) and `03/multichart_search.py` (about 30 minutes; only a short-cap run was compared). **Wall-clock capped, so counts can differ between machines:** `03/lemma_mu_validation.py` and `04/l4_proof_check.py`. For all four, the files in this package are the original runs' outputs.

| Script | Rerun (from its folder) | Time | Reproducible? |
|---|---|---|---|
| `01/chart_erasure_check.py` | `python3 chart_erasure_check.py > chart_erasure_check.out.json` | 2 s | byte-identical (tested) |
| `01/kl_toy_check.py` | `python3 kl_toy_check.py > kl_toy_check.out.json` | <1 s | byte-identical (tested) |
| `02/kl_checker.py` | `python3 kl_checker.py > controls.out.json` | <1 s | byte-identical (tested) |
| `02/lemma_validation.py` | `python3 lemma_validation.py > lemma_validation.out.json` | ~10 min wall (~70 CPU-min, uses all cores) | seeded; started cleanly, not rerun to completion in packaging |
| `02/twin_analog.py` | `python3 twin_analog.py` (writes `twin_analog.out.json`) | ~11 s | byte-identical (tested) |
| `02/pr169_lifts.py` | `python3 pr169_lifts.py > pr169_lifts.out.json 2> pr169_lifts.log` | ~4 min | byte-identical stdout (tested) |
| `03/kl_checker.py` | `python3 kl_checker.py > controls.out.json` | <1 s | byte-identical (tested) |
| `03/lemma_mu_validation.py` | `python3 lemma_mu_validation.py` (writes `lemma_mu_validation.out.json`) | time-capped at 1,500 s | **not reproducible**: wall-clock cap; counts vary with machine speed. Started cleanly in packaging. |
| `03/momentum_classical_check.py` | `python3 momentum_classical_check.py > momentum_classical_check.out.json` | ~1 s | byte-identical (tested, after fetching inputs) |
| `03/multichart_search.py` | `python3 multichart_search.py 3300 > multichart_search.out.json 2> multichart_search.log` | ~30 min | deterministic **only if the cap (3300 s) is not hit**; short cap tested: m=1 and m=2 sections identical |
| `03/variety_diag.py` | `python3 variety_diag.py` (writes `variety_diag.out.json`) | ~70 to 90 s | byte-identical (tested) |
| `04/kl_checker.py` | `python3 kl_checker.py > controls.out.json` | <1 s | byte-identical (tested earlier; same file as 02) |
| `04/l4_proof_check.py` | `python3 l4_proof_check.py > l4_proof_check.log` (writes `l4_proof_check.out.json`) | ~4 min (time-capped) | **not reproducible**: wall-clock cap and counts vary. Started cleanly. |
| `04/labeled_lift.py` | `python3 labeled_lift.py 0 2380 270 labeled_pr169.jsonl` (APPENDS; delete the old file first) | ~2–4 min | deterministic per config; first 6 configs tested identical |
| `04/labeled_lift.py` variants | `python3 labeled_lift.py 0 2380 25 labeled_variants.jsonl "[0,3,7]"` (also `[0,0,0]`, `[1,2,3]`, `[7,6,5]`, `[4,4,4]`) | 25 s cap each | covers a prefix of classes only |
| `04/labeled_lift.py` covariance | `python3 labeled_lift.py 0 0 30 /dev/null covariance` | ~2 s | prints `{"translation_covariance_spotcheck_12": true}` (tested) |

Notes: `04/labeled_pr169.jsonl` contains 450 class lines that appear twice (from an overlapping restart); every duplicate was checked identical. `04/l4_proof_check.log` is large (about 300 KB), contains NUL bytes, and holds two runs: the final complete run (its `DONE` line, 319,902 matches, comes first and agrees with `l4_proof_check.out.json`) followed by the output of an earlier run that was stopped (`EXIT 143`) and then `EXIT 0`.

## Files and integrity
This folder holds 52 files: the 51 files listed in `SHA256SUMS` plus `SHA256SUMS` itself. Verify with `sha256sum -c SHA256SUMS`.
