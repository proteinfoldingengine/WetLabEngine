# Scoped mathematical and implementation review

**Date:** 2026-12-09, America/Phoenix.  
**Reviewer:** separate mathematical/source-review agent in the same research session. This is not external peer review.  
**Assessment:** PASS for the conditional one-use consumption claim, subject to the explicit model/interface limits below.  
**Scientific source:** 33710b92f7d89e6bdc73c31d49f0fe50c6010c38.  
**Prospective contract:** c8a243f87d70207d93a7201d0cb32a2e5bdcb32e.

## 1. Materials inspected and division of work

I inspected the complete inherited defect_handoff.py, predictive_consumer.py, and event_commutant_handoff.py modules, then the prospective contract, replay.py, and its recorded results. I derived the common-writer scalar response analytically before numerical execution and supplied the operator-algebra criterion documented in PRINCIPLE.md. A different agent is responsible for the independent SymPy reconstruction; this review does not substitute for that exact verifier's execution evidence.

I did not rerun or expand the primary random domain. I inspected its construction and the recorded 96 distinct case indices, its maxima, and the exact fixture outputs.

The source-import replay checks the Git blob identities of the two modules it executes before import. Both histories are then processed by the same matrix returned by the original local_writer_fixed_order operation, through the original apply_channel function with the singleton Kraus tuple (L,). The scalar observable and the readout block convention are common to both.

## 2. Why the comparison is controlled

The preparation matrices M1 and M2 differ, but the source constructs both complete handoff states from the same anisotropic active input. Their current restricted descriptions agree: scalar record mass 5/6 and successor block diag(1/10,1/15).

The complete states are different. Their full record blocks differ, and so do their cross-sector blocks. The experiment must therefore be described as **equal current restricted inputs**, not equal complete physical inputs.

The later writer L is constructed once, outside the preparation loop, from the inherited original closure. Neither the writer nor its target is selected from the hidden preparation label. The same operation is applied to both states. This eliminates the false-positive mechanism in which different future maps silently restore a discarded historical distinction.

The same scalar record observable is used before and after evolution. The source already defines the record projector and the scalar-record-plus-successor access convention; no more powerful next reader is added.

## 3. Coordinate convention is essential and checked

The general handoff_unitary uses an input ordering [active, ancilla], while local_writer_fixed_order uses one fixed [record, active] ordering. The replay explicitly verifies

\[
L=U_{\mathrm{hand}}\,S
\]

with the block swap S. Its recorded residual is approximately 5.99e-16. It also checks that L differs from the unswapped matrix. This prevents a misleading comparison caused by relabeling the input sectors between uses.

The top block row of the correct L is

\[
[\sqrt{I-M_0M_0^\dagger},\,M_0],
\]

which agrees with the analytic next-record-weight formula.

## 4. Numerical findings match the analytic prediction

The coherent pair gives next record weights

\[
0.8738845000379953,\qquad 0.8057612142112613,
\]

with difference

\[
0.06812328582673399.
\]

The common Heisenberg effect \(B=L^\dagger Q_RL\) predicts the same difference, with numerical discrepancy approximately 2.50e-16. The successor blocks also differ, with Frobenius norm approximately 0.1072565.

Removing only the cross-sector blocks leaves the different internal record blocks in place. The recorded next weights are 7/12 and 8/15 to numerical precision, giving the predicted exact gap 1/20. This shows that the response is not exclusively due to different initial cross-sector coherence.

Replacing both states by the same fully restricted representative makes the complete input states agree within 2.78e-17 and the evolved complete states agree within 5.24e-17. Thus the writer does not recover a genuinely deleted distinction.

The identity-writer control produces no current-to-next contrast. The source-mutation control calls the same hash-verifying function on modified bytes and requires its rejection.

## 5. Frozen domain and gates

The numerical domain follows the contract: seed 20261209, 96 Hermitian perturbations with traceless record blocks, zero successor block, and operator norm normalized to one. The inputs are I4/4 ± X/8, so their eigenvalues are at least 1/8 analytically. The code also verifies Hermiticity, positivity, and trace numerically.

All 96 recorded pairs have identical current restricted descriptions. All 96 happen to show nonzero next scalar contrast above 1e-10. This is a property of the frozen sample, not a universal statement that every hidden distinction is seen by this one scalar observable.

Maximum recorded errors are:

| Check | Maximum |
| --- | ---: |
| Common-effect prediction | 1.8041e-16 |
| Joint state/writer/observable conjugation covariance | 5.2736e-16 |
| Fully erased pair's subsequent state difference | 0.0 in this sample |

All are below the specified 1e-11 numerical gates. The executable refuses python -O so that scientific assertions cannot silently be disabled.

The joint-conjugation check demonstrates coordinate covariance of the statistic. It does not derive a physical orientation, sector identification, or coupling from the state.

## 6. Mathematical criterion and its limit

For current observable algebra \(\mathcal A\), equal present restrictions remain equal after one fixed U for all states exactly when

\[
U^\dagger\mathcal A U\subseteq\mathcal A.
\]

The necessity proof in PRINCIPLE.md uses the Hermitian orthogonal component of a pulled-back observable outside the algebra and small perturbations of I/d. Those are valid density matrices with identical present restrictions and different next expectations. The universal criterion follows from this proof, not from the finite numerical sample.

For one next scalar response only, the criterion reduces to \(U^\dagger Q U\in\mathcal A\). Its failure means the current restricted description is not dynamically sufficient for that response. It does not mean quantum-state evolution is non-deterministic when the complete input and unitary are fixed.

One expectation value is sufficient mathematical data for one specified output probability. That statement does not claim single-copy tomography, a new one-bit physical register, or a physical way to read the expectation before applying L.

## 7. Scientific limits that must remain explicit

1. **Prepared operations, not recovered native histories.** The two M matrices are comparison preparations from the existing handoff family. This test does not reconstruct them as an autonomously generated sequence of primitive events.
2. **Complete retained carrier is required.** The positive response uses the complete four-dimensional state. If only the scalar-plus-successor tuple survives physically, the erased-pair control applies and the effect is absent.
3. **Permanent superselection excludes the writer.** If the restricted algebra defines every allowed operation permanently, L lies outside it. The positive experiment assumes temporary current access and an independently available cross-sector writer.
4. **Coupling and invocation remain premises.** The program calls L explicitly. The block coupling and the sector identification are inherited candidate structure. Neither autonomous initiation nor destination choice is derived.
5. **No claim of indefinite recurrence.** The test uses the retained structure once. It does not preserve the old record forever or reproduce every power of the strict contraction with a fixed finite closed unitary.
6. **Conditional advance, not new fundamental physics.** The observable-algebra argument is standard quantum mechanics applied to this candidate. No new field, primitive law, clock, noise target, or physical Genesis mechanism is claimed.

## 8. Relationship to earlier reports

I inspected DEFECT_HANDOFF_MULTIPLICITY_BOUNDARY.md section 8, EVENT_COMMUTANT_HANDOFF_BOUNDARY.md sections 3–4, and MOVING_RECORD_RECURRENCE_NO_GO.md at the source commit.

They already establish that reusing a writer mixes an old record, that including the writer changes the static commutant, and that exact indefinite strict-contraction recurrence has a finite-dimensional obstruction. This experiment does not overturn those results.

Its concrete increment is the matched-current-readout witness: one common existing writer turns a retained internal distinction into a different response of the same reader. Under the user's weaker one-use objective, record alteration can be useful consumption rather than failure to maintain a permanent archive.

## 9. Reviewed byte identities

| File | SHA-256 |
| --- | --- |
| CONTRACT.md | ff3b0ed13aa721fdda6ae76f08f4da3482f9a6c9457964ad4015111c7c0d3a58 |
| PRINCIPLE.md | 7cf24232814deff89121aa2a921e6003cac7f30dc024efdb6a609aa11bdbb943 |
| replay.py | 93b4498e78f844d96778d196594aa29a83fac6f2a7ee5f8034dcc4aae57a4689 |
| results.json | 35c134cb9e53a03c2d23c5846e5eaa6172325a3b7b1ab7dc2c6e141dc84d891a |

No implementation defect affecting the bounded claim was identified. No additional random campaign is needed for this result. External peer review, complete inherited-stack CI, merge, and post-merge closure are not established by this review.

**Final status:** conditional one-use consumption supported; native bridge **NOT_DERIVED**; physical result **Not claimed**; scientific_breakthrough=false.

## 10. Final report and exact-evidence addendum

After the independent exact verifier completed, I inspected the finished RESULT.md and README.md, the full verify_exact.py implementation, exact_results.json, and exact_execution.log. I did not rerun or enlarge the numerical campaign.

The exact executable reconstructs both handoff states and the fixed-order unitary with exact arithmetic; it imports no production implementation. It checks the common restriction, the full response expression, the Heisenberg effect, the nonzero successor-trace contrast, the rational dephased control and complete-erasure control. Its radical interval calculation uses rational endpoints and integer square-root bounds, and certifies a strictly positive lower bound for the coherent response gap.

The recorded exact status is **PASS** with final exit code 0. The log's JSON payload is identical to exact_results.json. The log also discloses two earlier computational interruptions during unnecessary symbolic simplification, without presenting them as completed runs or hiding their occurrence.

The final report's values and formulas agree with the exact output and the reviewed source-import results. In particular, the coherent gap is approximately 0.06812328582673412, the dephased weights are 7/12 and 8/15, the dephased successor difference has trace -1/20, and complete erasure gives identical subsequent states.

The report and README preserve all material scope limits: unequal complete states despite equal current restricted descriptions; comparison process preparations rather than derived native histories; one unchanged common writer and reader; retained full carrier; no new single-copy reader or register; and no derived autonomous invocation or destination. The report correctly defines consumption as influence on a response, not loss of information from a closed system under a unitary. It also distinguishes the present restricted-state witness from PR263's identical complete-output witness.

No final-report inconsistency or unresolved code issue affecting these claims was found. The exact evidence closes the previously outstanding independent symbolic-verification item for this local audit. It does not establish external peer review or complete inherited-stack scientific closure.

| Additional reviewed file | SHA-256 |
| --- | --- |
| RESULT.md | 8b82fadc242a14019a2180f2516ccfdacfe4bdf7ef4e29af3315382d4366bf33 |
| README.md | 5b55ec9481cbc1ee851b850d7f02d2e4f62849d80476e60a434d81a39eb03c73 |
| verify_exact.py | b4f99a140339544a12954115375af30fab0b156335186180ac5ff4da9bdc49db |
| exact_results.json | 7f34dd8d8048e93bcc0658c1a84f5b6b77cac27b378add1ed18b14640b7e81ed |
| exact_execution.log | e42c087462dde25832419d0d95d9d2def23c1aad32bc13b38a274f18337b5f74 |
