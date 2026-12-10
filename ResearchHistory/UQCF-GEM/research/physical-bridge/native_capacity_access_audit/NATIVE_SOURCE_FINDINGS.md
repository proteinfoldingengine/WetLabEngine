# Native capacity and access: bounded source findings

## Status and conclusion

This note records the static source inspection after PR #266. That inspection imported or ran no scientific module and changed no archived source. Subsequent scientific runs and publication belong to the separate execution and result artifacts; no numbered-stage closure is claimed.

The live `research/genesis-covariant-actualization` branch remains at `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. The bounded scope is the 27 non-test, non-verifier Python modules directly under `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`, plus the named supporting notes and record-dilation test/verifier. All 34 cached files match their exact Git blob identities; `source_cache_index.json` and `source_inventory.json` retain the evidence.

**No native producer-to-consumer connection was found within that scope.** The archive contains mathematical isometries and unitary builders with extra sectors. Its diagnostic callers insert an initial state into a selected sector and set the other amplitudes to zero. The record-dilation helpers return arrays for a dilation or reduced state; they do not return a physically accessible purifying environment, a clean auxiliary preparation, or a receiver operation that consumes one.

This is a bounded source finding. It does not establish a repository-wide impossibility, deny a possible correlated resource, or prove that every physical implementation requires an added independent qubit.

## 1. The actual carrier–record preparation

`record_dilation.py`, blob `2b722dc944b0c36361265fcdc6e37bc2d841067b`, exposes these relevant interfaces:

| Interface | What it returns | Resource/access boundary |
| --- | --- | --- |
| `coordinate_plane_instrument()` | Three 3x3 Kraus arrays | The instrument is specified; no environment state or activation rule is returned. |
| `isometry_from_kraus(kraus)` | `np.vstack(kraus)`, a 9x3 isometry in pointer-first array order | This is a representation of the joint preparation, not a producer of another addressable subsystem. |
| `pointer_state(kraus,rho)` | A 3x3 reduced coherent pointer density matrix | This trace calculation exposes the reduced record only. |
| `dephase_pointer(pointer)` | `np.diag(np.diag(pointer))` | Off-diagonal entries are removed in the returned matrix. No dilation of that removal, environment output, reset state, or environment handle is returned. |
| `instrument_channel(kraus,rho)` | A 3x3 reduced carrier matrix | The complementary output is absent from this interface. |
| `record_projectors(outcomes)` | Outcome projectors | These identify labels; they do not initiate coupling or produce auxiliary capacity. |

The AST inventory finds no import of `record_dilation` and no direct call to `isometry_from_kraus` or `dephase_pointer` in the 27 modules. The only direct `record_projectors` call is internal to `max_record_commutator_norm`. The archived `verify_record_dilation.py` and `test_record_dilation.py` do invoke the helpers, but for diagnostic identities/readout. The verifier chooses `rho=I/3`, constructs a Fourier matrix, computes coherent/dephased probabilities, and prints JSON. It passes no environment to a later receiver.

`MINIMAL_RECORD_DILATION.md`, blob `3d96f1354282121ed3fc76d57bff4f926bcb339f`, explicitly separates the derived minimal form/dimension of a record complement from the physical existence of the enlarged algebra. Its sections 9–10 leave the complement's physical availability and native operational use unresolved. Therefore counting a mathematical dephasing environment as an already accessible clean resource would exceed this source.

## 2. Existing dilation builders and their populated input columns

All code below is at the same immutable source SHA. The first-use columns differ; the builders must not be treated as interchangeable.

| Source and Git blob | Builder/input and output | Existing caller and boundary |
| --- | --- | --- |
| `defect_handoff.py`, `c29f3de8ad63371c5e7f3616d2cfabc00993a9ad` | `handoff_isometry(M)` returns `[M; W sqrt(I-M†M)]`, where W is M's polar unitary. `handoff_unitary(M)` returns the corresponding completed unitary. | `result_packet()` supplies the literal 2x2 closure contraction, a carrier matrix and comparison state. It does not obtain M or a blank from `record_dilation`. |
| Same source | `polar_factors(M)` rejects a smallest singular value at or below its tolerance. | The actual common-transport implementation requires invertible M. A singular directed map cannot be substituted into this helper without changing its domain. |
| Same source | `accessible_handoff_state(M,rho)` returns `(record_weight, active_state)`; `canonical_qutrit_lift(tau)` inserts `1-Tr(tau)` into a scalar anchor. | These are reduced/direct-sum state descriptions. They do not return an independent clean resource. The existing qutrit channel sends active weight into the scalar anchor. |
| `julia_recurrence.py`, `77aad0be9d03cfa8e6284a7ded3904852e60922d` | `julia_unitary(M)` returns `[[M,D_out],[D_in,-M†]]`; its first populated column is `(M,D_in)`. | `result_packet()` explicitly sets `initial=np.concatenate([carrier,np.zeros(2)])` and applies the chosen unitary twice. The empty second sector is an initial-condition premise. |
| `shift_history.py`, `f18caabac70571a0b8d410c96c0daccccd78b5ae` | `finite_cyclic_power_dilation(M,tail_slots)` returns a unitary and carrier-block index on an explicitly ordered cyclic sequence of blocks. The first populated column enters M and the first defect sector. | `dilation_profile_at_horizon()` allocates `np.zeros(total_dimension)`, writes the supplied state into the designated carrier block, and applies a supplied matrix power. The blank tails and their order are prescribed in that initialization. |
| `event_commutant_handoff.py`, `69d7dda4c9807cb82458e47257eb152f951479e3` | `primitive_event_tuple(record_blocks,theta)` identifies sectors within a capacity/layout chosen by its arguments. `global_writer(record_blocks,target_block)` embeds a fixed writer in a selected target. | `result_packet()` calls `global_writer(1,0)` and `global_writer(2,1)` directly. It neither discovers a physically vacant sector from the current carrier–record state nor decides when to engage it. |

The record-dilation fixture is a 9-dimensional pointer–carrier pair. The actual closure callers above use a 2x2 contraction and 4-dimensional handoff, or an explicitly enlarged tail. Feeding a 9x9 constructed contraction to a dimension-generic builder is a valid mathematical comparison, but no archived caller supplies that identification or binding.

## 3. Documentation agrees with the code boundary

- `EVENT_COMMUTANT_HANDOFF_BOUNDARY.md`, blob `d7b6c0c7294611e962e53c6a1254ae63b0b30639`, says the event tuple identifies already present latent capacity and does not create dimensions. Symmetric fresh sectors also lack a unique deterministic covariant selector under its stated hypotheses.
- `JULIA_DILATION_RECURRENCE_BOUNDARY.md`, blob `b30057c407b33429d16444f922d7bb60a4d30393`, explicitly leaves the physical existence of the second carrier copy and renewal of record capacity unresolved.
- `SHIFT_DILATION_AND_RESOLVED_HISTORY.md`, blob `51ced320efe0be9992c3adb312437584092fa9b4`, calls the finite cyclic dilation a constructive control. It states that the tail order and wrap map are supplied and that the ordered shift is a chronology resource.
- `DEFECT_HANDOFF_MULTIPLICITY_BOUNDARY.md`, blob `1db72c554e7d25ce784832648a0192a491264802`, leaves physical multiplicity creation, enactment of the common-transport branch, and renewal unresolved. Its qutrit lift is an unresolved predictive-state interface, not a new clean auxiliary preparation.

These boundaries are already acknowledged in the archive. Finding an empty block in a formula does not supply new evidence that an earlier native operation created and delivered that resource.

## 4. Known source-family follow-up, to credit before any new execution

Shared-thread [comment 7572368774](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7572368774), read during this audit, already reports analytical source-family capacity claims and conditional block controls:

1. The common-transport pair of output amplitudes cannot repair under exact resolved quietness.
2. The plain Julia first-use pair `(M,sqrt(I-M†M))` can only use quiet directions absent from `M(Q)`; an invertible M has no such directions.
3. Substituting the singular PR266 directed partial isometry `M=J` repairs the pair but sends quiet preparations into the exit sector, so the auxiliary changes even when the reduced pair remains quiet.
4. Substituting `M=Q` preserves the blank on quiet inputs but flags a match without repairing its carrier.

This source audit confirms the code's branch formulas and input domains. It does not independently rerun those controls or promote the thread's general mathematical claims into newly verified results. Any next campaign should disclose them as prior knowledge, preserve the distinction between reduced quietness and unchanged complete preparation, and check the formulas with independent proof/verification.

## 5. Bounded conclusion and next interface to establish

The archive provides reusable mathematical builders. None of the inspected callers links the actual 9-dimensional record preparation to an independently justified directed contraction and an accessible auxiliary sector. Dephasing returns a reduced matrix, while the Julia/shift diagnostics start with unoccupied sectors by construction.

The missing native interface therefore remains concrete: identify a prior operation's returned joint state or accessible algebra, show the required unused support is present without quietly resetting or enlarging it, and locate an existing receiver operation that consumes that same resource with a nonzero response. A proof that a builder accepts a supplied J addresses representability; it does not establish this production/access/activation chain.
