# Independent review: exact pass, unchanged-source numerical failure

## Disposition

**Do not report an overall scientific PASS.** The exact mathematical verifier passes its contracted domain. The unchanged floating-point source replay fails the frozen unitarity and covariance thresholds at full-strength `M=J`. The second production execution is a diagnostic collection of the same frozen domain and remains RED. Successful scalar rates do not certify the failed source matrices.

The bounded source inventory reports a separate static PASS. That result neither supplies a native resource nor removes the source execution failure. Native capacity production, receiver access, and autonomous initiation remain NOT_DERIVED.

## Independence and evidence inspected

This reviewer authored neither `replay_run1.py`, `replay.py`, nor `verify_exact.py`. The reviewer did author `RETAINED_COPY_PROOF.md`; that note is disclosed authored supporting work, not an independently authored proof for this review. `BUILDER_THEORY.md` was independently checked against its formulas and the actual archived `julia_recurrence.py`, `shift_history.py`, and `defect_handoff.py` interfaces.

Inspected evidence includes the prospective `CONTRACT.md`, both proofs, the three executable versions, both result JSON files, normal and expected-rejection logs, `EXECUTION_HISTORY.md`, and the bounded source findings. A read-only comparison reconstructed the contracted identifiers from the written domain and compared saved outputs without importing or rerunning either scientific executable. Details are in `REVIEW_COMPARISON.json`.

The imported source files independently match the four declared Git blob identities. The exact verifier imports no archived or production constructor. It reconstructs matrix units, positive square roots and dilation blocks independently; positive square roots are checked by Hermiticity, squared identity and nonnegative exact eigenvalues.

## Canonical coverage and recorded-rate comparison

Both output files contain exactly the same **63 unique canonical case identifiers** required by the contract:

- Six Julia, six first-shift, and six common-transport cases.
- Three retained-copy, three independent-product, and three supplied output-swap cases.
- Thirty-six model/strength/permutation identities.

Every required Julia/shift case carries the same ordered list of all 36 quiet matrix-unit identifiers, built from the six off-diagonal pair basis states. The twelve required cases therefore cover **432 named quiet identities**, with no missing, duplicated, or substituted case identities in the saved outputs. The exact verifier also checks quiet matrix units for the already-contracted invertible common-transport and output-swap comparisons; this adds no new parameter cases.

The read-only review compared **129 saved scalar quantities** with the exact outputs. This includes all **36 individual matched-input repair probabilities** across the six Julia and six shift cases, all nine retained-copy matched probabilities, copied-label loss, original-label survival, aggregate repair/quiet-entry/quiet-exit rates, and Julia second-use rates. The largest discrepancy was `4.440892098500626e-16`, below `2e-12`.

The production program's final row validator gates aggregate rates; it stores the three matched-input rates in each builder row. The independent saved-data comparison explicitly checks those individual rates too. The exact verifier derives individual values directly from the reconstructed matrices. This rate agreement is a scoped observable result, not a replacement for failed complete-operator gates.

Production directly records full pointer commutators for the Julia and retained-copy matrices. The independent exact verifier also checks full shift pointer commutation. The original floating shift checks compared its first populated blocks with Julia and measured full unitarity, but did not store a separately named full shift pointer-commutator metric. Review identified that omission. The later targeted supplement `verify_shift_pointer.py` uses the six original saved contractions, the same `tail_slots=1` builder, the pinned input SHA256 and source Git blob, and the unchanged `2e-12` threshold. Its reported first execution passed all 18 named global-pointer commutators, with maximum residual zero. The supplement completes this specific contracted check; neither existing source RED is cleared.

## Numerical failures retained

The source output records these failures at the fixed `2e-12` threshold:

| Gate | Recorded residual |
| --- | ---: |
| Julia unitarity, `J:g=1` | `6.172263166117231e-09` |
| Cyclic-shift unitarity, `J:g=1` | `6.172263138527835e-09` |
| Julia covariance, `g=1`, each permutation `021`, `102`, `120`, `201` | `6.172263159612666e-09` |

The independently constructed exact versions pass these mathematical identities. That does not certify the floating archived implementations at the contracted tolerance. No physical symmetry violation or invalidity of the exact theorem is inferred from this numerical discrepancy.

The separately contracted source-to-exact square-root operator diagnostic has maximum `3.494632037444044e-08`, below its distinct `1e-7` limit. That diagnostic was never an alternative unitarity or covariance threshold. It cannot be used to turn the six failures into passes.

### Dependent output-swap status

The production `output_swap/g=1` row is marked `SUPPLIED_COMPARISON`, which describes its provenance and is **not** a numerical unitarity pass. It is obtained by left-multiplying the same failed Julia matrix by an exact sector permutation X. Therefore

\[
(XU)^\dagger(XU)-I=U^\dagger U-I.
\]

The full-strength output-swap comparison inherits the Julia unitarity failure even though its recorded scalar rates and quiet-vector fixation checks pass. `REVIEW_COMPARISON.json` records the derived status `INHERITS_SOURCE_UNITARITY_FAILURE`. The historical output row must not be interpreted as an independently certified repair implementation.

## Execution history and rejecting controls

The prospective contract was committed and read back at `54c7ba9a2625bd777fab1276873f14114834a2a5` before the reported scientific executions. The exact verifier's first normal execution passed. Its expected Python-optimization rejection is preserved separately.

The first production execution genuinely stopped at the full-strength Julia unitarity failure. Its executable snapshot and original traceback are preserved as `replay_run1.py` and `execution_run1_RED.log`. This was not an expected rejection or a passing run.

Inspection of the complete `replay_run1.py` to `replay.py` diff confirms that the change adds diagnostic continuation, failure collection, affected-row labels and a nonzero final exit. The contraction formulas, input/source bytes, canonical domain and both thresholds are unchanged. The default still stops on the first numeric failure. The explicit continuation execution collected all contracted cases, wrote `SOURCE_NUMERIC_GATE_FAILED`, and exited nonzero. Its saved log is `execution_run2_DIAGNOSTIC_RED.log`.

Expected rejecting controls are separately present for source corruption, coverage mutations, false values, reduced versus complete idleness, flagging versus repair, correlation versus equal marginal, copied-label preservation, supplied output swap, and optimized Python. The production mutation controls act on an early row or the complete identity set, so their rejection is not merely masked by the later known covariance failures. The exact verifier starts from a fully accepted exact dataset and rejects missing, duplicated and substituted cases and quiet identifiers, as well as wrong values.

This review did not rerun science, change source, widen a threshold, add a parameter case, or repair the failed numerical builder.

## Proof findings and correction

The independent builder-proof review found no substantive gap in the common-transport invariant-subspace argument, Julia kernel bound, `r<=2b` bound, stronger `b=1` consequence under exact quiet-state fixation, or the Julia `g/2` second-use result. Their premises must remain explicit. The cyclic shift is only compared through its first populated column; Julia's second-use value is not assigned to shift reuse.

The retained-copy construction fixes its specified correlated quiet support and consumes the copied label while preserving the original label. The sharp bound `d_D>=r` assumes stable correlated quiet support and original-label retention on matched inputs. The same-marginal independent product control gives different rates and does not supply a native accessible copy.

During final review the root reviewer caught a wording error in this reviewer's retained-copy proof: the coherent `S/3` pointer marginal was initially called `I/3`. The corrected marginal has diagonal entries `1/3` and off-diagonal entries `1/6`, namely `(I+|u><u|)/6` for `u=(1,1,1)`. The argument that decoding to a pure pointer changes the original label probabilities remains valid. This was a paper-description correction; the tested `A/3` and `K/6` copy marginals `I/3`, both scientific programs, and their results are unaffected.

## Final narrative and saved-snapshot diagnosis

The final `RESULT.md`, `README.md`, and `EXECUTION_HISTORY.md` preserve the exact-PASS/source-RED distinction, the first-run failure and second diagnostic failure, unchanged thresholds, conditional outcome-copy premise, and the output-swap inheritance of the source failure. The result correctly says the copied equality relation and faithful outcome-label role are consumed; it does not claim every correlation with the original record is erased. No demonstrated net physical resource reduction is asserted.

`NUMERICAL_DIAGNOSIS.md`, `diagnose_saved_julia.py`, and the associated JSON/log concern only the already-saved full-strength Julia matrix. The diagnostic's recorded input SHA256 matches the reviewed `results.json` bytes. Inspection confirms that it reads the saved matrix, extracts its four blocks and evaluates identities; it imports no archived scientific constructor and implements no proposed fix.

The displayed Frobenius block identity is correct: its two squared defect residuals plus twice the squared intertwining residual give the squared right-unitarity residual. The reported diagnostic norm `6.172263166117231e-09` agrees with the original failing gate; the saved-block identity predicts `6.172263166117225e-09`. The diagnosis distinguishes its measured near-zero eigenvalue discrepancy from the paper-only paired-SVD proposal and explicitly limits direct numerical diagnosis to this saved Julia matrix. It does not claim separate diagnosis of every other failed gate, repaired source behavior, or a green rerun. This review inspected the diagnostic program and stored data; it did not rerun it.

The SVD factorization and shared-defect intertwining argument in the untested proposal are mathematically consistent. Its stated limit is appropriate: shared singular values can couple the two roots without guaranteeing `O(epsilon)` agreement with an exact endpoint projector. Endpoint snapping is not presented as an authorized or tested fix.

## Scope and pending work

The source findings remain bounded to their declared 27 production modules and supporting files. Static absence of a direct producer-to-consumer connection is not a repository-wide or physical impossibility theorem. A mathematical dilation, an explicitly populated auxiliary sector, and a physically accessible resource remain distinct.

This review supports publication of the **mixed outcome**: exact contracted identities verified; unchanged source numerical gates failed; conditional correlated capacity demonstrated mathematically; native access/initiation unresolved. Full inherited-stack CI, Actions/Gemini or other external review, merge and post-merge closure are not certified. Final narrative consistency was checked locally; publication readback remains the publication owner's check.

## Reviewed snapshot hashes

The executable hashes and complete saved-data comparison are also preserved in `REVIEW_COMPARISON.json`. This table identifies the final reviewed local snapshot; it does not certify a subsequent publication or merge.

| File | SHA256 |
| --- | --- |
| `CONTRACT.md` | `9dbe10428c030c8d5cb2635b3d776eea3acd2a3176a1526d433352ab7e7394d3` |
| `README.md` | `69cb85344c469f3b41110d520427a178145c525b68c433be3ae1d0c5054765b9` |
| `RESULT.md` | `5509e7fad29a749e1a21158f584357054aa7c9a984d2d726b18b11ec1b81c968` |
| `BUILDER_THEORY.md` | `3747728fcbb90015f9f2685dc9b2cef64feb2819a1d49853a3c930001e1ae1a3` |
| `RETAINED_COPY_PROOF.md` | `4b643874f6d90b37d591de03b5eade34f0912892e7f185c664bd8c2736e3a18a` |
| `NATIVE_SOURCE_FINDINGS.md` | `593f0af313e00005e6e2a81b5b8d111284374164b53b3f24aa6506c1dfaf02fe` |
| `EXECUTION_HISTORY.md` | `2ecabd86cd8199a32d17eed6455ff79306778b0128b91646036c3a955e559476` |
| `NUMERICAL_DIAGNOSIS.md` | `ef9fc0b203ab60c2824d5595f8fd324381bca43af08b95b0b220e8d20dec78f2` |
| `replay_run1.py` | `dc705df310159b901a36c307b173f3a23359d5d9593d7e1fef8d8f0e5dd938be` |
| `replay.py` | `a80089cfd0610a316a1a5c07a19ec4a73d5271b554ab1aab63644a58be2b6417` |
| `verify_exact.py` | `f2d0cb4f2499f30c6d087b676aea32758951f5c070af9bd34362dd2c7232e166` |
| `verify_shift_pointer.py` | `f32a41fa500aa2ae51b002bce543fa4b4ec5395fad7cc0f62e25a420c1e42f8d` |
| `diagnose_saved_julia.py` | `d97f653d1535138ed63fe9ee62d0d9697ebd9d6214413c8a1a8e52d42f4b4809` |
| `source_inventory_replay.py` | `341f6f1a4125027de4922598af2c8e23cd764b7152a94489c72eb0169064202c` |
| `results.json` | `bbbf052bad702b34c06c39d1df1cf0c441f34542b99119a4a4c8f4765f2ba610` |
| `exact_results.json` | `e35112cc67ade3978d3513709c86e5442da4bdfac743d39cb2d24e0cad4439fa` |
| `shift_pointer_results.json` | `0c1ec925592d4413210f31981afc4af2402c430f9cc391713dbbfa023118b3d3` |
| `numerical_diagnosis.json` | `2ee644bfc3368c2a43d57ba9f34e24c0ead9590c9015d8b24c75f44a19c4d7ae` |
| `source_cache_index.json` | `5ce98496f81d7f6406a15dcf0d53b5cfd7da4f91cea72eb5f69ba95e6eb43c9d` |
| `source_inventory.json` | `f6d0c82c36f12e7cbcb502c14313802a95356c410e5c79d51eaa08647f7a0664` |
| `source_inventory_reproduced.json` | `f6d0c82c36f12e7cbcb502c14313802a95356c410e5c79d51eaa08647f7a0664` |
| `REVIEW_COMPARISON.json` | `099bc0cf379cd4102d6df009b63ed391536888fd1639176e5875a125e736d454` |
| `execution_run1_RED.log` | `3c84b10cc7dc2ff128ad823cb6087f7806d735fca7bb5434cefc794a83230bb8` |
| `execution_run2_DIAGNOSTIC_RED.log` | `40071eb8876789becfa3c00e394632d0c9a03349b5a154596933505088059311` |
| `exact_execution.log` | `be753164a98afe97f632a5c9a685c9530229c01cfb75b03e066b28f5d838bacd` |
| `exact_minus_O.log` | `3b47daf1b9b6cda5e608ad7c4662a1f692e642946264b24dd01f514886d77dda` |
| `shift_pointer_execution.log` | `ed69381e9eebe82a7580f3cdf96fcf4d49a41e0907a075ce366f7c3c5e332146` |
| `numerical_diagnosis.log` | `afdd0b1bb6b512472da0de91f4bdf9625d1ccd4ac6ff4a79310e470dab7a95d5` |
| `source_inventory_execution.log` | `bb110aee6c17cb8afc1128e23c1e004d6a54bf001472938625e52767d58105d7` |
| `requirements.txt` | `11c495c6fd22a834f03652c1be83034c9a747b39e16b60ffae0249f92e6e4a09` |
