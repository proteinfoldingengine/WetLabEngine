# Source audit: selection and invocation of the inherited handoff writer

Status: static source inspection and analytical deductions completed before the executable audit. This source inspection added no production mechanism. The separate numerical and exact verification runs are documented in RESULT.md and their execution logs.

Repository: `proteinfoldingengine/WetLabEngine`.

All quantum source and notes below are pinned at commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38` in `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`.

## 1. Finding

The source supplies a valid conditional writer and diagnostic calls. It does not contain a rule that derives that writer from the current handoff state, selects it against alternatives, or decides when to launch it.

The strongest positive distinction is that the coherent full state together with the inherited two-event tuple already removes the particular symmetry obstruction found for the state and sector projector alone. That removes one mathematical obstruction to selection; it does not supply an implemented selection or invocation law.

## 2. Exact source inventory

| Source / Git blob | Relevant input and behavior | Boundary |
|---|---|---|
| `event_commutant_handoff.py`, `69d7dda4c9807cb82458e47257eb152f951479e3` | `primitive_event_tuple(record_blocks, theta)` constructs two corank-one events per predefined record block. `common_fixed_projector(events)` and `loss_span_projector(events, indices)` recover active and record subspaces from supplied events. | The constructor takes capacity/layout and angle; the recovery functions do not select or launch a writer. |
| Same source | `closure_contraction()` returns the literal `M0=[[1/2,-1/3],[0,2/3]]`. `oriented_handoff_unitary()` calls this function, calculates its polar unitary, and forms its Julia completion. `local_writer_fixed_order()` multiplies that completion by a fixed sector swap. | These functions take **no H, Q, event tuple, or current-state argument**. |
| Same source | `global_writer(record_blocks,target_block)` embeds `local_writer_fixed_order()` into the supplied target block and final active block. `result_packet()` explicitly calls `global_writer(1,0)` and `global_writer(2,1)`. | Destination and invocation are supplied. No call to the event-derived projector functions feeds the writer. |
| `defect_handoff.py`, `c29f3de8ad63371c5e7f3616d2cfabc00993a9ad` | `common_transport_complement(M)`, `handoff_isometry(M)`, and `handoff_unitary(M)` construct a complement/isometry/unitary from a supplied contraction. `accessible_handoff_state(M,rho)` computes a restriction. | These accept **M**, not a retained full carrier state H. There is no `H,Q -> M` function. |
| Same source | `defect_handoff_channel_kraus(M)` constructs a qutrit channel; `apply_channel(kraus,state)` applies a supplied Kraus list. `result_packet()` chooses M and example states, then calls them. | A diagnostic application is not a native launch or state-dependent choice of channel. |
| `predictive_consumer.py`, `9ecbd92ccde7c8e60b245d5939551ed02e384ae0` | `active_event_projectors()` supplies three particular qutrit projectors. `full_qutrit_closure_amplitude()` returns the specifically ordered product `P0 @ P2 @ P1 @ P0`, whose active block is M0. | This establishes an ordered-projector representation of M0. It does not derive that triple or order from current H or from the two-event four-dimensional tuple. |
| Same source | `event_readings(lifted)`, `reconstruct_active_state(readings)`, and `next_success_weight_from_readings(readings)` compute expectations, reconstruct a real active state, and predict the next branch weight. | Exact expectation values are supplied classical data in this code; there is no single-copy acquisition or a physical expectation-to-generator interface. |
| `writer_gauge.py`, `1c1e00c499c292e7aff38e2e41c748c9d9daeb7f` | `phase_gauge(kraus,phases)` applies supplied phases; `pointer_state(kraus,state)` and `pointer_probabilities(pointer,basis)` compute a complementary record and readout in a supplied basis. | This explicitly audits implementation/reference dependence. It does not select a phase frame. |
| `closure_descent.py`, `b9d4f093c7bf84e2c6f94d9694972adeca1fa070` | `direct_rotation(p,q)` constructs a Kato rotation between two supplied equal-rank projectors when its metric is positive definite. `loop_holonomy(projectors)` composes an externally ordered loop. | No existing caller extracts `support(H)`, binds it and Q as the two arguments, chooses the rotation direction, and applies the result to the carrier. Such a binding would be an additional rule. |

The fixed-order formula is

\[
L_0=\begin{pmatrix}D_{\mathrm{out}}&M_0\\-V_0M_0^\dagger&V_0D_{\mathrm{in}}\end{pmatrix},
\quad
D_{\mathrm{in}}=\sqrt{I-M_0^\dagger M_0},\quad
D_{\mathrm{out}}=\sqrt{I-M_0M_0^\dagger}.
\]

Here `V0=polar(M0)` is **derived once M0 is supplied**; it is not a further independent parameter. The supplied structure includes M0 (or its particular qutrit triple and order), record/active identification and ordering, the embedding/destination, and the call itself.

## 3. Which event tuple is inherited?

For `primitive_event_tuple(1)` at the default angle,

\[
P_0=I-|e_0\rangle\langle e_0|,\qquad
P_1=I-|n_1\rangle\langle n_1|,\qquad
n_1=(e_0+e_1)/\sqrt2.
\]

The record plane is `R=span(e0,e1)` and the active plane is `A=span(e2,e3)`. The event algebra is `M2(R) direct-sum C I_A`; its commutant is `C I_R direct-sum M2(A)`. Q is recoverable from the tuple, but replacing the full tuple by Q discards its internal record-plane orientation.

The two four-dimensional events above are not the three qutrit projectors used by `predictive_consumer.full_qutrit_closure_amplitude()`. Source-level equality of their roles must not be inferred.

## 4. Scope of symmetry arguments on the PR264 states

Write the coherent handoff state as

\[
H=\begin{pmatrix}C&F\\F^\dagger&D\end{pmatrix},\qquad Q=I_R\oplus0_A.
\]

Both PR264 fixtures have diagonal C, D, and invertible diagonal F in their displayed coordinate basis.

### State and sector projector only

The symmetry `S=diag(1,-1,1,-1)` fixes each H and Q. It does not fix L0 even up to a global phase: its positive nonzero diagonal entries force the phase to be one, while conjugation changes the sign of the nonzero off-diagonal entry in the M0 block.

Thus **this exact L0 cannot be the value of a deterministic covariant unitary-channel selector with only (H,Q) as data** on these fixtures. This statement does not prohibit other state-dependent couplings and does not apply to data sets with additional orientation-bearing operators.

### Coherent state plus the full event tuple

S does not fix P1, so it is not a symmetry of `(H,P0,P1)`.

More strongly, every operator commuting with the event tuple has the form `X=lambda I_R direct-sum Y_A`. Commuting with H also requires

\[
\lambda F=FY_A.
\]

Invertibility of F implies `Y_A=lambda I_A`. Therefore

\[
\{H,P_0,P_1\}'=\mathbb C I_4,
\qquad C^*(H,P_0,P_1)=M_4.
\]

This is a positive **algebraic** result. If H is admitted as an operator generator, the full tuple's generated algebra contains L0 along with every other 4x4 matrix. It does not select L0 or demonstrate physical control over H as a generator. A quantum state is not automatically a controllable Hamiltonian or an available measurement. The source contains no state-to-generator interface.

The scalar-commutant statement treats P0 and P1 as individually specified operators. If only the event algebra is supplied as a set, a symmetry may normalize that algebra without commuting with either chosen generator. An unlabeled event set can also admit permutations of its elements. The commutant calculation is therefore not a no-normalizer theorem, and its interpretation must keep the allowed data and their group action explicit.

### Dephased state plus the full event tuple

After cross-sector dephasing, `Hbar=C direct-sum D`. The continuous symmetry

\[
G_\theta=e^{i\theta}I_R\oplus I_A
\]

fixes Hbar, P0, P1 and Q. A deterministic covariant **unitary channel** selected from these data must preserve sectors. Allowing a global phase for the unitary does not evade this conclusion: if `G_theta U G_theta^dagger=exp(i chi(theta))U`, differentiating and taking the trace after multiplication by U-dagger forces the infinitesimal character to vanish, so `[Q,U]=0`.

Consequently, these dephased data cannot select a cross-sector unitary by such a rule. This is a boundary for deterministic covariant unitary selection, not for all CPTP maps, supplied writers, or stochastic rules. The already demonstrated dephased consumption by supplied L0 remains valid.

## 5. What H and Q can already determine

For full-rank rho and an isometry W, `H=W rho W-dagger` has support projector

\[
P=WW^\dagger.
\]

Therefore `(H,Q)` determines the output-side preparation effect

\[
QPQ=MM^\dagger
\]

on the record plane and the cross-sector block `QP(I-Q)`. Invertible `F=QH(I-Q)` also has a covariantly defined polar partial isometry, which supplies a pairing of the two sectors. These are current-state mathematical structures, requiring no extra archival record.

They concern the preparation M that produced H. They do not identify the independently supplied next-writer M0. W itself is fixed only up to an input frame; for example `W -> W R`, `rho -> R-dagger rho R` leaves H unchanged. Even with rho held fixed, its stabilizer leaves ambiguity.

The existing Kato function could be evaluated mathematically on P and Q under its domain conditions. No inspected source implements that argument choice or its subsequent invocation. A formula computable from a density-matrix description is not by itself a state-dependent physical channel on an unknown single carrier.

## 6. Existing claims and novelty boundary

| Existing note / blob | What is already established |
|---|---|
| `CLOSED_PROCESS_SELECTION.md`, `14516a128eb0e2c5951761281becde3f3e1104b9` | A unique deterministic equivariant selection must be fixed by every symmetry of its full input. Applying this theorem to PR264 writer selection would be a concrete specialization, not a new general theorem. |
| `WRITER_PHASE_GAUGE_AND_CORRELATION_FUEL.md`, `eb0d7c08d9e25a7457747e2c6035d4f03ade698b` | Labeled branch CP maps do not determine a coherent phase frame; positive Kraus representatives are conventions unless implementation is supplied. |
| `EVENT_COMMUTANT_HANDOFF_BOUNDARY.md`, `d7b6c0c7294611e962e53c6a1254ae63b0b30639` | The event tuple selects sectors; adding a full-rank cross-sector writer collapses the static commutant; symmetric preallocation has a fresh-sector selector obstruction. It explicitly leaves the writer's dynamical origin open. |
| `PRIMITIVE_SYSTEMHOOD.md`, `133d33954903661b4c2687746e9f1797daf2224e` | Under its stated sharp-support assumptions, retained-state nondisturbance determines the Lueders branch and ordered projector multiplication. It explicitly does not derive which event occurs next or word order. |

The PR264-specific contrast is useful: coherence F is unnecessary for one-use influence under a supplied L0, but its removal restores a phase symmetry obstructing autonomous covariant unitary selection even when the two inherited events are included. Coherent H plus those events removes that obstruction; a physical selection and launch rule is still absent.

## 7. Structural comparison

The earlier `next_native_source/STRUCTURAL_CONSUMER.md` identifies `balance_route(rows,p)` at `demos/v16.54-parent-support-connectivity/mechanisms.py@0ba1284ade581267997882de2d4c723f2b9ee3a4` (blob `ab3541cba29d5e1ebd4fe6c56128daf020c1a81f`). That function recomputes eligibility from current groups and calls the next relocation inside one loop; its diagnostics are not read as history.

It is an already established constructive consumer with supplied topology, predicate, metadata access and initial invocation. Its scheduler is not present in the quantum sources and cannot be transplanted as a derived quantum law.

## 8. Recommended bounded statement

Within the inspected modules, no unnoticed existing caller supplies native writer selection. The audit does not close autonomy itself. A defensible next record can precisely separate:

1. retained state suffices to influence the next supplied interaction (PR264);
2. some current-state/event data remove symmetry obstructions to coupling;
3. selecting and physically launching a coupling is still not implemented.

The missing step is not full history reconstruction or permanent preservation of the record. It is the native operational use of the present state and inherited event geometry to determine and initiate a next interaction.
