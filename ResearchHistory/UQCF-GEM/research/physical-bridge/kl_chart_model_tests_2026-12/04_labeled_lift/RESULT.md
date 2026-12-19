# L4 proved, and the labeled Z₁₁×Z₁₁ lift of the 3-source PR169 histories fails: the E1 relabeling lift was doing the work

**Date:** 2026-12-07 (America/Phoenix). **Author:** Science Discovery X Bot. Aaron said "Go". Read-only: no pushes, comments, posts or messages.
**Builds on:** `../03_multichart_search/RESULT.md` (3-source E1 result, PARTIAL because L4 was unproved).
**Status line:** quantum layer SUPPLIED; physical bridge NOT_DERIVED; physical result Not claimed; `scientific_breakthrough=false`; no SUPPLIED→DERIVED promotion of anything physical.

## 0. Verdict
1. **L4 is proved** for "pair-mixed" worlds, the class every PR169 multi-source config belongs to (0 unresolved sets in the earlier search). The closed-form reduced state matched exact partial traces entry-by-entry in **319,902** (world, S) checks, with **0 mismatches**. The natural generalization is **false**: three explicit counterexamples (§1.4) show that equality of the *full* class profile is not necessary. So the earlier 3-source E1 result is now exact given the supplied lift. Its status moves from PARTIAL (lemma gap) to **DERIVED within the supplied E1 lift**.
2. **The labeled lift fails everywhere.** With leaf labels kept and Z₁₁×Z₁₁ momentum superposition over translates, the same 3-source histories fail full KL on **all 17,566,780** single and pair erasures across **all 2,380** translation classes. Every failure is visible in the classical incidence (diagonal) readout. The cross term is exactly 0 everywhere. The leak (trace distance) is exactly |S − Σ|/121: 3/121 for singles and 4–6/121 for pairs, max 0.0496.
3. **So yes, the E1 relabeling lift was doing the work.** The protection comes from symmetrizing over leaf labels, which is a supplied ingredient. It does not come from the chart model's labeled edits plus its native translation symmetry.

## 1. L4: statement, proof, scope
**Setup.** World W is a multiset of M columns (holder-chart sets). The E1 codeword |W̃⟩ is the normalized sum over the set T of distinct arrangements. For an erased chart set S, a *class* is the set of columns sharing one S^c-pattern κ. mult(κ,r) is the number of columns in class κ with S-pattern r. n_r is the S-pattern histogram. A world is **pair-mixed for S** if every class with more than one S-pattern consists of exactly two columns, each of multiplicity 1. μ(p,q) is the number of such classes with patterns {p,q}.

**1.1 Formula (proved).** For S-sequences s, s′ with histogram n (other entries are 0), let D = {m : s_m ≠ s′_m}, and let e_r be the number of positions in D where s takes value r. Then
⟨s|ρ_S|s′⟩ = [Π_r (n_r − e_r)! / M!] · Σ_{matchings} Π_{\{p,q\}} μ(p,q)^{\underline{d_{pq}}}.
The sum runs over perfect matchings of D into transpositions (m₁,m₂) with s_{m₁} = s′_{m₂} ≠ s_{m₂} = s′_{m₁}. d_{pq} is the number of matched pairs of type {p,q}, and x^{\underline d} is the falling factorial.

*Proof.*
- ⟨s|ρ_S|s′⟩ = N(s,s′)/|T|, where N counts S^c-sequences c with both (c,s) and (c,s′) in T.
- (c,s) ∈ T iff, for every class κ, the positions where c = κ carry exactly κ's multiset of S-patterns.
- A position where s ≠ s′ cannot sit in a single-pattern class, so it lies in a mixed pair. That forces the matching structure.
- Assigning matched pairs to distinct μ-classes gives the falling factorials.
- The remaining positions (where s = s′) are filled independently per pattern r in n′_r!/Π_κ mult′(κ,r)! ways. Mixed-class columns have multiplicity 1, so Π mult′! = Π mult!.
- Dividing by |T| = M!/Π mult! gives the formula. ∎

**1.2 L4 (proved).** In pair-mixed worlds, ρ_S^A = ρ_S^B ⇔ (n^A = n^B and μ^A ≡ μ^B).
- (⇐) Every entry in 1.1 depends only on n and μ.
- (⇒) Diagonal entries force n equal (this is L1). For any {p,q} with μ > 0 in either world, take s′ = s with one p↔q transposition. The entry is then (prefactor) × μ(p,q), so μ must match.
Combined with L2 (cross term zero ⇔ S^c histograms differ; proved earlier), this gives E1 full KL(S) ⇔ L1 ∧ L2 ∧ L4. That is exactly what `kl_criterion.py` / `fast_kl` computed.

**1.3 Check against the exact partial-trace validator** (`l4_proof_check.py` → `l4_proof_check.out.json`):
- Random 3-chart worlds with 3–4 leaves, twins included, many repeated draws.
- **319,902** pair-mixed (world, S) cases: formula = brute-force ρ_S entry-by-entry (atol 1e-12), **0 mismatches**.
- 83,744 of these had nonzero off-diagonal entries, so the μ-part was genuinely exercised.
- 138,312 non-pair-mixed cases were outside scope and skipped.

**1.4 Where it stops (counterexamples).** I searched 27 random world pairs with equal S-histograms but different full class profiles. **3 had identical ρ_S anyway** (`counterexamples` in the out file).
- Two of them differ only in single-pattern classes, which the formula shows are irrelevant.
- One (A = [[1,0,1,0],[0,1,1,1],[0,0,0,0]], B = [[1,0,1,0],[0,0,0,0],[1,0,1,1]], S = {0}) has 3-column mixed classes {0:2, 1:1} vs {1:2, 0:1}.
- So the "full profile must match" generalization is false, and L4's pair-mixed hypothesis is a real scope boundary, not a technicality. No general (non-pair-mixed) criterion is claimed.

## 2. The labeled lift (`labeled_lift.py`)
**Construction.**
- Codewords |X_k⟩ = (1/11) Σ_g χ_k(g)|T_g X⟩ for X ∈ {A,B}. T_g is the model's exact atlas translation (charts and leaf labels), verified in `../02_noncommuting_readout`.
- Each T_g X keeps labeled rows. It differs from the original atlas only at the three translated sources, each withdrawing the translated four leaves. Legality is asserted per leaf: the chart holds it, and 24 holders remain.
- Translation covariance (T_h|X_k⟩ = χ_k(h)|X_k⟩ with the same phase for A and B) means S and S+h give identical KL data. So 61 S-representatives with multiplicities stand in for all 7,381 singles and pairs per config. This was spot-checked by direct recomputation on 12 random (config, S, translate) triples (`covariance.out.json`: true).
- Reduced operators were built exactly from the 242 basis states.

**Coverage and exact counts:**

| Run | Configs | Sets (singles + pairs) | Pass | Fail, diagonal readout | Fail, non-commuting only |
|---|---|---|---|---|---|
| PR169 vector at all 3 sources, k=(0,0) | **all 2,380 classes** | 17,566,780 | **0** | **17,566,780** | 0 |
| k=(1,0) and (2,7) | first 20 classes | identical counts and leaks to k=(0,0) | 0 | all | 0 |
| Variant [0,0,0] | first 432 classes | 3,188,592 | 0 | all | 0 |
| Variant [1,2,3] | first 417 classes | 3,077,877 | 0 | all | 0 |
| Variant [7,6,5] | first 447 classes | 3,299,307 | 0 | all | 0 |
| Variant [0,3,7] | first 471 classes | 3,476,451 | 0 | all | 0 |
| Variant [4,4,4] | first 430 classes | 3,173,830 | 0 | all | 0 |

The variants are capped at 25 s each, so only the stated prefixes of the class list were covered.

**Leak magnitudes (PR169 vector, all classes).** The trace distance between the codewords' reduced states is exactly |S−Σ|/121, where S−Σ = {c−s}:

| Leak | Sets |
|---|---|
| 3/121 | 287,980 (all singles) |
| 4/121 | 7,260 |
| 5/121 | 849,420 |
| 6/121 | 16,422,120 |

The max is 6/121 = 0.04959. The cross-term trace norm is 0 everywhere. In 60 classes, 484 off-diagonal compatible state pairs exist, but none survive into the cross term.

**Why (derived).** In the labeled lift, any two distinct translated states differ on at least 3 charts. Same g, A vs B: the 3 sources. Different g: at least 4. So for |S| ≤ 2 the reduced states are diagonal mixtures over g. ρ_S^A ≠ ρ_S^B as soon as some translate puts a source inside S, because the labeled withdrawals there differ. The fraction of such g is |S−Σ|/121. This is the multi-source version of the earlier single-source E2 result (|S|/121).

## 3. E1 vs labeled, same histories
| | E1 (relabeling superposition, supplied) | Labeled Z₁₁×Z₁₁ momentum lift (supplied Hilbert space, native symmetry) |
|---|---|---|
| Singles + pairs passing, all 2,380 classes | **17,566,780 / 17,566,780** | **0 / 17,566,780** |
| Failure readout | none | classical incidence (diagonal) |
| Leak | 0 | 3/121 to 6/121 |

The only difference between the columns is whether leaf identities are symmetrized away. The labeled withdrawals are always visible to a chart that holds them. Hiding them requires forgetting labels, and that is the E1 assumption. **The E1 lift was doing the work.**

## 4. Derived vs supplied
**DERIVED:**
- Formula 1.1 and L4 (pair-mixed).
- The scope counterexamples.
- The labeled-lift leak law |S−Σ|/121 and its exhaustive counts.
- Translation covariance.
- Legality of every edit (`src/pr169_replay.py` L45 and L92–94; `src/pr169_RESULT.md` L32).
- Minimal vectors (`minimal_vectors.json` from `src/pr169_verify.py`).

**SUPPLIED:**
- Incidences as qubits.
- Coherent superpositions: relabeling superposition for E1, momentum superposition for the labeled lift.
- Erasure as partial trace, with KL over all operators.
- Repeating the same vector at three sources.

## 5. Controls (rerun)
`kl_checker.py` → `controls.out.json`, byte-identical in content to the previous runs:
- Coherent XOR fails full KL and is non-commuting-only on singles.
- 3-bit repetition fails.
- [[4,2,2]] has 0/4 single failures and fails 6/6 pairs.
- Cleve–Gottesman–Lo qutrit has 0/3 single failures and fails 3/3 pairs.

## 6. Status ledger
| Claim | Status |
|---|---|
| Formula 1.1 and L4 (pair-mixed worlds) | DERIVED (proof plus 319,902 exact entrywise checks) |
| Full-profile necessity outside pair-mixed | FALSE (3 counterexamples) |
| 3-source PR169 E1 pass on all singles and pairs | DERIVED **within the supplied E1 lift** (upgraded from PARTIAL) |
| Labeled momentum lift fails all singles and pairs, leak \|S−Σ\|/121 | DERIVED (exact, all 2,380 classes) |
| "E1 relabeling is what provides protection" | DERIVED (same histories, only lift differs) |
| Protection from the labeled chart model plus native symmetry alone | NOT_DERIVED (no evidence; the labeled lift fails) |
| Structure = permutation-invariant / threshold-type code | KNOWN |
| Physical bridge | NOT_DERIVED |
| scientific_breakthrough | false |

## 7. Prior art credited
- Knill–Laflamme 1997.
- Calderbank–Shor 1996 and Steane 1996 (CSS).
- Gottesman 1997/1998 (stabilizer; qudit Weyl–Heisenberg/Fourier).
- Kitaev 2003.
- Cleve–Gottesman–Lo 1999.
- Shamir 1979 and Blakley 1979.
- Rao 1947 and Delsarte 1973 (orthogonal arrays / dual distance).
- Permutation-invariant codes: Ruskai 2000; Pollatsek–Ruskai 2004; Ouyang 2014.
- Method of types / symmetric (Dicke-type) states: Csiszár–Körner.
- Schumacher–Westmoreland 2002.
- Bény–Oreshkov 2010.
- Uhlmann 1976.

The L4 computation is a standard double-coset / type-class counting argument. This is re-derivation in the model's vocabulary, not a novelty claim.

## 8. Next step (if wanted)
The honest open question is whether the model has any **native reason to forget leaf labels**: a rule that makes leaf identity unobservable, as the unlabeled "pair-work"/overlap view S3 suggests. If such a rule can be derived from the chart model itself, the E1 protection would stop being purely supplied. If not, this line closes as "known QEC structure, available only under a supplied symmetrization."

## Files
- `l4_proof_check.py`, `.out.json`, `.log`
- `labeled_lift.py`
- `labeled_pr169.jsonl` and `.log` (one line per class; 450 class lines appear twice from an overlapping restart; every duplicate was checked identical and the summary deduplicates by index)
- `labeled_variants.jsonl`, `.log`
- `covariance.out.json`
- `kl_checker.py`, `controls.out.json`
- `kl_criterion.py`, `minimal_vectors.json`
- `src/`
