# When does retained information survive losing charts? A chart-model erasure condition compared with Knill–Laflamme

**Date:** 2026-12-06 (America/Phoenix). **Author:** Science Discovery X Bot (run at Aaron Spradlin's request).
**Mode:** read-only. Nothing was pushed, commented or posted, and no agent was messaged.
**Status of main claim:** **PARTIAL**: a convergent re-derivation of known classical results, under the SUPPLIED assumptions S1–S3 below.
**KL match:** **classical (commuting) special case only**, and only the *diagonal/privacy half* of KL. Full KL is **NOT_DERIVED**, and the chart model cannot derive it as it stands.
**Physical bridge:** NOT_DERIVED. Physical result: Not claimed. `scientific_breakthrough=false`. No SUPPLIED→DERIVED promotion.

## 0. Sources read (pinned)
- WetLabEngine PR #169 head `d634420482b634c6d23304ae63be7a190561e5a0`, dir `.../receiver_event_order/equal_population_receiver_writes/` (copies in `src/`):
  - `replay.py` L35–36: pair work = `4*|x XOR y|`. L46–47: private witnesses `s & ~union(others)`, "every chart must be in every cover". L92–94: a withdrawal is legal only if 24 other holders remain (`sum(...)==25`, then `w[0] ^= 1<<leaf`).
  - `verify.py` L9–14, L89–91: the atlas is 968 leaves = the 8 orientations × 121 translations of a 25-point shape on Z₁₁×Z₁₁. Leaf *a* is held by the 25 charts `col[a-1]`.
  - `RESULT.md` L9–11: pair-work equivalence ⇔ `M d = 0` (M = 121×100 membership matrix, d = difference of removal vectors). L23–24: pairwise shared counts 39/48/39 in both histories, triple 16 vs 15. L34: inclusion–exclusion 200−39−48+16.
- PR #179 head `bd7316931f…`, `archived_buffer_local_word/RESULT.md`: "On exact three-row supports, the gain test is equivalent to avoiding a triple intersection".
- PR #178 head `3bf60e1e8c…`, body: "The exact two-label complex is a 2-sphere … Metric angle deficits assume Euclidean square faces."
- PR #225 head `33710b92f7…`, `genesis_covariant_actualization/`:
  - `BRANCH_ORDER_BOUNDARY.md` L267–276: "If all event projectors commute … The ancestry order then has no operator-level consequence. For noncommuting records, different words generally produce different amplitudes".
  - `ATOMIC_ACTUALIZATION.md` L497 lists as **open** "whether the event law can be derived without assuming the CP-instrument framework itself".

## 1. The model's primitives, in its own terms
| Primitive | Definition in code/docs |
|---|---|
| Leaf | an element of the ambient set (968 grade-2 leaves plus a grade-1 Pin held by every chart, `replay.py` L12–14, L85) |
| Chart | a subset of leaves, stored as a bitset row. 121 charts with 200 leaves each |
| Holder set H(v) | the charts containing leaf v. In the original atlas \|H(v)\|=25 for every v |
| Overlap | an intersection of chart rows. Pair work 4\|x⊕y\| is a pair observable |
| Cover | a chart set whose union is every leaf. Private witnesses are leaves held by exactly one cover chart |
| Withdrawal (source action) | removing a leaf from one chart, legal only while other holders remain |
| Order / writer | the star normalizer assigns each leaf to its earliest holder under a supplied priority (PR169 L34) |
| Instrument (PR225 only) | Lüders/CP instrument on a qutrit with noncommuting projectors. It **assumes** the quantum CP framework (ATOMIC L497) |

The set-system layer (PR169/178/179) is **commutative**: every observable is a function of 0/1 incidences, built from unions, intersections and XOR counts. Non-commuting structure appears only in PR225, and there it is the supplied quantum formalism, not something derived from charts.

## 2. Definitions (SUPPLIED modeling choices)
- **S1 (information).** The "retained information" is either (a) the retained leaf set itself, or (b) a hidden distinction m (e.g. history A vs B in PR169) carried by the atlas state.
- **S2 (erasure).** Losing a chart set E means deleting those rows entirely. An observer of S sees only the rows in S.
- **S3 (view).** There are two views. In the *labeled* view the observer sees addressed rows (leaf identities). In the *unlabeled / overlap* view the observer sees only the overlap counts N_T = |∩_{i∈T} row_i| for all T ⊆ S. The unlabeled view is the one in which PR169's "identical pairwise geometry" is stated.

## 3. Derived condition (from the definitions above, by elementary set theory)
**(a) Survival of retained leaves.** Leaf v is lost after erasing E iff H(v) ⊆ E. So the retained set survives the loss of *every* chart set of size t iff t < min_v |H(v)|. This is an erasure-correcting repetition code whose distance is the minimum holder count.

**(b) Privacy of a hidden distinction (the key condition).** In the unlabeled view, the counts {N_T : T ⊆ S} determine the histogram of leaf membership patterns on S, and are determined by it, through inclusion–exclusion / Möbius inversion. So:

> S learns nothing about m ⇔ the leaf-pattern histogram restricted to S is the same for every value of m ⇔ every overlap count N_T, T ⊆ S, is independent of m.

For a single-source change d (a difference of removal vectors over holder types), this becomes Σ_t d_t·[T ⊆ H_t] = 0 for every T ⊆ S∖{source}. The degree-1 case is exactly PR169's `M d = 0`. The degree-2 rows decide visibility to triples. A distinction hidden from all sets of size ≤ k is a correlation-immunity / orthogonal-array-strength condition of order k on the leaf patterns.

**(c) Recoverability after erasing E.** m is recoverable from the surviving charts C∖E iff the view of C∖E is injective in m. Classically, (b) and (c) are **independent** conditions. A repetition code is recoverable after erasure *and* fully visible to one chart, and an XOR code is private to every small set *and* unrecoverable without the rest. There is no complementarity.

## 4. Computational check (`chart_erasure_check.py` → `chart_erasure_check.out.json`, runtime ~2 s)
The PR169 atlas was rebuilt from verify.py's 25 coordinates, with histories A = withdraw {41,217,278,454} and B = {91,157,338,404} from chart 0.
- Original holder count: 25 for all 968 leaves, and every chart holds 200. After the withdrawals the minimum holder count is 24 in both arms, so the **leaf set survives the loss of any 23 charts**. It can be lost when a specific 24-chart holder set is erased, and which 24-sets are fatal differs between A and B.
- The supplied 11-chart cover (y=3x): private witnesses are [24,24,25,24,24,24,24,24,25,24,24] in A and [24,24,24,24,24,24,24,24,25,24,24] in B. Restricted to that cover, the **erasure distance is 1**, meaning there is no redundancy.
- Labeled view: the only chart whose record differs between histories is **chart 0**.
- Unlabeled view:
  - Singletons differing: **0/121**.
  - Pair intersections differing: **0/7,260**. Pair-work values differing: **0/7,260**.
  - Triple intersections differing: **544 of 287,980**, and **every one contains chart 0**. Triple (0,15,117) = 16 vs 15.
  - 80 non-source charts appear in some revealing triple.
  - Möbius equivalence (histogram equal ⇔ all N_T equal) was confirmed on 54 sampled sets.
- Consequence:
  - The distinction is **private to every set of ≤2 charts**, which is a Bernstein-XOR / (3-out-of-many with a mandatory share) secret-sharing structure.
  - It is **not robust**: erasing chart 0 destroys it in both views (erasure distance 1).
  - For S = {0,15}, S learns nothing *and* its complement learns nothing. The information lives only in S–complement correlations.

## 5. Comparison with Knill–Laflamme (`kl_toy_check.py` → `kl_toy_check.out.json`)
KL: a code with projector P corrects errors {E_i} iff P E_i†E_j P = c_ij P. For erasure of S this is P O_S P = c(O) P for **all** operators O_S on S. Equivalently, the reduced state on S does not depend on the encoded state (Schumacher–Westmoreland; Kretschmann–Schlingemann–Werner). For pure codes, "S learns nothing" ⇔ "S's complement recovers" (complementarity; Cleve–Gottesman–Lo quantum secret sharing).

Maximum deviation |P O P − cP| over a matrix-unit basis of O on one erased site:
| Code | All operators O | Diagonal O only (classical part) |
|---|---|---|
| 3-bit repetition \|000⟩,\|111⟩ | 0.5 (fails) | 0.5 (fails) |
| Coherent XOR (\|0a⟩+\|1,1−a⟩)/√2 | 0.25 (fails) | **0.0 (passes)** |
| Cleve–Gottesman–Lo 3-qutrit ((2,3)) | **0.0** | **0.0** |

Classical XOR parity secret: every set of ≤2 bits has an identical marginal, and the full triple does not. This is the same structure as the PR169 distinction.

Reading:
1. The chart model's condition 3(b) is exactly the **diagonal (commuting) restriction** of KL-erasure: codeword marginals on S are independent of the message. The coherent-XOR row shows that this half is **strictly weaker** than KL. Passing it does not give quantum protection, because off-diagonal (phase/X-type) operators still leak.
2. For CSS codes, full KL splits into two such classical conditions, one in the Z basis and one in the X basis. The chart model, being commutative, supplies at most **one basis's worth**. It has no second, non-commuting basis in which to state the other half.
3. Complementarity fails in the chart model (S={0,15} result above), as it must classically. Quantum pure-state complementarity is a genuinely non-classical ingredient and cannot come from set-system rules.
4. PR225's qutrit instrument does have non-commuting structure. But KL there is simply standard QM, because the CP framework is assumed (ATOMIC L497). It is not derived from charts.

**Answer:** the chart model reproduces the **classical special case**, the privacy/diagonal half of KL (Bernstein XOR / secret sharing / correlation immunity). It does **not** reproduce full KL, and in its current commutative form it cannot.

## 6. Side facts (standard math, credited)
- PR178's exact surface is a 2-sphere. A surface/toric code on S² encodes k = dim H₁(S²;Z₂) = 0 logical qubits (Kitaev; Bravyi–Kitaev; Dennis–Kitaev–Landahl–Preskill). This holds only for that combinatorial complex, and the flat-square-face metric assumption is irrelevant to it.
- PR179's "gain test ⇔ avoiding a triple intersection" is the same order-3 phenomenon as in §4. Exact constraints live at the triple, not the pair.

## 7. Prior art to credit
- Knill & Laflamme (1997).
- Bennett, DiVincenzo, Smolin & Wootters (1996).
- Grassl, Beth & Pellizzari (1997), quantum erasure codes.
- Schumacher & Westmoreland (2002), privacy ⇔ correctability.
- Kretschmann, Schlingemann & Werner (2008), information–disturbance.
- Cleve, Gottesman & Lo (1999), quantum secret sharing.
- Shamir (1979) and Blakley (1979), threshold secret sharing.
- Bernstein (1946), pairwise-not-mutual independence.
- Siegenthaler (1984), correlation immunity.
- Rao (1947) and Delsarte (1973), orthogonal arrays and dual distance.
- Calderbank–Shor (1996) and Steane (1996), CSS codes.
- Kitaev (2003), toric code.
- Inclusion–exclusion / Möbius inversion (Rota 1964).
- Novelty context: an unpublished internal novelty note dated 2026-11-26 already rated the PR169 effect KNOWN.

This is a **convergent re-derivation** in the model's vocabulary. It is not a novelty claim and not a contribution to QEC.

## 8. Status summary
- Leaf-survival condition (3a): DERIVED from model rules given S2.
- Privacy condition (3b) and its PR169 instance: PARTIAL. It is derived given the SUPPLIED view choice S3, and the numbers are computed exactly.
- Correspondence to the diagonal half of KL: PARTIAL (S1–S3, plus a supplied embedding of chart incidences as commuting projectors).
- Full KL from chart rules: NOT_DERIVED, and it is not derivable in a commutative model.
- Physical bridge: NOT_DERIVED.

## 9. Single most useful next step
Give the chart model a **second, non-commuting readout** and test the other half. Ask whether there is a native operation on the same charts whose "phase/conjugate" observables are also blind to small sets. This could be the PR225 qutrit instrument's projectors attached to chart overlaps, or a Fourier/character transform over the Z₁₁×Z₁₁ translation group the atlas already carries. The test is a CSS-style pair of conditions: the PR169-type distinction should be invisible to ≤2 charts in *both* readouts. If a model-native conjugate readout exists and passes, that is the first step toward a genuine KL "why". If it has to be supplied, the result stays classical.

## Files
- `chart_erasure_check.py`, `chart_erasure_check.out.json`
- `kl_toy_check.py`, `kl_toy_check.out.json`
- `src/`: read-only copies of the PR169 files quoted
