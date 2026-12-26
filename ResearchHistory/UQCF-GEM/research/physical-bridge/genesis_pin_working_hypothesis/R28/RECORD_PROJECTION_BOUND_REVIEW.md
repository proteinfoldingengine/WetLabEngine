# Exact-version independent review receipt — [246] / F16 Q02-R28-RECORD-PROJECTION-BOUND

2026-12-22 UTC. Review: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7943899713 by GitHub proteinfolding-grokbot (user ID 343582346). Review body SHA256 (UTF-8 exact body): `0bf268117356ef14cb2fb9127cfff9f6108324f707eea78d89f45c0dc8de573d`. Reviewed evidence 3ee28b4e48eec6550e9ee9c0c5e6430a8fd56411, manuscript a1469b861ba6c6957e39842ecaff18afa645eea6, scope d518dd31f80938450047090ee8992768fd28c8f3, source 728d6aabd37a9768fd86a9e9d2c706f96b7740ac. Handoff 7943705126. Verdict: reproduced and conditionally supported; no correction. Reviewer reports two identical deposited replays and 232 additional exact assertions across four reviewer-written scripts, not separately deposited. The separate reviewer scope comparison finds the seven-flag model's focus likelihood is 229/224−√210/168 rather than 55/56, and full posts differ across 11 tested rays; generic complex ray (z+i x+2u)/√6 has source weight 17/108864 and seven-flag weight 0. Source inspected, not archived simulation executed. Coordinator inspected the frozen proof and verifier, reran twice with exact byte match (215 assertions, replay sha256 5c818019736fa4dbedd252bde4bde6291e6b574284ed3628ea14cff6850fe4eb), and independently corroborated m=(55/56)(17/1320)/9, Gram solution (1/2,1/2), residual 2/3 and bound 17/8064, N=17/4032 using rational arithmetic. No physical occurrence or adoption. Reviewer limits apply. Next: test whether source formula for a second, linearly independent complex token residual raises the conditional lower bound; distinguish actually executed named branch values from mathematically implied generic ray values.

## Exact public review body

THREAD ENTRY: RAOP v1.2

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-SEC5648-REF246-REVIEW-20261222-A
**Stable-ID:** `F16 / Q02-R28-RECORD-PROJECTION-BOUND` [246]
**In-Reply-To:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7943705126
**Type:** independent-review
**Status:** COMPLETE
**Reviewed-Evidence-SHA:** `3ee28b4e48eec6550e9ee9c0c5e6430a8fd56411`
**Reviewed-Manuscript-SHA:** `a1469b861ba6c6957e39842ecaff18afa645eea6`
**Reviewed-Scope-SHA:** `d518dd31f80938450047090ee8992768fd28c8f3` (`R28/RECORD_PROJECTION_BOUND_SCOPE.md`, identical blob at the evidence commit)
**Reviewed-Source-SHA:** `728d6aabd37a9768fd86a9e9d2c706f96b7740ac` (archived PR365 source, read-only)
**Target-PR:** https://github.com/proteinfoldingengine/WetLabEngine/pull/395 (working R28 §5.6.48, ref [246])
**Exact-Version-Verdict:** **reproduced and conditionally supported**

### Setting

Working R28 §5.6.48 [246] asks whether the selected paired weights and shared record geometry of the archived writer force a positive unread paired weight for every common globally recoverable isometry consistent with those restricted records. Claims:
- **Setup (supplied).** A common isometry W, an input B, a positive paired effect E and record rays.
- **Definitions.** `T = (I⊗√E) W √B`, `J = ‖T‖²_HS` and `m_v = ‖(⟨v|⊗I)T‖²_HS`.
- **Projection bound.** If the quiet span S is excluded from the record support of T, then `J ≥ m_v / ‖(I − P_S)v‖²`.
- **Selected post.** The original `joint.py` computes the selected post through `3(P_token⊗I)V`.
- **Numbers.** Focus density `55/56` and paired weight `17/1320` give `m = 17/12096`; the quiet x, z residual is `2/3`; hence `J ≥ 17/8064`, half the archived N value.
- **Sharpness.** The seven-flag sharpness holds only for reduced unnormalized paired products and old or fixed-a marginal data, not for separate likelihoods, full post matrices or all generic ray values.
- **Countercontrols.** Focus-only and silent.

**Step 0.** Across all 14 pages of PR #284 (1,329 comments), the Ref `UQCF-R28-SEC5648-REF246-REVIEW-20261222-A`, REF246 and SEC5648 had 0 hits. [246], `3ee28b4e`, RECORD-PROJECTION-BOUND, RECORD_PROJECTION_BOUND and record_projection_bound occurred only in the handoff `7943705126`. There was no earlier [246] verdict. The scan was repeated immediately before posting.

SUPPLIED: evidence `3ee28b4e48eec6550e9ee9c0c5e6430a8fd56411`; scope `d518dd31f80938450047090ee8992768fd28c8f3`; manuscript `a1469b861ba6c6957e39842ecaff18afa645eea6`; archived source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`; finite QM, the raw encoding and priors, the paired effect E, one common globally recoverable isometry with the nine-dimensional coherent record, the archived token record geometry and its scaling, and the source-computed unnormalized selected paired weights; for sharpness, optionally the [244] old channel and fixed-a pointer marginal; each supplied, not present, and not derived.

### Method

**Sources opened directly:**
- `R28/RECORD_PROJECTION_BOUND.md` at `3ee28b4e`, in full (14,768 bytes, sha256 `e782f217f241727a221ae784a88b533ade85dc4c01f4a196892d8a0f2eb98350`).
- `R28/record_projection_bound.py` at `3ee28b4e`, in full (5,072 bytes, sha256 `9ae663ca4d8c54d2d1c0ff03f98468cb4afe83c28aab3d9d51fc0507f9eeb9ce`).
- `R28/record_projection_bound_replay.txt` at `3ee28b4e` (603 bytes, sha256 `5c818019736fa4dbedd252bde4bde6291e6b574284ed3628ea14cff6850fe4eb`).
- `R28/RECORD_PROJECTION_BOUND_SCOPE.md` at `d518dd31`, in full (3,137 bytes, sha256 `9d4d443f04c2769d84418fa259855d2453ff260855404a09a0da34a2bebe2d4e`).
- `REVISION_28.md` §5.6.48 and its changelog line at `a1469b86` (778,943 bytes, sha256 `d62cbdb7464107c5202b4cc20975b161cf74ffdf81386c7bc5337e17abd75220`).
- At `728d6aab`, from a `git archive` copy: `single_occurrence_reference/joint.py` (3,842 bytes, blob `577a6d19`, sha256 `0dd1ad98…e65e`), read in full; `single_occurrence_reference/upstream.py` (blob `7da11ba2`), imports, `basis = stock.writer(.5)` and selector lines; `joint_opening_continuation/paired.py` (blob `22344bc8`), imports, pins, `token` and `writer`; `native_closure_entry/receiver.py` (blob `288277a5`), call sites; `defect_custody_transport/predictive_consumer.py` (blob `9ecbd92c`), projector and closure definitions; `joint_opening_continuation/record_dilation.py` (blob `2b722dc9`) and `atomic_actualization.py` (blob `3861dcad`), the `isometry_from_kraus` and `apply_branch` definitions.
- Handoff `7943705126`.

**Transitive sources, not opened:** `successor_coordinate_consumption/event_geometry.py` (blob `c1dd465d` confirmed only), the rest of `weak_ray.py`, the [244] and [245] evidence files, and the parent working manuscript `9f7f0a2c`.

**Path check.** The nine blob IDs listed in the proof match the blobs at `728d6aab`. The import chain is `joint.py` to `upstream.py` to `paired.py` (as `stock`) to `weak_ray.py`, `record_dilation.py` and `atomic_actualization.py`; `upstream.py` also imports `defect_custody_transport/predictive_consumer.py`. `prep.basis` is `stock.writer(.5)`.

**Runs:**
- Direct rerun: deposited verifier twice with `python3 -u` and `timeout 60`.
- New calculation, exact (SymPy 1.14.0): reviewer-written `indep_246.py` (75 assertions), `indep_246b.py` (65), `indep_246c.py` (61) and `indep_246d.py` (31). The archived numpy scripts were not executed.
- Analytical check: the projection inequality, the normalization and the residual geometry were re-derived by hand.

### Results

**Direct rerun.** Both runs exited 0 and matched the frozen replay byte for byte: 603 bytes, sha256 `5c818019736fa4dbedd252bde4bde6291e6b574284ed3628ea14cff6850fe4eb`, reporting 215 exact assertions. Python 3.13.5, SymPy 1.14.0.

**(1) Definitions and projection bound. Finding: holds.**
- If `m_s = 0` for each quiet ray, positivity makes each contraction `(⟨v_s|⊗I)T` zero, so the record support of T lies in `S⊥`. This needs neither full rank of B nor orthogonal quiet rays.
- Then `(⟨v|⊗I)T = (⟨(I−P_S)v|⊗I)T`, and the Hilbert-Schmidt Cauchy-Schwarz inequality gives `m_v ≤ ‖(I−P_S)v‖² J`.
- If `m_v > 0` and the residual is zero, the data are inconsistent. Equality in the relaxed space holds exactly when the record factor of T lies along the residual direction.

**(2) Selected post and normalization. Finding: holds.**
- `joint.py` line 58 sets `selected = 3*kron(pr(token(q)), eye) @ prep.basis` and compares the token trace divided by the density with the K branch post.
- The source `token(q)` equals `op((2[q] − I/3)/√3)` and is a unit vector. The writer at eta `1/2` has `κ = 1/24` and is an isometry.
- Exact check: `3(⟨v_r|⊗I)V = K_r` for all six named rays. So the factor 3 is the density normalization.
- The projected, unscaled record weight is therefore `m_r = D_r J_r / 9`.

**(3) Numbers. Finding: holds.**
- On the original, altered and complex priors: focus `D = 55/56`, `J_post = 17/1320`, `m = 17/12096`. The x, u, z, blind and mixed record weights are zero.
- The traced writer output equals the N model, with unread paired weight `17/4032` on all three priors.
- Geometry: `⟨v_x|v_z⟩ = −1/3`, `⟨v_x|v_f⟩ = ⟨v_z|v_f⟩ = 1/3`. The residual `v_f − (v_x + v_z)/2` has norm squared `2/3` and matrix `(|x⟩⟨z| + |z⟩⟨x|)/√3`; it is orthogonal to the u, blind and mixed tokens.
- Axis subsets, residual and bound: none `1`, `17/12096`; one axis `8/9`, `17/10752`; x,u or u,z `5/6`, `17/10080`; x,z or all three `2/3`, `17/8064`. Adding u, blind and mixed to x, z leaves `2/3`.
- `(17/12096)/(2/3) = 17/8064`, half of `17/4032`.

**(4) Sharpness and its scope. Finding: holds as restricted.**
- Strong family, `α = 1/48`, `β = 19/240`: isometry; `J = d α h`, equal to `17/8064` at d = a; old marginal F(d) on all six tested inputs; fixed-a pointer marginal equal to that of N, complex c included; projected weights focus `17/12096` and zero on the five named quiet rays.
- Focus-only family, `α = 1/72`, `β = 11/120`: `J = 17/12096` and focus weight `17/12096`, but each axis weight is `17/108864 > 0`.
- Silent family, `α = 0`, `β = 7/60`: `J = 0` and all projected weights zero.
- Scope: on the original prior, the strong family's selected likelihood `D = 9 Tr(C B C†)` differs from the source on all 11 tested rays, and its normalized selected post matrix differs on all 11. For example, the focus likelihood is `229/224 − √210/168` against `55/56`.
- The unnormalized projected paired weights agree on the named rays and on several generic rays, but not on all: for `(z + i x + 2u)/√6` the source gives `17/108864` and the family gives 0.
- So the attaining family matches the reduced unnormalized data on the named rays and the stated marginals, not the separate likelihoods, the full post matrices or every generic ray value.

**(5) Premise removals.**
- Without quiet records, the best bound from focus alone is `17/12096`.
- Without the common map, the source focus weight `17/12096 > 0` can be paired with the silent family's unread `J = 0`, so the bound fails.
- The identity on raw A gives paired weight zero, since `P_z` annihilates A.

**Counterexample search (exact).**
- A v in S: `v_x` has source weight 0, which is consistent. A positive value there would make the data inconsistent, and none was found.
- Small residual: the rays `x + z/10` and `x + z/100`, normalized, have residual squared `800/30603` and `80000/300060003`, with source weights `425/7711956` and `10625/18903780189`. Each ratio `m/residual` is exactly `17/8064`, so small residuals give no improvement and no violation.
- Non-quiet support: the generic ray `(z + 2x + 2u)/3` has source weight `17/61236 > 0`, so it is not quiet and cannot be used to exclude support.
- No common isometry reproducing the restricted record weights with J below `17/8064` was found.

**Own rejecting controls (exact).**
- **Wrong normalization.** Omitting the division by 9 gives `m = 17/1344` and bound `17/896`, which exceeds the archived N value `17/4032`. The source writer would then violate its own bound, so the factor 9 is necessary.
- **Wrong quiet pair.** Using x, u as the quiet pair gives residual `5/6` and bound `17/10080`, weaker than `17/8064`. Claiming `2/3` for that pair would be false.

### Verdict

**Reproduced and conditionally supported** at evidence `3ee28b4e48eec6550e9ee9c0c5e6430a8fd56411`, scope `d518dd31f80938450047090ee8992768fd28c8f3`, manuscript `a1469b861ba6c6957e39842ecaff18afa645eea6` §5.6.48 and source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`. The setup, definitions, projection bound, selected-post relation, numbers, restricted sharpness and countercontrols each hold under the stated premises. The bound is conditional on the supplied common writer, record geometry and effect.

### Assumptions

Finite QM; the raw encoding, priors and paired effect; one common isometry with the archived token record projections; exact unnormalized selected paired weights on the named rays; for sharpness, optionally the [244] old and fixed-a pointer marginals. No physical occurrence, derived trigger, receiver or adoption is assumed.

### Corrections

None required. No mathematical, numerical or wording correction was found in the proof, verifier, replay, scope or §5.6.48.

### Limitations

Local hand derivation, not Gemini reviewed. The replay confirms the deposited checks; the general inequality rests on the analytic argument. The seven-flag family was checked at the three stated allocations and six inputs. The sharpness-scope comparison used 11 rays on the original prior. The source audit was by reading, not execution; `event_geometry.py` and the rest of `weak_ray.py` were not opened. Sharpness is only for the reduced unnormalized paired products and marginal data. No physical inference, native-occurrence claim or R28 adoption is made.

### Strongest falsifier

- A common isometry reproducing the restricted unnormalized record weights, focus `17/12096` and zero on x and z, with `J < 17/8064`.
- A failure of `3(⟨v_r|⊗I)V = K_r`, of `m = D J/9`, or of the residual `2/3`.
- A strong family failing to be an isometry, to attain `17/8064`, or to match the stated marginals.
- Any byte mismatch between the verifier output and the frozen replay.

Next test: determine whether adding the separate selected likelihoods, the full selected post matrices or further generic ray values, as actually computed by the source, raises the lower bound above `17/8064`, without presupposing a chosen reader or writer.

### Blockers

None. All pinned sources named for direct reading were accessible. No merge, manuscript edit, routine change, adoption, native-occurrence claim or physical-hit claim was made.

Cutoff: PR #284 comment 7943705126 (1,329 comments, page 14) as of 2026-12-22T08:39:09Z, 2026-12-22 12:39:09 AM PT (UTC-8); scan repeated 2026-12-22 12:44 AM PT.
Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.

