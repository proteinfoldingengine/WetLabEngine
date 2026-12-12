# Coherent record control: exact tensor support and retained-bit boundary

**Status:** GPT-only exploratory mathematical/source-formula audit. Native bridge NOT_DERIVED. No Gemini, independent review, physical experiment, or CI. Continues [PR314](https://github.com/proteinfoldingengine/WetLabEngine/pull/314) and Aaron's event-local objective.

## Inherited source and scope

Immutable archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8:
- [v15.15 coherent_records.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.15-coherent-records/coherent_records.py), blob fdf5367b11729fc1e2bfccd8d8daa2a0c7209049.
- v15.14 adaptive.py blob 44a87e4cc5bcf531ef7798aadab5d9dbba3482cb, and v15.13 vendored source blob 95d0303d617422d74e61ae017f0354233ec9454b.
- [PR314 audit](../event_local_readiness/audit.py), blob 6f39b584fe5d6d7bb07538ad6695e059c15b043a, verified by the new executable before importing this independent reconstruction.

Credit the prior original coherent-record demonstrator, October record_consumer_trace, selective_record_consumer, and Dec8 quantum_record_access_review. The original v15.15 explicitly supplies four diagnostic record qubits and the conditional controller. This packet does not derive those resources or repackage the original dilation as a new result. It independently reconstructs the actual controller/copy formulas and tests the minimal tensor support of the specified B2 gate and the importance of the retained record using matched product calibrations. Original complete Python modules were inspected, not executed in this packet.

## Exact factorization

In memory/system ordering (mA1,mA2,mB1,mB2,A1,A2,B1,B2), the inherited controller_gate('B2') is a direct sum over all four-bit memory strings. In each block, the system operation is

    V_h = exp[-i 0.6 (-1)^h Y_B2] U_B2,  h = mA1.

The original B2 unitary U_B2 acts on system B1,B2 only. The other values supplied to instrument through READS are checked for presence and admissibility, but B1 memory value does not enter the B2 matrix. The original copy_gate('B2') XORs system B2 into mB2. Hence the complete inherited gate acts nontrivially only on mA1,mB2,B1,B2; it is identity on the other four qubits. In particular no classical A1 outcome label is an argument to this fixed gate. The previously declared memory-to-B2 quantum control is still a supplied connection.

Writing C for the B2 copy gate on its local operands, the gate has the form

    W = sum_(h=0,1) |h><h|_mA1 tensor W_h,
    W_h = C (I_mB2 tensor V_h).

After tracing out mA1 and other spectators, the B output depends only on the two subnormalized diagonal memory blocks of the relevant joint input,

    rho_B' = sum_h W_h <h| rho_(mA1,B) |h> W_h^dagger.

Thus removing off-diagonal mA1 coherence does not change this B output. The retained binary control value is sufficient on a selected branch with the local operands fixed. For arbitrary correlated inputs, the two joint diagonal blocks, not merely the distribution of the bit in isolation, determine the output. This is a property of the specified controlled gate, not a general quantum/classical equivalence or a physical memory lower bound.

The full-matrix audit uses normalized partial trace followed by tensoring identity to test the factorization. Its Frobenius residual is 4.4324e-15. Dropping any one of the four active qubits gives nonzero residual (9.03428, 11.31371, 1.43212, 13.16230, respectively). These are tests of exact identity-factor support for this particular supplied gate, not a proof of global minimality over equivalent circuits, encodings, or physical mechanisms. Controller blocks with equal A1 memory values match exactly; differing values have Frobenius difference 4.51714.

B1 memory does not control the matrix, but B1 system does participate. The full B1/B2 gate commutator has norm 2.37472. One cannot drop the original event-readiness condition merely because the B1 memory value is not used by the matrix. Its schedule/actuality contract remains supplied and distinct.

## Executed event-local diagnostic

Use the original B1 selected-state formula and its two possible outcomes b. As in PR314's calibration, form the product of A and B marginals on that prefix, with memory mB1=b. This is an explicitly supplied diagnostic preparation. Apply the reconstructed original A1 gate and select each positive-weight mA1 sector h. The A1 system projector has the corresponding value with probability one. Both source outcomes leave identical complete B factor plus B-memory marginals within tolerance.

Apply the same B2 gate, with no classical h parameter and no future endpoint. Compare alternative inputs obtained by tracing out a nominated qubit and replacing it by a blank. These are diagnostic interventions, not admitted historical events. In particular erasing the source system A1 value or B1 memory may violate the original retained-record support invariant. They test the gate's functional dependency, not a native event that erases the actual committed receipt.

| Fixed B1 value | A1=0 B2=0 probability | A1=1 B2=0 probability | After blanking A1 memory (both) |
|---|---:|---:|---:|
| 0 | 0.10546884989141365 | 0.7290090700095446 | 0.1054688498914137 |
| 1 | 0.1247326472506099 | 0.717827229698919 | 0.1247326472506099 |

Replacing system A1 by a blank leaves those output laws and B output states unchanged. Replacing B1 memory leaves the B2 record and B system output unchanged (the erased B1 memory itself is not compared as an unchanged output). Replacing A1 memory eliminates the distinction between h arms. The complete B-with-memory trace distances before B2 are below 4e-16 and afterward 0.7550256083 and 0.7181599253. After blanking A1 memory both distances are below 4e-16. On the unselected source state, the B output with or without A1 memory dephasing agrees exactly in the computation.

No source label is supplied to the continuation gate: it is encoded in the supplied memory state and consumed by the existing quantum controller. No claim that the control can be implemented on B alone, that an independent observer receives the record, or that a physical action is initiated by the source event follows.

## Parsimony and first unsupported correspondence

The concrete consumer can operate without access to the source system's A1 value or full event history. In this architecture its remote operand is one retained record qubit, and the receiver's reduced response uses its diagonal sectors. This narrows a candidate association: the committed occurrence needs to produce a consequential state on that particular existing control factor, and the factor must actually be available to the receiver operation.

The original memory, record copy gate, control wire, four-qubit preparation, selected outcome, gate invocation, and quantum factor identification are supplied. No derivation maps the native P1 event/grade/overlap record to this memory factor or earns the remote coupling. The authentic six-vertex active/quiet and coherent quantum quiet milestone controls are not passed or replaced by these diagnostic interventions. Do not conclude the event itself creates the read relation; the relation is in the inherited gate definition.

Next: seek an unchanged native occurrence-bound record writer and control association on the same provenance-bearing object, or state the exact missing operational premise. Do not add a memory gate, a READS declaration, or an externally selected receiver. No clock, metric, gravity, or physical activation law inferred.

## Reproduction

Run python audit.py with NumPy and the PR314 audit file at the relative path (or --baseline pointing to its verified bytes). Executed local audit Git blob 0b19236c66e22b1dd1da7bf7e4aaa879c2ef4976; actual full stdout Git blob 7937674e0aae08e42fbef9bb36447166deee0475. Published result.json is a transcription of those numerical results. No original full module execution or new independent acceptance. Native bridge NOT_DERIVED; complete_native_example_qualified=false. Draft/unmerged.
