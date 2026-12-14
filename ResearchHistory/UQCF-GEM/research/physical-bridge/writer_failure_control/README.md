# Recovering the failure control from the writer

Parent commit 7addf7fe4e9d9c8839be5c58170f3723cc4fa240 reconstructed the calibrated operation U on the P0 failure domain using the input effect of the named first loss. Here the native writer supplies both the controllable record sector and the alignment line. The construction assumes the carrier gate P=P0, the archived pointer-controlled transport V, access to the coherent stopped writer, and a physical contact assembled below. It tests one contact.

## Which record can control the action?

Write W=sum_i |i> tensor K_i for the original carrier writer and lift by identity on the old pointer when needed. Form the matrix M with row i equal to the vectorized entries of P K_i. The projector E onto ker(M*) is the largest record subspace for which projecting the record into that subspace leaves zero carrier pass amplitude for every input. Indeed, record vector v gives the pass operator sum_i conjugate(v_i) P K_i. In the native basis only rows 1,2,4 are nonzero and they are linearly independent. Thus E is exactly the span of 0 and 3. A unitary change B of the coherent record basis gives M'=BM and E'=BEB*. No supplied list of labels is needed if the writer is known. Access to its record output remains physical input.

## Which carrier direction should be preserved?

Compress every writer leg to the pass plane, A_i=P K_i P. A common invariant line for the A_i must be annihilated by every commutator [A_i,A_j], because induced operators on a line are scalars. For this writer the intersection of those kernels inside P is a single line X, and direct substitution verifies that X is invariant. In the archived coordinates all A_i preserve x. A_1 acts as diag(1/2,0) on (x,u) while A_2 sends u to a vector with nonzero x component. Their commutator has rank one on that plane. This proves both existence and uniqueness. Unitary mixing of Kraus rows preserves their linear span, hence all common invariant subspaces. Unlike the prior operand selection, this characterization uses no designated loss leg, external target direction or downstream hit statistic.

Use joint gate G=I tensor P and Q=I-G. Let S project onto range(GVQ), D onto range((I tensor X)S), and R=direct_rotation(S,D) from the unchanged subspace helper. X is the same projector as the original first-loss input support on the carrier. The parent amplitude identity therefore gives RVQ=UQ. For the joint stopped writer W (now including the old pointer), one fixed contact

    C = E tensor RV + (I-E) tensor I

satisfies C W = stack(U B0, B1, B2, U B3, B4), with B_i the lifted original legs. The identity holds on amplitudes, including superpositions and arbitrary entangled references. The contact uses the existing output sector coherently without an external classical read or case switch. The replay checks the entire matrix, and repeats the calculation after 12 independent pairs of complex unitary changes of record and carrier coordinates. This covariant characterization requires knowledge of the writer as an operator. An individual output sample does not provide its matrix.

## Why a native handoff is still needed

On the reached quiet_x preparation the first read emits record 0 with certainty and leaves carrier z. Doing nothing to that output gives next P0 probability zero. The constructed contact gives 24/41. The same gate, writer and record are compatible with both choices.

Moreover **24/41 of the desired joint output lies outside range(W)** on this preparation. In record 0 the bare writer can emit only z, and every old pointer state tensored with z is written entirely into that record. Thus the only part of the target record-0 output still in range(W) is its z component. Its weight is 17/41. Any preprocessing of the input followed by this same writer leaves the output supported in range(W), even with an upstream auxiliary which is subsequently ignored. Consequently no such upstream-only substitution can implement the desired joint handoff. This bound concerns custody of the original record and carrier together.

The source repeated_quiet_receiver/two_rounds.py still groups branches 0 and 3 explicitly and chooses feedback on its next iteration. The coherent writer helper joint_opening_continuation/record_dilation.py stacks the supplied legs and returns the isometry. Neither source call executes C on that output. The scientific target is now a downstream or at-emission inherited coupling on the retained record, old pointer and carrier that passes the 24/41 range test and reproduces the coherent branch map. The mathematical availability of C does not force it to occur.

Run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/writer_failure_control/replay.py` from the branch root with NumPy and assertions enabled. The result records 111 checks and the largest matrix residual. Author-run model evidence, independent review pending.
