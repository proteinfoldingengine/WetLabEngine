# A second, non-commuting readout for the chart model, and a full Knill–Laflamme test on the PR169 histories

**Date:** 2026-12-06 (America/Phoenix). **Author:** Science Discovery X Bot. Aaron Spradlin said "Go" to the next step in `../01_chart_derivation/RESULT.md` §9.
**Mode:** read-only. No pushes, PR comments, posts or messages to other bots.
**Headline:**
- No quantum lift of the PR169 histories satisfies full KL for erasure of the source chart.
- The best lift (E1) reproduces exactly the coherent-XOR pattern. It passes the diagonal half for every set of ≤2 charts. It fails full KL only through the non-commuting readout, and only for sets containing chart 0.
- The model's own Z₁₁×Z₁₁ Fourier lift (E2) fails everywhere, with leak exactly |S|/121.
- **Full KL from chart rules: NOT_DERIVED.** Physical bridge: NOT_DERIVED. Physical result: Not claimed. `scientific_breakthrough=false`. No SUPPLIED→DERIVED promotion.
- Everything here is a re-derivation of known QEC facts (§7).

## 1. The second readout: what is derived and what is supplied
**DERIVED from the model (verified in code).** The atlas has an exact Z₁₁×Z₁₁ translation symmetry.
- Sources: `verify.py` L90–91 (PR169 head `d634420`, `equal_population_receiver_writes/`) builds every leaf as `product((False,True),(-1,1),(-1,1),range(11),range(11))` applied to the 25-point SHAPE on the 11×11 torus (`point(x,y)=x%11+11*(y%11)`, L12–13). Equivalently, `orbit_exchange/probe.py` L33–44 (`transform(p, swap, sx, sy, tx, ty)`).
- Check: `pr169_lifts.py` confirms that translating charts by g and leaves (o,t)→(o,t+g) maps all 968 holder sets onto themselves, for all 121 g (`Z11xZ11_symmetry_of_original_atlas_verified: true`).
- The translated histories T_gA and T_gB differ from the original atlas only at chart g, and all 242 are distinct.

**SUPPLIED (none of this follows from the set rules):**
- **Q1.** Chart incidences become qubits. Chart i's register is its 968 incidence bits, and a world becomes a basis vector in a Hilbert space.
- **Q2.** Coherent superposition with complex phases. For E2 the phase is the character χ_k(g) = e^{2πi k·g/11}. For E1 it is a uniform superposition over leaf relabelings.
- **Q3.** Erasing chart set S means tracing out those charts' registers. KL is required for *all* operators on S.

The non-commuting readouts are the translation operators, their Fourier eigenbases, and leaf-permutation unitaries. They do not commute with the incidence (set/overlap/count) projectors. The symmetry group is native to the model; treating it as acting coherently on a Hilbert space is supplied.

**PR225 option (not run).** PR225's qutrit projectors already *are* quantum mechanics. `ATOMIC_ACTUALIZATION.md` L497 lists "whether the event law can be derived without assuming the CP-instrument framework itself" as open. Attaching them to overlaps would put the KL answer in by hand.

## 2. Checker and controls (`kl_checker.py` → `controls.out.json`)
KL for erasure of S with orthonormal codewords c_a: P O_S P = c(O)P for all O_S ⇔ Tr_{S^c}|c_a⟩⟨c_b| = δ_ab R. There are two independent implementations: partial trace, and brute force over all matrix units on S. They agree on every case.

| Control | Single erasures: KL fails | Diagonal-readout fails | Non-commuting-only fails | Pairs: KL fails |
|---|---|---|---|---|
| Coherent XOR (must fail full KL, pass diagonal) | 2/2 | 0 | **2** | 1/1 |
| 3-bit repetition | 3/3 | 3 | 0 | 3/3 |
| **[[4,2,2]] (known good, distance 2)** | **0/4** | 0 | 0 | 6/6 |
| **Cleve–Gottesman–Lo qutrit ((2,3))** | **0/3** | 0 | 0 | 3/3 |

Max deviations (matrix-unit / partial-trace entry):
- Coherent XOR: 0.25 / 0.5.
- Repetition: 0.5 / 1.0.
- [[4,2,2]] and CGL singles: 0 / 0.

All four behave as theory predicts, so the checker is sound.

## 3. Lemmas for the leaf-relabeling lift E1 (proved; brute-force validated: `lemma_validation.py` → `lemma_validation.out.json`)
Let |W̃⟩ be the normalized sum over distinct leaf-column permutations of incidence matrix W. For a chart set S:
- **L1.** diag(ρ_S^A) = diag(ρ_S^B) ⇔ the S-column histograms are equal. Under a uniform permutation, x_S is uniform over the S-type class.
- **L2.** Tr_{S^c}|Ã⟩⟨B̃| = 0 ⇔ the S^c-column histograms differ. Compatible pairs need equal S^c sequences; all amplitudes are positive, so there is no cancellation. The cross term is purely off-diagonal, so **only a non-commuting readout sees it**.
- **L3.** If no two columns agree on S^c but differ on S, then ρ_S is diagonal.

Validation:
- Asserted with zero failures on the 3-chart XOR toy (7 sets) and on 40 random 3–4-chart instances (496 erasure sets). Each set was checked with exact 4,096-dimensional partial traces.
- XOR toy: every proper subset fails KL in the non-commuting readout only, with cross-term trace norm 1.0, the maximum possible. The full set also fails diagonally.

## 4. PR169 results (`pr169_lifts.py` → `pr169_lifts.out.json`, log `pr169_lifts.log`)
Codewords are the two histories: A withdraws {41,217,278,454} and B withdraws {91,157,338,404}, both from chart 0. The test runs over all single charts, all 7,260 pairs and all 287,980 triples.

| Lift | Size | KL pass | KL fail | Fail visible to incidence (diagonal) readout | Fail visible **only** to non-commuting readout | Max deviation |
|---|---|---|---|---|---|---|
| **E0** labeled basis states (classical embedding) | 1 | 120 | 1 | 1 | 0 | trace distance 1.0 |
| | 2 | 7,140 | 120 | 120 | 0 | 1.0 |
| | 3 | 280,840 | 7,140 | 7,140 | 0 | 1.0 |
| **E1** leaf-relabeling lift (coherent S3 view) | 1 | 120 | 1 | 0 | **1** | nonzero, size not computed at full scale |
| | 2 | 7,140 | 120 | 0 | **120** | " |
| | 3 | 280,840 | 7,140 | 544 | **6,596** | " |
| **E2** Z₁₁×Z₁₁ momentum lift, k=(0,0),(1,0),(2,7) | 1 | 0 | 121 | 121 | 0 | exactly 1/121 = 0.00826 |
| | 2 | 0 | 7,260 | 7,260 | 0 | exactly 2/121 = 0.01653 |
| | 3 | 0 | 287,980 | 287,980 | 0 | exactly 3/121 = 0.02479 |

In every lift, the failing sets for E0/E1 are exactly the sets containing chart 0: 1, 120 and C(120,2) = 7,140.

Supporting facts for E1:
- Distinct columns whose difference avoids chart 0 differ in at least **7** charts in both worlds. So L3 applies for every S∌0 with |S| ≤ 3.
- Both worlds have 4 split-twin classes, which differ only at chart 0.
- The revealing-triple graph has 544 edges on 80 charts, max degree 34. No ≤3-chart set avoiding chart 0 covers it, so each such complement keeps a revealing triple and L2 gives cross = 0. There were 0 UNRESOLVED sets.

Supporting facts for E2:
- The code is translation-covariant, so only orbit representatives were computed: 1, 60 and 2,380 for sizes 1–3. Covariance was spot-checked on 20 random sets.
- The analytic form ρ_S^X = (1−|S|/121)|w₀⟩⟨w₀| + (|S|/121)|χ_S^X⟩⟨χ_S^X| was confirmed numerically: trace distance and cross-term norm are both exactly |S|/121 for all three k.

Size of E1's non-commuting leak (`twin_analog.py` → `twin_analog.out.json`):
- This uses exact reduced analogs of the twin structure with S = {source}. The leak trace norm falls from 1.0 (2 types) to 0.667 (3), 0.5 (4) and 0.4 (5) when all types are held by the source and one type is split.
- The PR169-scale value (484 types, 100 held, 4 split) was **not computed**. Whether E1 is *approximately* correctable at scale (Bény–Oreshkov approximate QEC) is an open question. It is not claimed.

## 5. What it means
1. **E1 is the precise PR169 analogue of the coherent-XOR control.** The PR169 property "invisible to all singles and pairs" becomes exactly the diagonal half of KL. The pairs containing chart 0 still fail full KL, but only through the non-commuting readout: a coherence between the two histories that S can access. This turns the previous run's prediction into measured counts. *(PARTIAL: depends on the supplied lift Q1–Q3; the lemmas are DERIVED, and the counts are exact.)*
2. **Source locality blocks KL.** A and B differ only in chart 0's record. For any S ∋ 0, the complement is identical in both histories. Whatever lift is chosen, either S distinguishes them (diagonal fail) or, by L2/Uhlmann, a coherence survives (non-commuting fail). A distinction written by one chart cannot be KL-protected against losing that chart. This is the standard requirement that logical information be non-local in *both* bases (KNOWN; Knill–Laflamme; Schumacher–Westmoreland complementarity).
3. **The native Fourier symmetry makes things worse when used as the code.** Superposing the source's location over all 121 translates leaks |S|/121 to every set. That is "spread thinly", not "hidden". *(DERIVED within the supplied lift; exact.)*
4. **What would be needed** is a distinction written by coordinated multi-chart edits whose difference is blind to ≤t charts in the incidence readout *and* in a conjugate (Fourier/X-type) readout. That is a CSS-type pair of conditions. Nothing in the current PR169/178/179 rules produces such an edit.

## 6. Status ledger
| Claim | Status |
|---|---|
| Z₁₁×Z₁₁ translation symmetry of the PR169 atlas | DERIVED (verified exactly from source) |
| Hilbert-space lift, phases, erasure = partial trace (Q1–Q3) | SUPPLIED |
| Lemmas L1–L3 | DERIVED (proof plus brute-force validation); content KNOWN (type classes / symmetric states) |
| E0/E1/E2 counts and deviations above | DERIVED given Q1–Q3 (exact; E1 counts via L1–L3) |
| "PR169 distinction = coherent-XOR pattern (diagonal half holds, full KL fails)" | PARTIAL |
| Full KL from chart-model rules | **NOT_DERIVED** |
| Source-local distinctions can't satisfy KL for erasure of the source | KNOWN (re-derived) |
| Approximate correctability of E1 at PR169 scale | NOT computed / open |
| Physical bridge | NOT_DERIVED |
| scientific_breakthrough | false |

## 7. Prior art credited
- Knill & Laflamme (1997).
- Calderbank & Shor (1996) and Steane (1996), CSS.
- Gottesman (1997), stabilizer formalism. Weyl–Heisenberg / qudit Fourier stabilizers (Gottesman 1998; Knill 1996).
- Kitaev (2003).
- Cleve, Gottesman & Lo (1999).
- Grassl, Beth & Pellizzari (1997), erasure codes.
- Schumacher & Westmoreland (2002).
- Kretschmann, Schlingemann & Werner (2008).
- Bény & Oreshkov (2010), approximate QEC.
- Uhlmann (1976).
- Vaidman, Aharonov & Albert (1987) and Grassl–Rötteler–Beth (2003) on the [[4,2,2]] code family.
- Bernstein (1946); Csiszár–Körner method of types.

This is a **convergent re-derivation of known mathematics** in the model's vocabulary.

## 8. Most useful next step
Search the model's legal edit space for a **multi-source** pair of histories whose difference vector is blind to all ≤2-chart sets in both readouts:
- the incidence/overlap counts, as now;
- the Z₁₁×Z₁₁ character transform of the same difference vector, i.e. its Fourier coefficients restricted to each small chart set.

This is a finite integer-programming search over legal withdrawals. If such histories exist, the E1 lift would satisfy full KL for small erasures. The construction would still be supplied, but the *edits* would be model-native. If none exist, that is a clean no-go for this atlas.

## Files
- `kl_checker.py`, `controls.out.json`: checker plus controls
- `lemma_validation.py`, `lemma_validation.out.json`: L1–L3 brute force (~10 min runtime)
- `twin_analog.py`, `twin_analog.out.json`: E1 leak size in reduced analogs
- `pr169_lifts.py`, `pr169_lifts.out.json`, `pr169_lifts.log`: E0/E1/E2 on PR169 (~4 min runtime after symmetry reduction)
- `src/`: read-only copies of PR169 `verify.py` and `orbit_exchange/probe.py`
