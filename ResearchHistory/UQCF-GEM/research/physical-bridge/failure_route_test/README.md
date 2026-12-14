# After a P0 failure, which archived transport gives the required receiver outcome?

## Question and source path

The preceding feedback_origin audit proposed two conditional P0 rechecks to test a possible failure-triggered interaction. This audit applies the original pointer-controlled canonical transport V at that failure, granting invocation in order to test the dynamics. Both rechecks pass. A second, already existing observable distinguishes V from the feedback coupling U.

All citations below refer to [the parent commit](https://github.com/proteinfoldingengine/WetLabEngine/tree/863979b1a85c1aa0344fb76a39c11e709f818e73/ResearchHistory/UQCF-GEM/research/physical-bridge). The four source blobs were matched to that commit.

- native_closure_entry/receiver.py, lines 33–35 and 79–82, constructs the stopped receiver legs and, separately, the archived pointer-controlled transport. Failure at the entry or terminal P0 emits carrier z.
- native_closure_entry/calibration.py, lines 39–40, constructs U by following V with a pointer-controlled carrier rotation.
- repeated_quiet_receiver/two_rounds.py, lines 92–110, pools resolved labels 0 and 3 in the ready stream. The caller applies U in feedback mode on its next loop iteration. This is the explicit connection in this implementation.
- defect_custody_transport/predictive_consumer.py supplies the original qutrit absorbing channel and its active block M.

## Test on the same failure output

Hold the initial calibrated contact and the stopped receiver fixed. Condition on a positive-weight P0 failure and vary only the follow-on operation. Let G=I tensor P0 denote the pass effect. Let J=B2* B2=I tensor |u><u|/3 denote the receiver's label-2 hit on the same ensuing read. V and U have exactly the same G effect on every input because the correction after V preserves P0. Restricted to a failure output (old pointer in state sigma, carrier z), their respective pointer effects are

| Next read | After V | After U |
|---|---|---|
| P0 pass | diag(1/2,2/3,0) | diag(1/2,2/3,0) |
| Receiver hit | diag(0,1/9,0) | 0 |

The original transport maps z in pointer sector 0 to a vector with passed component along x. In sector 1 the passed component is along d=(x+u)/sqrt(2), with squared norm 2/3. Its u weight is 1/3, so the hit effect gives 1/9 in this sector. Sector 2 leaves z unchanged. The calibrated correction aligns the sector-1 passed component with x. This proves the effect identities including coherent pointer inputs.

| Reached preparation | Failure label | P0 pass, both routes | Hit after V | Hit after U |
|---|---:|---:|---:|---:|
| quiet_x | 0 | 24/41 | 4/41 | 0 |
| quiet_in_plane | 3 | 5/21 | 5/126 | 0 |
| quiet_perp | 3 | 1/2 | 0 | 0 |

All probabilities in the table condition on the indicated failure of the current read. On quiet_x it occurs with certainty. This gives a diagnostic without postselecting a rare prior branch.

## Two attempted repairs

A single carrier-only unitary W preserving P0 must act unitarily within its two-dimensional pass plane. Eliminating the label-2 hit in the two occupied pointer sectors would map both x and d to the one-dimensional line orthogonal to u in that plane. Their linear independence rules this out. This obstruction is for a common, gate-preserving reversible correction. It does not cover every channel or a unitary acting jointly on a pointer and carrier.

For the existing absorbing channel A, use its active contraction M=[[1/2,-1/3],[0,2/3]]. The trace transferred into z cannot produce a hit, and <u|M=(2/3)<u| on the active plane. Thus A*(J)=(4/9)J after extending by identity on the pointer. On a false-hit input with initial probability h, any finite n applications leave probability (4/9)^n h. In the infinite-depth limit the P0 pass weight also tends to zero because the eigenvalues of M are 1/2 and 2/3. Repeated absorption cannot recover the positive target gate rate together with exact silence.

## Thesis evidence and remaining test

The failure identifies where a conditional coupling could act. Its immediate pass statistics leave the orientation within the pass plane undetermined, and that orientation changes a later outcome inside the same receiver. Any candidate native handoff must reproduce the resolved hit as well as P0. The strongest reached control here is quiet_x, where the first failure occurs with certainty and the two candidate routes differ by 4/41 in the next hit. The open source-level target is an inherited handoff supplying the needed sector-dependent alignment before the surviving carrier reaches that read. Trigger, coupling selection and native_bridge_status remain unresolved. This result tests the archived receiver chain and two specific repairs. Independent verification is pending.

From the branch root, run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/failure_route_test/replay.py` with NumPy and Python assertions enabled. The included result.json records 44 checks, including the two full operator identities for the absorption channel, compressed effects, and the finite iteration controls.
