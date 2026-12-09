# Static source audit: retained state, closure and handoff

## Scope and outcome

Inspected eight complete Python modules from `proteinfoldingengine/WetLabEngine` at scientific source commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. Their repository prefix is `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`. Exact source files and Git blob identities are listed in `source_manifest.json`. This is a source inspection, not a new numerical experiment or an exhaustive audit of the repository.

**No implemented chain in these modules takes a live weak-event output and derives, writes, then consumes a separately accessible noncommuting relational operand.** The modules provide conditional constructions and diagnostic calculations. Their event words, closure operator, record sectors, destination, or readout are supplied as arguments or fixed in code. There is no cross-module call chain among the inspected modules: each imports only Python standard-library facilities and NumPy.

This outcome does not deny conditional predictive memory. A supplied next weak event updates the same current quantum state. A supplied fixed coherent handoff is an isometry and can preserve all distinctions between its input states. The absent part is a demonstrated native source of the additional operand and its use in selecting or launching the next interaction.

## Function-level ledger

| File and operation | Supplied or fixed input | Computed / returned object | Access boundary |
| --- | --- | --- | --- |
| `weak_ray.py:branch_update(rho,p,eta)` | Current density matrix, rank-one projector and strength | Conditional density and normalized updated matrix | `p` is an argument. It is neither returned as a record nor derived from `rho`. |
| `weak_ray.py:sequential_update(rho,outcomes,eta)` | Initial state, externally iterable ordered outcomes and strength | Product density and final state | Order and every event are obtained from `outcomes`; the routine does not emit a next event or a record of the last one. |
| `closure_descent.py:direct_rotation(p,q)` | Two equal-rank projectors | Kato direct rotation | The second operand is already supplied. No state-to-projector writer is present. |
| `closure_descent.py:loop_holonomy(projectors)` | Complete ordered projector list | Product of direct rotations, including closing last-to-first rotation | Both the ordering and the closure are imposed by the input/list traversal. |
| `closure_descent.py:spectral_pinching(normal,matrix)` | Normal operator and matrix to pinch | Conditional expectation onto the normal operator's commutant | It acts on a state only after the holonomy/normal operand is supplied. No caller in this module couples this to weak-event execution. |
| `closure_descent.py:orientation_operator(unitary)` | Nontrivial unitary | Normalized Hermitian imaginary part | A relation can be computed from an available unitary. The function does not establish that the unitary is retained on the live carrier. |
| `predictive_consumer.py:active_event_projectors()` | Fixed vectors encoded in function body | Three rank-two qutrit projectors | The readout family is fixed by code. |
| `predictive_consumer.py:full_qutrit_closure_amplitude()` | The fixed projector family | `P0 @ P2 @ P1 @ P0` | Event order is fixed in the multiplication expression. This is distinct from Kato direct-rotation holonomy. |
| `predictive_consumer.py:canonical_qutrit_lift(tau)` | A subnormalized 2x2 state, fixed anchor/active coordinate split | `diag(1-Tr(tau),tau)` | State storage is explicit. Its physical preparation, anchor access and source of trace weight are not derived here. |
| `predictive_consumer.py:event_readings(lifted)` | Full lifted matrix | Three exact expectation values for the fixed projector family | These are mathematical expectations evaluated from the matrix, not an implemented single-system measurement/tomography protocol. |
| `predictive_consumer.py:reconstruct_active_state(readings)` | Three expectation values | Real-symmetric active matrix | Reconstruction formula is sufficient on its stated real-symmetric family. It is not a general complex-qubit reconstruction and does not recover an actual last weak event. |
| `predictive_consumer.py:next_success_weight_from_readings(readings)` | Three readings and coefficients fixed in code | Absolute success weight for fixed closure | Conditional future prediction; no next-event generation. |
| `predictive_consumer.py:qutrit_absorbing_channel_kraus(contraction)` | A 2x2 contraction and fixed coordinate split | Three-or-fewer channel Kraus operators | Supplies an open-system state-level completion. The caller invokes the channel through `apply_channel`. |
| `defect_handoff.py:common_transport_complement(contraction)` | Invertible contraction `M` | `N=V sqrt(I-M†M)`, where `M=V|M|` | Derives a complement from a supplied process operator. It does not derive `M` from a live retained state. |
| `defect_handoff.py:handoff_isometry(contraction)` | Same contraction and direct-sum output convention | `W=[M;N]` | A matrix representing a conditional coherent writer. Record/successor sectors are defined by stacking. |
| `defect_handoff.py:handoff_unitary(contraction)` | Contraction and fixed block layout | Julia completion with successor polar transport | The extra sector and block conventions are supplied. Construction alone does not enact the unitary. |
| `defect_handoff.py:accessible_handoff_state(contraction,state)` | Both process operator and input state | Record weight plus subnormalized successor state | Computes an already stipulated restriction to a scalar record algebra plus active matrix algebra. Returns no independent last-event projector. |
| `defect_handoff.py:defect_handoff_channel_kraus(contraction)` | A 2x2 contraction and fixed qutrit anchor | Kraus representation routing complementary weight into anchor | The code describes this as open-system dynamics. Invoking it and resolving an outcome are separate issues. |
| `event_commutant_handoff.py:primitive_event_tuple(record_blocks,theta)` | Number of record blocks, angle and coordinate layout | Two corank-one events per constructed 2D block | This creates the test family from predefined blocks. It does not receive a weak trajectory or infer its actual events. |
| `event_commutant_handoff.py:common_fixed_projector(events)` | Entire event tuple | Common fixed subspace projector | An intrinsic function of an available tuple; actual availability of the tuple is a premise. |
| `event_commutant_handoff.py:commutator_graph_components(events)` | Entire tuple and its indexing | Connected components of the noncommutation graph | No writer consumes these components to select a destination. |
| `event_commutant_handoff.py:loss_span_projector(events,indices)` | Tuple plus selected event indices | Projector onto selected losses' span | Indices remain supplied. |
| `event_commutant_handoff.py:oriented_handoff_unitary()` | Closure matrix fixed in `closure_contraction()` | 4x4 handoff unitary | Does not take a live carrier or the event tuple as input. |
| `event_commutant_handoff.py:global_writer(record_blocks,target_block)` | Number of blocks and explicit target index | Fixed local writer embedded in chosen target+active block | No live state, retained weak-event data, graph component or common-fixed projector is read to resolve the target. |
| `event_geometry.py:canonical_transport(p,q)` / `triangle_holonomy(p,q,r)` | Independently supplied ray projectors in ordered positions | Canonical transport / ordered holonomy | Establishes geometry conditional on available operands, not their autonomous production or retention. |
| `process_phase.py:loop_amplitude(p,q,r)` | Three projectors | `p @ r @ q @ p` | Ordered process amplitude computed from external arguments. |
| `process_phase.py:coherent_port(first,second,relative_phase)` | Two process amplitudes and relative phase | Coherent recombination | A supplied coherent comparison is an extra resource, not a readout determined by one retained state. |
| `writer_gauge.py:pointer_state(kraus,state)` | Chosen Kraus representatives and state | Complementary pointer density matrix | Cross-branch phases follow the supplied Kraus representation. The pointer is not generated by `weak_ray.branch_update`. |
| `writer_gauge.py:pointer_probabilities(pointer,basis)` | Pointer and readout basis | Probabilities in that basis | Readout basis is supplied. `phase_gauge` separately accepts the chosen phase list. |

## The apparent sequence is not an executed connection

The descriptive chain “weak event → closure → predictive consumer → handoff → commutant” is a research interpretation across modules. The source does not implement it as one ongoing object or process.

`weak_ray.py` does not import or call any of the closure or handoff modules. It only updates a local state variable while iterating the caller's outcomes. The returned product density is a numerical accumulator; it does not come with a mechanism that physically reads it.

`predictive_consumer.py`, `defect_handoff.py`, and `event_commutant_handoff.py` each define their own `closure_contraction()` returning the same literal 2x2 matrix. They do not consume an ordered amplitude retained by `weak_ray.sequential_update`. `predictive_consumer.result_packet()` builds its own fixed example, expectation values, and channel. `defect_handoff.result_packet()` likewise supplies its example state and fixed closure. `event_commutant_handoff.result_packet()` separately constructs one-record and two-record event tuples, then calls `global_writer(1,0)` and `global_writer(2,1)`. These explicit choices are diagnostic orchestration.

Within `event_commutant_handoff.py`, the existence of event-derived projectors is useful conditional mathematics. But `global_writer` does not call `common_fixed_projector`, `loss_span_projector`, or `commutator_graph_components`. It embeds the local writer using the integer `target_block`. Consequently the routine cannot be cited as demonstrating that a live relational disagreement chooses or initiates its own destination.

## Persistent-state and mutation audit

No inspected module defines a persistent mutable state register, cache, object instance, event log, global accumulated amplitude, random generator, callback scheduler, or singleton history. Module-level values are imports and numerical tolerance constants. Working lists and arrays are local to function calls. `np.asarray` can share a caller's storage, but the relevant routines do not write historical information in place into those argument arrays. Outputs arise through matrix operations, allocation, stacking, or copies.

`sequential_update` accepts a general iterable. A stateful generator could therefore supply outcomes, but that would be a caller-provided mechanism outside the inspected function. It is not evidence of hidden native access. The caller may also keep the list of projectors after return. That caller-side retention must be declared if later code consults the actual last event.

## Required matched-history controls

When two histories return the same `(weight,state)`, a valid access test must give the downstream routine the same other inputs. Running one state through a map constructed from its first history and the other through a different history-dependent map silently restores the discarded information through the map choice. The same issue arises if the histories receive different target indices, readout bases, Kraus gauges, sector embeddings, or last-event projectors.

For these modules, the controlled comparisons are:

1. Same retained state, same supplied next projector and strength for `branch_update`.
2. Same lifted state and the same fixed `event_readings` family.
3. Same retained state and the same contraction for an invoked handoff/channel.
4. Same complete input matrix and the same `record_blocks,target_block` for a writer.
5. Any stronger history-dependent writer comparison must identify the process operator as an additional available operand. It cannot be interpreted as recovery from the state alone.

A mathematical theorem may compare `W_M` with `W_M'` to determine what their outputs retain. That is a useful diagnostic about the family of writers. It is not proof that either writer is selected by the system. The two questions should remain explicitly separate.

## Claim boundary

Supported: conditional current-state propagation, conditional readout of a fixed predictive family, canonical matrix constructions from supplied ordered operands, and source-level identification of which operands are not produced internally.

Unsupported by these inspected modules: native creation or selection of the next event, self-selected target block, physical production of a separately accessible event record, autonomous handoff from the weak update into the closure or writer, or a universal impossibility for all possible richer dynamics.

No new numerical scientific execution was performed for this audit. Native bridge status remains `NOT_DERIVED`.
