# Source trace for a rule that supplies and uses the connection

## Result and scope

The inspected source supplies the individual writer, noncommuting event, absorber and transport helpers. It does not contain a live procedure connecting the same object through writer, intervening carrier event and second writer, or binding the resulting record to the absorber's axes. This is a bounded source finding, not an archive-wide impossibility theorem.

The inventory contains all 29 Python files in the existing PR #267 source index, comprising 27 production modules and two record-dilation diagnostics. Six additional verifiers and the separate historical coherent controller were inspected, giving 36 hash-verified files. The qutrit source is frozen at `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. The historical controller is separately frozen at `3b753e2501e210fe8c71f1e03821035693ce299f`. Every file's original Git blob and URL are in inventory.json.

No new #111 comment appeared after the existing 14:21:07 UTC review notification at the time of this check. This source investigation does not redo the larger structural gain sweeps.

## Actual call paths

| Interface | Inspected caller | Supplied data and execution boundary |
|---|---|---|
| record_dilation.coordinate_plane_instrument | verify_record_dilation module body and record tests | Builds the fixed diagonal Kraus tuple. No source record or receiver object selects its invocation. |
| record_dilation.isometry_from_kraus | verify_record_dilation and one normalization test | Stacks the supplied tuple once into a 9 by 3 array. The callers check its isometry identity. They do not pass a live joint state to a second write. |
| predictive_consumer.active_event_projectors | full_qutrit_closure_amplitude and event_readings | Returns a fixed three-projector tuple. The closure hard-codes P0 P2 P1 P0. No record-dependent intermediate event is selected. |
| primitive_systemhood.sequential_unnormalized | verify_primitive_systemhood.main | Applies a supplied list of projectors. The verifier declares history = [p1,p2,p0] before the call. It has no record-writer handoff. |
| predictive_consumer.qutrit_absorbing_channel_kraus | predictive_consumer.result_packet, reached by verify_predictive_consumer | Accepts the supplied 2 by 2 contraction and constructs the 3D absorber. The result packet supplies a lifted active state and applies the channel to that state. It neither constructs nor accepts the 9D writer fibers. |
| event_commutant_handoff.global_writer | its own result_packet | Calls global_writer(1,0) and global_writer(2,1). The target block is a literal argument. This is a separate direct-sum model. |
| subspace_holonomy.direct_rotation and polar_split | loop_holonomy and named verifiers | Receive projectors, amplitudes and supports as arguments. They provide a numerical map for their declared domain. They do not acquire those operands from the carrier or invoke the resulting map on a live receiver. |
| event_geometry.canonical_transport | triangle_holonomy and verify_event_geometry | Acts on declared distinct nonorthogonal rank-one rays. The verifier supplies three test rays and their order. |

The complete direct-call list, expressions and source locations are retained in results.json. The scanner records direct named calls, including attribute names. It is not a general alias analysis or a proof about dynamic Python execution. An additional text search found no eval, exec, importlib, getattr, globals or other dynamic-call construction in this bounded inventory. The separate outside harness here is of course itself an invocation supplied by the researcher.

The individual ingredients for the parent's proposed writer-event-writer test are therefore inherited matrices. Their sequence, factor embeddings, retention of both records and invocation are new test composition. A successful orientation-generation calculation would establish a conditional construction from stock ingredients, with these resources counted explicitly.

## The existing transport helper cannot directly identify S with T

This is a narrower executed obstruction to one possible shortcut.

For the original record isometry V and its cyclic antisymmetric partner J, set S=VV†, T=JJ†, Q=S+T. These rank-three projectors are orthogonal. The existing direct_rotation requires

\[
I-(P-Q)^2>0.
\]

At the proposed inputs S and T, its metric is instead

\[
I-(S-T)^2=I-S-T=I-Q.
\]

It has rank three and nullity six. The unchanged function raises its documented domain exception. All three calls of canonical_transport on the corresponding rays v_j and w_j also reject them as orthogonal. Thus the archive's canonical nonorthogonal transport does not automatically produce the needed orthogonal-sector return.

The loop-specific polar_split helper also rejects both VJ† with supplied support T and ST=0 with that support. This is not a proof that VJ† is non-injective on T. It is an isometry from T to S. The helper's completion formula adds I-T, which is suitable for its closed-support loop domain and does not make a unitary for this cross-support map. One must not interpret its exception as a universal no-transfer theorem.

A positive domain control supplies the intermediate ray (v_0+w_0)/sqrt(2). The unchanged direct_rotation maps v_0 to that ray with Frobenius projector error 1.70e-15. The supplied intermediate is precisely additional alignment information. The code has no rule choosing it from the physical state.

All six expected domain rejections and the positive control passed. These are preserved rejecting controls, not unreported numerical failures.

## The older coherent controller is real, with declared wiring

The historical file has an actual chain from encoding(schedule) through event_gate(event) to controller_gate(event). The controller builds a block-controlled system operator using bits from the supplied four-qubit memory and the explicit READS dependency map. copy_gate writes a designated event bit, and encoding composes the sequence in a supplied schedule. The initial_joint function occupies only the zero-memory sector.

This is a genuine conditional-use implementation in its own declared 256-dimensional system-plus-memory space. Its own docstring explicitly identifies four diagnostic quantum record registers as supplied. The source does not identify those registers with the original qutrit writer, infer a receiver from the qutrit relation, derive the READS map or select the schedule. It is a useful positive control for what a caller would look like. It is not the missing qutrit binding.

The file was read and included in the call inventory. Its complete import graph and historical audit were not executed in this follow-up.

## Reproduce and source pins

Run `python check_source_trace.py` in this directory. It verifies the Git blob hash of every cached file before static inspection, executes the original transport functions on the stated negative and positive inputs, and writes results.json.

The script requires NumPy. It introduces no source modification, dynamic dispatcher, new reader or inferred physical law. The source files are unchanged copies.

Principal frozen source links are

- [Qutrit source directory](https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization).
- [PR #267 source index](https://github.com/proteinfoldingengine/WetLabEngine/blob/f3e3ab5e066817679f6bccbd81e530ae65f4dc82/ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/source_cache_index.json), blob `4ae184e4e7658130e50971f547e9a5e277b8ca33`.
- [Historical coherent controller](https://github.com/proteinfoldingengine/WetLabEngine/blob/3b753e2501e210fe8c71f1e03821035693ce299f/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/baseline/baseline/coherent_records.py), blob `fdf5367b11729fc1e2bfccd8d8daa2a0c7209049`.

## Consequence for the approved target

The next substantive step must establish how the record physically reaches one of these interfaces with the needed arguments and domain. The existence of a callable Python helper does not show that the modeled system supplies its inputs or initiates it. The proposed intervening noncommuting event can be evaluated as a conditional resource-generation path. If positive, it should be followed by an explicit consumer and a source path that supplies the composition without an added scheduler.
