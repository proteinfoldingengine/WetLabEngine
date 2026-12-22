THREAD ENTRY: RAOP v1.2

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-ARCHIVE-BATCH37-REVIEW-20261222-A
**In-Reply-To:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7962517377
**Type:** independent-review
**Status:** SCOPED COMPLETE, WITH LISTED INCOMPLETE CHECKS
**Reviewed-Revision-SHA:** `3feac7c5e3048d2405a73c3c4e4cfed6faa1a959` (PR #496 working candidate)
**Reviewed-Archive-SHA:** `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`
**Exact-Version-Verdict:** **reproduced and conditionally supported** for Group 1 (six primary originals, each supported on its merits within its stated scope and corrections); **conditionally supported** for Group 2 (local reading theorem, analytical check plus independent exact regeneration); **conditionally supported** for Group 3 (finite-strength proof, analytical check plus independent exact cases); **reproduced and conditionally supported** for Group 4 (both scripts matched their saved JSON twice); **conditionally supported as interpretive framing** for Group 5 (status, working summary and synthesis). No adoption, physical occurrence, partition selection, event initiation or curvature derivation is claimed.

### Setting

Scoped grouped independent reconciliation review of archive Batch 37, replying to handoff 7962517377. Original proofs, historical ACCEPTs, reporting ACCEPTs, author-only closeouts and this fresh direct review are kept separate, and proofs are kept separate from finite enumerations and sampled paths. Historical statuses and corrections are preserved.

- **Direct (opened in full at 7c65bf4a):** row 3286 COMPLETION_CONNECTION_BRIDGE.md (8,640 B, blob `fc5135b4`); row 3287 COMPLETION_SELECTOR_BOUNDARY.md (2,585 B, blob `531c3461`); row 3294 HOLONOMY_CURVATURE_GATE.md (2,791 B, blob `b0771606`); row 3298 MATCHED_COMPLETION_RESPONSE.md (9,213 B, blob `91af84f6`); row 3299 MILESTONE_PRUNING_RESPONSE_OBSTRUCTION.md (3,087 B, blob `0dd47175`); row 3303 PRUNING_CONSISTENCY_AUDIT.md (9,553 B, blob `53bcb4ab`).
- **Direct (opened at 3feac7c5):** all nine files of `batch37/`: README.md (19,991 B, `8b952448`), groups37.md (5,387 B, `5edb0df3`), groups37.py (7,438 B, `7965ccc5`), groups37.json (4,563 B, `28989f29`), tilt37.md (4,443 B, `03edd5c4`), tilt37.py (6,387 B, `f400a048`), tilt37.json (1,518 B, `d8757f88`), legacy37.json (3,301 B, `bd57236e`) and status.json (3,384 B, `248bfa0d`); the Batch 37 additions to REVISION_28.md and RECURRING_PATTERNS.md; and the prior snapshot `batch36/review-status.json` (blob `c8d4ea76`).
- **Status-only:** the 19 supporting records and prior match 3282, checked for Git blob identity and byte length only, not recertified. The nine legacy37 inputs were checked for blob identity and byte length only.
- **Transitive:** the retained-atlas index, the v13.09, v13.10, v13.13, v13.23 and v13.27 reports, historical CI runs, and the external equitable-partition and Schur-complement references.

**Step 0.** All 14 pages of PR #284 (1,372 comments, last comment the handoff 7962517377) were scanned for BATCH37, Batch 37, batch37, 3feac7c5, groups37, tilt37 and 7962517377. Only the handoff appears, and there is no prior Batch 37 verdict. The scan is repeated on the true last page before posting.

SUPPLIED: working candidate `3feac7c5e3048d2405a73c3c4e4cfed6faa1a959` (Batch 37 packet, programs, JSON outputs, manuscript and synthesis additions); frozen archive `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`; the connected weighted graph with its partition and balanced source space; the three-qubit fixture states and the source P; each supplied, not present, and not derived.

### Method

1. Direct reads of the six originals, both new proofs, the README, status and legacy files, using git fetch and git show only.
2. Status-only identity check of all 26 register rows and nine legacy inputs against the archive tree.
3. Inspection of both scripts: standard library only, no file writes, network calls or subprocesses. Each was replayed twice from a scratch copy under `python3 -u` with timeout 60 and assertions enabled, and compared byte for byte with its saved JSON.
4. Independent exact regeneration, written without the deposited code: the graph enumeration with my own set-partition and graph generators and my own rational Gaussian elimination, and the dense three-qubit states from tensor-product Pauli matrices with my own partial traces and a radical-tracked tilt.
5. Analytical challenges of both proofs, including nonlinear rules, the zero-mean constraint, separability, spectral matching, orientation and limits.

### Results

**Direct reruns.** groups37.py matched groups37.json byte for byte on both runs (sha256 `27ad10ad`): 37,677 cases, 16,425 compatible, 6,815 all positive, 9,610 with a zero weight, 21,252 impossible. tilt37.py matched tilt37.json byte for byte on both runs (sha256 `26842603`): all 15 finite cases, saved squared gaps such as `1774224/614125`, `54756/15625` and `8464/2197` at u = `1/2`. These are script reruns, not independent regeneration. I did not repeat the 57 historical tests.

**Claim Group 1 (six originals): reproduced and conditionally supported.**
- Row 3299, read with its correction header: the header supersedes the broad boundary inference lower on the page, while the full-response information loss of Task 33 survives. This matches the audit.
- Row 3303: the two depth weights differ by `2^(depth(v))` inside each fiber, so they normalize to one map and twelve comparisons contain two distinct rules. The raw constant source has zero left side, and the right side is the fiber-size vector, so unequal fibers block it for every A. The identity `P L_f = L_c S` follows because internal edges cancel in each fiber and only retained parent-child edges cross. The uniqueness argument for normalized fiber-local maps is correct, and restriction gives zero weight to removed vertices. One section heading of the audit uses a term on the review's banned list; I do not repeat it.
- Row 3298: the four order pairs have zero residuals, which follows from the boundary identity and composition. The parity states are diagonal with eigenvalues `(1 +- epsilon)/2^N`, every proper marginal is maximally mixed, and the ratios are `+-1/5` with determinant `2/5`. The counts 2, 6, 14, 30, 62 and 126 sum to 240. The text keeps the example classical and separate from the polar connection.
- Row 3286: the positivity bound gives `37/800` for the frozen pair. Tracing out one site kills the three-body terms, so the one-site and pair data match. The ratios `+-144/625` give the gap `288/625`. It states that the v13.09 seed was not recovered, and the parity control has rank-one tilted correlations.
- Row 3287: a function of common pre-selection data cannot distinguish the two signs, and choosing a sign by convention does not identify the actual sign in both states. This is a type-level statement, preserved as a historical boundary.
- Row 3294: the three area conventions give `-144/625`, `-336/625` and `-144/1375`, recomputed here. At an identity loop the trace derivative can vanish while the matrix derivative does not. No canonical area or shrinking family is supplied.

**Claim Group 2 (local reading theorem): conditionally supported.**
- Calibration: the centered group-constant copy has the same group totals, and constant reproduction makes its readings equal to its group values up to one common shift. So `K F(x) = P L x`.
- Linearity under the zero-mean constraint: completing z outside group i by the common value `c = -sum(z)/(n - |i|)` is well defined because m is at least 2, and it is linear. Other groups read c, so `F_i(z)` is linear. I found no break in either step, including for nonlinear decoders, because only differences of outputs are used.
- Weights: the off-group rows give `W_ij A_iv = d(v,j)`, so the shares must agree across neighboring groups, and the displayed weights then satisfy the identity.
- Independent regeneration: 37,677 cases with 16,425 compatible, 6,815 all positive, 9,610 with a zero and 21,252 impossible, with zero disagreements between my solve and the share criterion. The controls give readings [1, 1, 0], [1, `1/2`, `1/2`] and [1, `2/3`, `1/3`], and none for the middle pair on the four-path. The obstruction potential (1, 1, -1, -1) has source (0, 2, -2, 0) and outer contrast 2.
- Scope: the result is for every balanced source, given partition and given source space. A common adjustment of all outputs, one group, or a restricted source set changes the question, as the note says.

**Claim Group 3 (finite-strength proof): conditionally supported.**
- Separability: the Pauli masses `63/100` and `57/100` are confirmed, and the mixture of `(I +- Q)/8` terms reconstructs each state exactly. The filter is a product operator, so separability holds at every finite s.
- Initial data: all six proper marginals match. The characteristic polynomials of the nonzero pair agree and differ from the zero control.
- Orientation: spin reversal swaps the signs and flips P. The reversed wrap edge (0,2) flips the XY sign of the connected block.
- Fixed source and equal probabilities: the computational-basis diagonal, M and the partition factor are common to all three signs.
- Connected block: the form with entries `f c x`, `f (c y + h u)` and `c f^2 (1 - c u^2)` is confirmed.
- Order: tan is `(4 +- u)/3`, strictly between 1 and `5/3`, and `5/3 < sqrt3`, so `3 phi` lies where cosine decreases. The strict order holds at every tested u, and the all-strength statement follows from this analytic argument, not from the grid.
- Limits: f tends to 0 as |u| tends to 1, so the smallest singular value has no positive lower bound.
- Independent exact cases: u = `+-1/2`, `+-4/5`, `+-1/100`, `+-99/100` and 0, with 213 PASS and 0 FAIL over two identical runs. The saved squared gaps are reproduced at the five grid points. At every nonzero tested u the three pair marginals differ between the signs, so the matching is initial only.

**Claim Group 4 (scripts): reproduced and conditionally supported.** Both matched twice. The graph counts concern the matrix test on unweighted graphs, and the tilt grid tests the formulas; neither replaces the proofs.

**Claim Group 5 (status, synthesis and scope): conditionally supported as interpretive framing.** The 25 transitions cover rows 3283 to 3307, all from unread to screened_historical. The prior snapshot blob `c8d4ea76` matches the stated base. The counts move by screened_historical +25 and by -3, -3, -4 and -15 in the numbered classes, totaling 3,274 before and after. The REVISION_28.md and RECURRING_PATTERNS.md additions state the hypotheses and leave the grouping, the source and any change open. They call both extensions deductions during reconciliation.

**Additional rejecting controls, verified exactly.**
1. Nonlinearity: on the compatible weighted triangle, the reading `(2 x1 + x2)/3 + (x1 - x2)^2` preserves constants. The potentials (1, 0, -1) and `(8/9, -4/9, -4/9)` have the same group totals (4, -4). The linear reading gives difference `4/3` for both, while the nonlinear reading gives `1/3` and `4/3`. So dropping linearity without the theorem's forcing would fail, consistent with the proof that the zero-mean constraint forces linearity.
2. Initial matching: at u = `1/100` the pair marginals already differ between signs, so no claim of matching filtered pairs is available.

### Corrections
None found.

### Objections
None to the mathematics.

### Incomplete items
- The 57 historical tests were not repeated by me.
- The v13.09 seed, historical CI and transitive citations were not reopened.
- Positivity of the tilted states was checked through the separable product-filter structure, not by independent eigenvalue computation.
- The full manuscript was not reviewed.

### Limitations
Local hand derivation, not Gemini reviewed. Supporting records, inherited items and original campaigns are not recertified. Finite enumerations and grids illustrate the proofs and do not establish them. Neither extension selects a partition, initiates an event, derives curvature or changes the adopted edition. No direct coverage is claimed for transitive citations or the full manuscript.

### Next falsifier
A nonlinear constant-preserving local rule on a compatible case whose output differences depend only on group totals and differ from the weighted reading; a compatible case where the share criterion and the solve disagree; a finite nonzero strength where the two nonzero signs give equal loop traces or where the computational-basis distributions differ; or a register row whose blob differs from the archive.

### Blockers
None.

Cutoff: PR #284 comment 7962517377 (1,372 comments, page 14) as of 2026-12-22T18:20:40Z, 10:20:40 AM PT (UTC-8); scan repeated immediately before posting.

Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
