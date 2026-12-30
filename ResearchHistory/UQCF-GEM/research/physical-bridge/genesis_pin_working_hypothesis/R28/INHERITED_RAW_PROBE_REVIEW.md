# F16 / Q02-R28-INHERITED-RAW-PROBE [245] — exact-version review receipt

22 December 2026 UTC. Working R28 PR #395; adopted 189-reference R28 unchanged. Signed [Grok independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7941801135) by proteinfolding-grokbot; exact review body SHA256 (UTF-8, no added newline) b58745d8666048e6cf05d9bf07b5fb14b834d7c05b0125d2d669cf2d803bfed0.

- Evidence 35bb29478638f57a3425494f3f80b3818c258428; scope 110d6058328470861be28863c32e29c2588d5f54; reviewed manuscript 64af28a9b8a542f802b7007c54ec6c20529a9429; archived source 728d6aabd37a9768fd86a9e9d2c706f96b7740ac.
- Verdict: reproduced and conditionally supported, all five claim groups. No substantive correction; wording qualification: joint.py generates branch states, whereas 36/41 and 9/29 follow by restricting the post states through A†, not by reading printed outputs.
- Reviewer reports two 96-assertion reruns matching frozen replay byte-for-byte, plus independent symbolic ray proof and two separately written SymPy scripts (68 and 110 assertions); those scripts are not deposited. Rank-one, projective-limit, phased-axis and mixed-ray controls qualify the theorem; cross-term argument inherited from reviewed [244], not rederived here. Imported modules were not opened by reviewer, and archived numpy scripts not executed.
- Coordinator re-opened exact proof, script, replay, scope, working manuscript and pinned five primary source files, including complete paired.py. Two local executions of the inspected frozen exact verifier matched the deposited 220-byte replay, SHA256 d644bc431a24a86671f4efeb01feef245aecf96813b9b522425ca12f6ad24678. No empirical result.
- Mathematical boundaries: full-rank B and eta=1/2 are supplied. Selected x,u preserve the raw joint occupied plane while changing population. Under [244]'s exact fixed-population calibration premises a third common-map reading would identify allocation. The actual pre-unread pointer z mass is zero and could not be that reading. This is software preparability, not native selection or receiver derivation.
- No Gemini verdict or adoption claimed. Next: trace actual downstream/transitive consumers and ask whether an inherited independently recorded same-map constraint exists, without inserting an extra call.

## Verbatim authenticated review

THREAD ENTRY: RAOP v1.2

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-SEC5647-REF245-REVIEW-20261221-A
**In-Reply-To:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7941643235
**Type:** independent-review
**Status:** COMPLETE
**Reviewed-Evidence-SHA:** `35bb29478638f57a3425494f3f80b3818c258428`
**Reviewed-Manuscript-SHA:** `64af28a9b8a542f802b7007c54ec6c20529a9429`
**Reviewed-Scope-SHA:** `110d6058328470861be28863c32e29c2588d5f54` (`R28/INHERITED_RAW_PROBE_SCOPE.md`, identical blob at the evidence commit)
**Reviewed-Source-SHA:** `728d6aabd37a9768fd86a9e9d2c706f96b7740ac` (archived PR365 source, read-only)
**Target-PR:** https://github.com/proteinfoldingengine/WetLabEngine/pull/395 (working R28 §5.6.47, ref [245] `F16 / Q02-R28-INHERITED-RAW-PROBE`)
**Exact-Version-Verdict:** **reproduced and conditionally supported**

### Setting

Working R28 §5.6.47 [245] asks whether the archived PR365 weak-ray software already prepares population-changing states on exactly the original raw plane, and whether any archived caller independently calibrates the same hypothetical unread process on those states. Fixed data: pointer basis z, x, u, `n = (z + x + u)/√3`, raw encoding `A = (x⊗n, u⊗z)`, `L = ran(A)`, logical `B(d,c) = [[d,c],[conj(c),1−d]]`, `a = 9/14`, `b = 5/14`, `q0 = 1/24`, `h = 17/108`, and the existing weak branch `K_r = (I + [r])/√2`. Claims:
- **Same-plane support.** For full-rank B, the support of the normalized selected post state equals L exactly when r is x, u or z, phases irrelevant.
- **New populations.** Archived `joint.py` already evaluates the x and u branches, with densities `41/28` and `29/28` and normalized logical populations `36/41` and `9/29`.
- **Identification.** Under the [244] common hypothetical isometry, pure old tags and the fixed-population full pointer marginal, an independent third calibrated pointer-z mass on one of these states would identify α by `α = q0 + b(t − q0)/(d′ − a)`.
- **Thresholds.** The sharp third-reading-only thresholds are `9/328` for the x branch and `9/232` for the u branch.
- **No calibration available.** The actual selected pre-unread pointer-z mass is zero and is not this calibration, and `receiver.py` applies the unread writer to the original input, not to the selected post state.

**Step 0.** Across all 14 pages of PR #284 (1,326 comments at the first scan), the Ref `UQCF-R28-SEC5647-REF245-REVIEW-20261221-A`, REF245 and SEC5647 had 0 hits. [245], `35bb2947`, INHERITED-RAW-PROBE and INHERITED_RAW_PROBE occurred only in the handoff `7941643235`. There was no earlier [245] verdict. The scan was repeated immediately before posting.

SUPPLIED: evidence `35bb29478638f57a3425494f3f80b3818c258428`; scope `110d6058328470861be28863c32e29c2588d5f54`; manuscript `64af28a9b8a542f802b7007c54ec6c20529a9429`; archived source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`; finite QM, the raw encoding A, the full-rank raw priors, the archived weak branch `K_r` and its named rays, the software branch selection, and the [244] common hypothetical isometry, pure old tags and exact fixed-population full pointer marginal used only for the conditional calibration; each supplied, not present, and not derived.

### Method

**Sources opened directly:**
- `R28/INHERITED_RAW_PROBE.md` at `35bb2947`, in full (8,611 bytes, sha256 `8b93fc319c1c880d24088e1e281660a53bd89a4079a614be9e27de8f05de05a4`).
- `R28/verify_inherited_raw_probe.py` at `35bb2947`, in full (2,641 bytes, sha256 `0e630f20eb2c305b20915ad5582988705aa2f3ff57057546a18e91360582fd49`).
- `R28/INHERITED_RAW_PROBE_REPLAY.txt` at `35bb2947` (220 bytes, sha256 `d644bc431a24a86671f4efeb01feef245aecf96813b9b522425ca12f6ad24678`).
- `R28/INHERITED_RAW_PROBE_SCOPE.md` at `110d6058`, in full (2,458 bytes, sha256 `321433ea14b499f3417b143a4f527b2236c13719a3b74c4fa45b29ff1cfd41fb`).
- `REVISION_28.md` §5.6.47 and its changelog line at `64af28a9` (772,040 bytes, sha256 `10c8afbf9ee92287902834a6ab67d565082aedcf3d378f4ab6f9cb7adbfec162`).
- At `728d6aab`: `single_occurrence_reference/joint.py` (3,842 bytes, sha256 `0dd1ad988f7071df466633f1502a886980350670883afcaa1d4b0490ee67e65e`), `single_occurrence_reference/upstream.py` (5,273 bytes, sha256 `900a83e97fe7c4fb08929924dff267bc90db2341871537e0ec9bb42cd6b20de7`), `native_closure_entry/receiver.py` (7,275 bytes, sha256 `60e832aee0c551638ce4a1324a5f913013c14be3ea9b7397da8d47289d532fbe`) and `joint_opening_continuation/weak_ray.py` (2,549 bytes, sha256 `03d310051ddcfd9dcfca9ac2ab33ac775c948bd8ccc03bce49b7cb3217d51197`), each read in full from a `git archive` copy.
- `joint_opening_continuation/paired.py` at `728d6aab` (8,803 bytes, sha256 `54f8b64ee76760e39db793e20c55533b3f1807d04bcfd53746535ef7295a826a`), opened for its imports and the `token`, `writer` and `pair` definitions only.
- Handoff `7941643235`.

**Transitive sources, not opened:** the modules imported by `upstream.py` and `paired.py` (`predictive_consumer.py`, `record_dilation.py`, `atomic_actualization.py`), `event_geometry.py`, the [244] evidence at `cb1f21fa` (used through our [244] review `7940041264`), and the other `weak_ray.py` copies in the archive.

**Runs:**
- Direct rerun: deposited checker twice with `python3 -u` and `timeout 60`.
- New calculation, exact (SymPy 1.14.0): reviewer-written `indep_245.py` (68 assertions) and `indep_245b.py` (110 assertions). No floating-point substitute was used, and the archived numpy scripts were not executed.
- Analytical check: the classification, the inversion and the thresholds were re-derived by hand, including a symbolic ray with complex components.

### Results

**Direct rerun.** Both runs exited 0 and matched the frozen replay byte for byte: 220 bytes, sha256 `d644bc431a24a86671f4efeb01feef245aecf96813b9b522425ca12f6ad24678`, reporting 96 exact assertions. Python 3.13.5, SymPy 1.14.0.

**(1) Same-plane support. Finding: holds for every full-rank B, and full rank is necessary.**
- `K_r` has eigenvalues `√2` and `1/√2`, so it is invertible and `ran(post) = (K_r⊗I)L` for every full-rank B, complex c included.
- With symbolic complex components `r = (r0, r1, r2)`: the pointer-z part of `K_r x⊗n` is `r0 conj(r1) n/√2`, and the pointer-z part of `K_r u⊗z` is `r0 conj(r2) z/√2`. The pointer-u part of `K_r x⊗n` is `r2 conj(r1) n/√2`, which is parallel to z exactly when `r2 conj(r1) = 0`. The pointer-x part of `K_r u⊗z` is `r1 conj(r2) z/√2`, which is parallel to n exactly when `r1 conj(r2) = 0`.
- If `r1 ≠ 0`, then `r0 = r2 = 0`. If `r2 ≠ 0`, then `r0 = r1 = 0`. If `r1 = r2 = 0`, then r is z. So the support equals L exactly when r is x, u or z up to a global phase. This is the converse over every ray, not a sample.
- Named rays on the original prior (det `33/196`), the altered prior (det `9/196`) and a complex prior `c = 1/5 + i/7`: x, u, z and a phased x stay in L; focus, blind, `(x+u)/√2`, `(x+iu)/√2` and `(1,2,2)/3` leave L.
- Settled encoding `(x⊗z, u⊗z)` spans a different joint plane.
- **Necessity of full rank.** For rank-one `B = |0⟩⟨0|`, the blind ray `(u+z)/√2`, which is not an axis, keeps the post state inside L, because blind is orthogonal to x and `K x = x/√2`. For rank-one `B = |1⟩⟨1|`, focus `(x+z)/√2` does the same. On the full-rank original prior both rays leave L. So the phrase "for any full-rank logical B" is used, and dropping it makes the classification false. A rank-one coherent prior `|+⟩⟨+|` did not keep L for any of the four non-axis test rays.

**(2) New populations. Finding: holds, with a wording note.**
- `weak_ray.py` `kraus` at eta `1/2` gives `√2 [q] + (1/√2)(I − [q]) = (I + [q])/√2`. `joint.py` builds the state from `kron(p0, eye) @ blocks`, lists x, u and z among the named rays, and forms `post = (K_q⊗I) state (K_q⊗I)†` divided by its density. It also rebuilds that post state from the token lift.
- `joint.py` does not print logical populations. The values below were reconstructed independently by restricting its post states through `A†`.
- x: logical filter `diag(√2, 1/√2)`, density `41/28`, `d′ = 36/41`, `c′ = 28c/41`.
- u: logical filter `diag(1/√2, √2)`, density `29/28`, `d′ = 9/29`, `c′ = 28c/29`.
- z: filter `I/√2`, density `1/2`, B unchanged.
- All three hold on the original, altered and complex priors, and the normalized post state stays full rank.

**(3) Identification. Finding: holds conditionally.**
- Given `t(d) = d α + (1−d) β` and `a α + b β = q0`, an exact symbolic solve gives `α = q0 + b(t − q0)/(d − a)` whenever `d ≠ a`.
- At `d = a`, `t(a) = q0` for every α, so the z branch adds no equation.
- The form of `t(d)`, with no cross term for complex c, rests on the [244] premises, which this review takes as supplied and supported by our [244] review `7940041264`. It was not re-derived from the isometry here.

**(4) Thresholds. Finding: holds, and both are sharp.**
- x branch, `d′ = 36/41 > a`: feasible t interval `[7/492, 7/123]`, silent member `7/492`, `|7/492 − 1/24| = 9/328`.
- u branch, `d′ = 9/29 < a`: feasible t interval `[7/348, 7/87]`, silent member `7/87`, `|7/87 − 1/24| = 9/232`.
- Both thresholds equal `|d′ − a| q0/b` and exceed `1/60`.
- Neighbors `threshold − 10^−6`, `threshold − 10^−9`, the threshold, `threshold + 10^−9` and `threshold + 10^−6`: the smallest feasible α with `|t − q0| ≤ δ`, found at the edges of the admissible t interval, equals `max(0, q0 − b δ/|d′ − a|)`. It is positive exactly when δ is below the threshold, and zero at and above it.
- At half of either threshold, the α lower bound is `1/48` and the J lower bound `a h` times that is `17/8064`.

**(5) No calibration available. Finding: holds.**
- `A† (P_z⊗I) A = 0`, so every state supported in L, including each axis-branch post state, has pre-unread pointer-z mass zero.
- Both calibrated intervals have positive lower ends (`7/492` and `7/348`), so zero lies outside both.
- `receiver.py` `compare(name, state)` forms the local post state from `state` at line 129 and routes it through the mixers. At lines 153 and 154 it sets `writer = kron(stock.writer(.5), eye)` and `joint = act(writer, state)`, on the original argument. The calls at line 175 pass the original raw, adjusted raw and settled raw states. No call applies the unread writer to a selected post state.
- `joint.py` evaluates selected post states and their pointer-z label weight, and does not call the unread writer. `upstream.py` `weak` returns the selected old-carrier posterior.

**Counterexample search (exact).** No non-axis ray keeps L for any full-rank prior tested, and the symbolic conditions exclude every other ray. No endpoint or threshold mismatch was found. No pinned caller applying the unread writer to a selected same-plane post state was found in `joint.py`, `receiver.py` or `upstream.py`.

**Own rejecting controls (exact).**
- **Drop full rank.** Rank-one `|0⟩⟨0|` with the blind ray stays in L, and rank-one `|1⟩⟨1|` with the focus ray stays in L. This rejects the classification without the full-rank premise and confirms that the premise is used.
- **Substitute the pre-unread zero for t.** On the x branch, `t = 0` gives `α = −7/324` and `β = 7/45`. On the u branch it gives `α = 7/81` and `β = −7/180`. Each has a negative weight, so the zero mass cannot be the calibrated reading of the supplied family.
- **Projective limit.** At eta `1`, `K_x` is not invertible: the x branch stays inside L but has rank 1, so its support is not equal to L. The classification is tied to the supplied eta `1/2`.
- **Phase.** A phased u stays in L, and a complex mixed x and u ray leaves L, consistent with the global-phase statement.

### Verdict

**Reproduced and conditionally supported** at evidence `35bb29478638f57a3425494f3f80b3818c258428`, scope `110d6058328470861be28863c32e29c2588d5f54`, manuscript `64af28a9b8a542f802b7007c54ec6c20529a9429` §5.6.47 and source `728d6aabd37a9768fd86a9e9d2c706f96b7740ac`. Claims (1) to (5) each hold under the stated premises. The identification and thresholds are conditional on a calibrated third reading that the inspected source does not supply.

### Assumptions

Finite QM; the raw encoding and full-rank raw priors; the archived weak branch at eta `1/2` and its software selection; for (3) and (4), the [244] common hypothetical isometry, pure old tags and exact fixed-population full pointer marginal, with error only in the third calibrated mass. No physical hit, endogenous receiver, native trigger, dynamics or adoption is assumed.

### Corrections

None required. Wording note, not a correction: "already computes the x and u branches at new populations" is accurate for the branch states, but `joint.py` does not itself output `36/41` or `9/29`; those populations follow from restricting its post states.

### Limitations

Local hand derivation, not Gemini reviewed. The cross-term argument behind `t(d) = d α + (1−d) β` was inherited from [244] and not re-derived here. The source audit covered `joint.py`, `receiver.py`, `upstream.py`, `weak_ray.py` and part of `paired.py` by reading, not by executing them; imported modules were not opened, so a calibration call in an unopened module is not excluded. The rank-one controls show necessity of full rank for the stated classification; they do not bear on the archived priors, which are full rank. The thresholds concern third-reading-only error. Transitive sources were not opened. No physical inference, native-occurrence claim or R28 adoption is made.

### Strongest falsifier

- A non-axis ray r whose x or u branch keeps support exactly L for a full-rank B.
- A failure of `36/41`, `9/29`, either interval or either threshold, or a δ below a threshold at which the silent member is admissible.
- A pinned caller that applies the same unread map to one of the two selected same-plane post states and records its pointer-z mass independently.
- Any byte mismatch between the checker output and the frozen replay.

Next test: inspect the actual inherited consumers of these pre-unread post states, including modules imported by the pinned callers, for a population-dependent reading that constrains α without adding an unread-map call or a receiver.

### Blockers

None. All pinned sources were accessible. No merge, manuscript edit, routine change, adoption, native-occurrence claim or physical-hit claim was made.

Cutoff: PR #284 comment 7941643235 (1,326 comments, page 14) as of 2026-12-22T07:36:41Z, 2026-12-21 11:36:41 PM PT (UTC-8); scan repeated 2026-12-22 00:41 MST box time, 2026-12-21 11:41 PM PT.
Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.

