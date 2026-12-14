# Can the renewal phase sign reach a receiver output without reporting the first record?

Follow the signed renewal comparison in ../renewal_phase_sign. Use the original nine-dimensional loss-pointer/carrier pair, original stopped writer and calibrated U. The two laws act as U(C±iD) on every contact. The first input is in C, so the first mixer acts identically. The earlier two-read experiment required correlating a first Fourier measurement with a later label. Here the first record can be discarded after a joint correction.

## Unchanged correction interface

Test the five correction matrices and transition_rows in stopped_record_correction/record_correction.py. All are real and block diagonal between first tag 0 and the remaining tags. This gives a source-specific obstruction even for complex inputs on pointer⊗span(n2,n0). In pointer sectors 1 and 2 the initial mixer takes one of the two real carrier rays to z. The coherent stopped encoding of z has only tag 0. The other ray can be replaced, after subtracting its z component, by one real direction orthogonal to z, whose encoding has no tag 0. Within either diagonal pointer block, the only phase between these two directions sits between tag 0 and its complement. Every tested correction preserves that division. Resolving the output tag or tracing the record removes the cross term, leaving a real diagonal pointer block. In sector 0 the two renewal laws coincide. Pointer sectors never mix. Subsequent real receiver legs preserve complex conjugacy between the histories of the two signs, and hence all their resolved probabilities agree at every finite depth. This applies to subsequent real corrections with the same resolved interface as well. It does not exclude other source operations.

## Positive control with no separate first-record readout

Use the reached quiet_in_plane input. On its coherent first record apply the adjoint of the original Fourier helper of dimension four on tags (0,1,3,4), identity on tag 2. Then apply the archived anchored joint direct rotation to that record and carrier. The Fourier block, operand delivery, order and second contact are supplied in this test. The unchanged direct rotation by itself is sign-blind. The composite leaves the complete first K2 branch intact on all inputs (matrix check). Stop any first hit, pool all misses and discard their record; the chosen input has unit survival to numerical precision. For the next two contacts use the corresponding signed mixer and original receiver with no further record rotations.

| First record treatment | Second label 3, plus / minus | Third-round first K2 hit, plus / minus |
|---|---|---|
| Coherent through the composite | 0.1119796812 / 0.1140633223 | 0.0416170782 / 0.0405752576 |
| Original labels dephased before the same composite | 0.1099027518 / 0.1099027518 | 0.0397306480 / 0.0397306480 |

The immediate K2 frequencies coincide for the two signs. Second labels 3 and 4 carry opposite differences. The subsequent first-hit difference is 0.0010418205 per input. The record-only rotation followed by discard also gives zero contrast, as expected from invariance under unitaries on a discarded subsystem. It is the subsequent joint action before discard that transfers the distinction into the receiver stream. The sign comparison uses the same externally supplied Fourier orientation in both arms. It is a test of phase relative to that orientation. It does not infer a preferred orientation from the preparation.

The result file also includes a five-label Fourier comparison (mixes the first hit with misses; a distinct diagnostic), the original correction family on five phase preparations, and a four-label control with the other corrections. In the loss-transport control the K2 effect is preserved but the post-hit carrier can rotate. The positive anchored control preserves the full K2 leg.

## Revision 19 scope

The result removes a separate first-record outcome and cross-run matching of two labels from the requirements of this phase-sign diagnostic. It retains access to the live coherent record before it is discarded, a supplied phase orientation, joint correction and invocation. The source caller does not implement the added four-label operation. Whether an occurrence provides the physical phase reference and couples the record back to its carrier on its own remains open. No Path-A P1 correspondence or physical entropy law is inferred.

Run `OPENBLAS_NUM_THREADS=1 python check.py` in this directory with the sibling modules in the same checkout. Author replay; independent review pending.
