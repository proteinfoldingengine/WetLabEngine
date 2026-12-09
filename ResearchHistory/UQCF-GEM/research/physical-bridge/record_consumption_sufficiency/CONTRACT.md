# Prospective test: one-use consumption of retained structure

Date: 2026-12-09. Focused mathematical/source audit, not certification of a numbered research stage or a physical Genesis mechanism.

Publication parent: 92d5b2694a7184988e4c1a9702428876443b19bd (PR263). Inherited implementation remains pinned at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38 (open draft PR225).

## Question and already-known reasoning

Parsimony does not require an old record to remain unchanged forever. Test whether ONE common existing writer makes a retained distinction influence the next response using the SAME already specified scalar-record-plus-successor readout. No recovery of the original event word is required.

PR111 follow-up 7568016783 already supplies two common-transport handoff states from rho=diag(4/5,1/5): M1=diag(sqrt(7/8),sqrt(2/3)); M2=diag(sqrt(1/2),sqrt(11/12))V90. They have equal restricted outputs (Tr C,D) with Tr C=5/6 and D=diag(1/10,1/15), but different full record blocks C1=diag(7/10,2/15), C2=diag(1/10,11/15).

Before numerical execution, analytical inspection suggests the archived local_writer_fixed_order L mixes this hidden distinction into the SAME next scalar record weight. Its top row is [sqrt(I-M0 M0*),M0], with inherited M0=[[1/2,-1/3],[0,2/3]]. The full pair has a predicted nonzero gap involving square roots. An exploratory hand derivation of the block-dephased control gives output record weights 7/12 and 8/15, gap1/20. These predictions are disclosed as already known reasoning, not preregistered discoveries.

Prior reports already show that writer reuse disturbs an old record and that permanent record preservation needs fresh capacity. This test asks whether that same disturbance can be one-use consumption instead. It does not overturn those prior theorems.

## Frozen primary test

Import byte-verified original defect_handoff.py and event_commutant_handoff.py. Construct both coherent H states with the original handoff_isometry; apply ONE COMMON local_writer_fixed_order matrix L to both via the original apply_channel with singleton Kraus tuple (L,). Keep L, record-sector projector, readout and invocation count fixed. Do not select any map using the hidden preparation label.

Verify current restrictions agree; compute the next record masses and successor blocks; verify the fixed Heisenberg effect B=L*Q_R L predicts exactly the same next scalar. Check the general reduced-state closure criterion: the current observable algebra A=CI_R direct-sum M_A is dynamically sufficient under L iff L* A L is contained in A. One scalar needs only expectation of B, not the historical word; B is not assumed readable before applying L.

Independent verifier: reconstruct the matrices and positive 2x2 square roots with SymPy, without importing the numeric production code. Prove a nonzero exact response gap and certify the simpler rational dephased control.

## Bounded implementation controls

Seed20261209;96 pairs of four-dimensional density matrices with identical current restrictions. Set rho+-=I4/4 +- X/8, where X is a normalized Hermitian matrix with traceless record block and zero successor block. Verify positivity, equal current restriction, trace preservation, and the effect formula for each. Store all case results. Independently conjugate state, writer and sector together to check scalar covariance. This finite domain tests implementation; it is not a universal proof.

Rejecting controls: identity writer gives no signal; actual complete restriction erasure C->Tr(C)I2/2 and cross-block F->0 makes the inputs identical and removes all subsequent contrast; dephasing F only distinguishes hidden record structure from cross-sector coherence; changed or mutated source hash must be rejected; explicit U_hand versus local L coordinate convention check. A change of writer or target between histories is invalid.

## Scope and stopping rule

No new record, reader, selector, event law or dimension is introduced into the inherited candidate. Diagnostic dephasing/erasure and comparison preparations are supplied controls, not native laws. The full coherent carrier, cross-sector writer, sector identification and invocation remain premises. If A is a permanent superselection algebra, L is not an admissible internal operation; this test applies only where the complete carrier and L remain available. It cannot by itself derive first occurrence, destination choice or autonomous invocation.

Stop after the exact result,96-case replay, controls, independent scoped review and publication. Native bridge NOT_DERIVED; physical result not claimed; scientific_breakthrough=false. Publish executable proof, complete results, source identities, logs and review in a draft PR and PR111. Do not imply complete inherited-stack CI, external review, merge or post-merge scientific closure.
