# Coherent occurrence: the existing producer and the supplied binding

December 11, 2026 (America/Phoenix). Unnumbered source verification and review consolidation. **Native physical binding: NOT_DERIVED.** This packet does not propose another consumer or claim a new physical result.

## Answer to the approved question

> Given an accepted occurrence and the current native state, what existing producer associates that occurrence with the relevant parent transition or joint relation, and makes the inherited consumer active?

There is a concrete answer inside the older declared event model. In v15.14, `advance(frame, event, outcome)` obtains previously retained values, calls `instrument(event, reads)`, applies the accepted outcome, and returns a snapshot that `run` actually adopts. In the coherent v15.15 version, `controller_gate(event)` constructs the operation controlled by the existing memory sectors; `event_gate(event)` combines that operation with the original coherent record write; and `encoding(schedule)` adopts the new cumulative operator.

The first unearned physical association is visible in the original source: `READS` declares which earlier record each event may use, and `EVENTS.index(event)` binds event names to system and memory coordinates. The B2 coupling and its strengths are supplied as well. These functions implement the declared relation. They do not derive that relation from an untyped native occurrence or identify it with the current qutrit experiment.

This positive route was already identified in `record_consumer_trace/TRACE.md` and `NATIVE_STATE_RECORD_INTERFACE.md`. This packet reproduces and sharpens its execution evidence; it does not count the route as a new discovery. It also corrects and submits the previously unreviewed PR281 theorem for genuine external review.

## 1. The inherited positive, traced without replacing the event

The legacy source is pinned at `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. Twelve untouched files, including the exact imported dependencies, are recorded in `legacy_coherent/SOURCE_MANIFEST.json`.

| Stage | Original producer or consumer | What is actually retained or adopted |
| --- | --- | --- |
| A previously realized event | v15.14 `advance` | The returned immutable snapshot contains the actual record tuple, normalized state, subnormalized state, and branch weight. |
| Resolve the next declared event | v15.14 `advance` → `instrument` | Values are copied from existing records using `READS[event]`. The prospective outcome of the next event is not passed to the instrument resolver. |
| Continue the selective execution | v15.14 `run` | Each next `advance` receives the exact snapshot object returned by the preceding call. |
| Prepare coherent control | v15.15 `controller_gate` | The original instrument is placed in each memory block. Both A1 values coexist in the controlled operator; the routine does not first measure the memory to choose a classical A1 value. |
| Write the current event's record | v15.15 `copy_gate`, combined by `event_gate` | The same supplied event index identifies the system bit and its memory bit. The controlled operation acts before the current event is copied. |
| Continue the coherent encoding | v15.15 `encoding` | The cumulative unitary is adopted as `w = event_gate(event, wrong) @ w`; the updated unitary W and its blank-memory input isometry V are returned at each stage. |

The coherent routine adopts an **operator**, not a density matrix variable. Its original audit and presentation routines form each joint state as `V @ rho @ V.conj().T`. Its cumulative operator is a real continuation object, but calling it an already selected actual outcome would overstate the code. The classical route accepts actual outcomes; the coherent route preserves alternatives and selects no actual record by itself.

For B2, the original dependency declaration is:

```python
READS = {
    'A1': (),
    'A2': ('A1',),
    'B1': (),
    'B2': ('A1', 'B1'),
}
```

Only A1's value selects the additional B2 rotation, with strength +0.6 for A1=0 and -0.6 for A1=1. B1 remains a declared prerequisite, and the inherited base event operator is also part of the specified model. A symbol named B2 is not automatically the physical receiver of an arbitrary source occurrence.

### Bounded replay

Scope was committed at `32d2d52f3ffa2b9d2711aa32c2f7d9b62d43f220` before this runtime observation. The inputs are the original default schedule `(A1,A2,B1,B2)`, original initial-state fixture, and actual record string `1001`. The only altered-controller comparison is the source's existing `encoding(schedule, wrong=True)`. No new schedule, gate, receiver, phase, quantum-state encoder, or source-to-qubit mapping was added.

`legacy_coherent/audit.py` observes unchanged source calls using `sys.setprofile`; it does not install a producer or callback into the scientific functions. The replay checks four exact snapshot handoffs, five coherent stages, all four cumulative W adoptions, 16 original B2 instrument calls over memory blocks, and agreement of the selected coherent branch with the original selective execution at every prefix. All 18 declared bounded checks passed locally. The complete 320-record call trace is retained. The checks use the original numerical zero tolerance 1e-11 and an explicitly stated diagnostic positive-gap threshold 1e-4; they are source verification, not a new finite-universe theorem or a physical experiment.

The original and wrong-controller prefixes are identical before B2. The actual A1=1 and B1=0 values are observed entering the classical B2 resolver. The original control then establishes sensitivity of the later operation:

| Quantity for the fixed fixture | Original versus existing wrong-controller diagnostic |
| --- | --- |
| All prefix isometries before B2 | Equal within the original numerical tolerance |
| Final normalized system state on definite record `1001` | Equal; observed trace distance 0 |
| Probability weight of record `1001` | Absolute difference approximately 0.05445790042 |
| Normalized-input single-branch Choi difference | Approximately 0.08238139475 |
| Complete coherent output, Frobenius difference | Approximately 1.18624870113 |

The control preserves the same event list and earlier record supports. It deliberately violates the intended A1-to-B2 controller association and is explicitly rejected by the original source. It is **not** asserted to be an admissible blind realization under the unchanged intended instrument. Thus it verifies that this supplied binding matters; it does not independently eliminate the standing informative/blind realization freedom.

The full before/after state on the fixed selective B2 step also changes (observed trace distance approximately 0.53200269523). This is compatible with preservation of earlier record projectors. It is not a universal complete-state quiet guarantee. The legacy joint space has dimension 256, whereas the current qutrit record-carrier joint space has dimension 9. No correspondence between them is supplied by this audit, and the current coherent quiet family is not replaced.

### Premise ledger

| Item | Status in this source audit |
| --- | --- |
| Actual occurrence/outcome, when the selective path is considered | ACCEPTED INPUT; no new origin-of-occurrence demand |
| Original `advance`, `instrument`, `controller_gate`, `event_gate`, and `encoding` implementation | INHERITED SOURCE |
| Actual software handoff and accumulated operator adoption under the declared inputs | VERIFIED SOURCE CONSEQUENCE |
| Event names, system/memory coordinates, `READS`, coupling strengths, initial fixture, blank register, schedule and call | SUPPLIED MODEL STRUCTURE |
| Source code being inherited | Does not make its declared physical interpretation derived |
| Physical native occurrence → these event identities, this retained record, and this receiver-owned domain | NOT_DERIVED |

## 2. The recent coherent qutrit routines have a different source boundary

The 27 original production modules at `33710b92f7d89e6bdc73c31d49f0fe50c6010c38` are preserved byte for byte in `quantum_audit/source`. Seven selected original tests/verifiers are also frozen. `coherent_calls/audit.py` verifies their blob hashes, performs the bounded direct-name/import-aware call census, and runs 24 unchanged original test functions.

- `process_phase.coherent_port(first, second, relative_phase)` combines supplied amplitudes with a supplied phase. No direct production caller was found among those 27 modules; the inspected examples provide its arguments.
- `record_dilation.isometry_from_kraus` constructs the stacked isometry. No direct production caller in that corpus adopts its joint output into the receiver consumer.
- The original examples feed a reduced pointer state to `pointer_probabilities` in a supplied basis. This is a real data flow in those examples, ending in a probability array, not an event-selected carrier update.
- `history_algebra.branch_amplitude` evaluates a supplied ordered word, and `history_distribution` enumerates its classical probabilities. It does not produce unresolved alternative histories and their relative phase as an actual retained output.
- `predictive_consumer.result_packet` invokes `event_readings` on its own constructed input. No inspected direct production edge binds the above coherent constructors to that consumer.

These are scoped source observations. They are not a theorem excluding dynamic calls, all tests, other directories, other branches, or all possible producer implementations. The positive v15.15 route above is a concrete reason not to generalize the local zero-caller result into an archive-wide claim.

The source branches also differ: the authoritative Track Q head `0c77bf0c...` lacks `genesis_covariant_actualization` at the inspected path. The 27-module audit cannot be described as a verified unchanged-tree comparison against that branch. The local archived hashes and the current-branch directory readback are separately recorded.

## 3. PR281 corrections and the exact theorem being reviewed

The original PR281 check is included unchanged as `resolved_probe/check.py` (original blob `3b7476a5926e5d32aa84b93c08d7ff0c8a6dc637`). Its 124 exact assertions pass. The corrected full argument is in `resolved_probe/README.md`; the published corrections are at PR281 commits `4b548b86b1d893507e0ec9fc2d67b19edcde9b9a` and `2966aec548fd71f9dc2bf2d562124c0a027b7c3b`.

The theorem concerns the **specified first resolved coordinate-plane probe instrument**, followed only by adaptive probe processing, classical first-outcome access, and independent ancillas. It is not a theorem about pre-rotations, additional correlated copies, coherent recombination, or joint access to the old pointer. It excludes nonzero perfectly selective reciprocal-ray side outcomes and proves the sharp conditional probability bound

\[
\sum_{k\ne j}\Pr(\text{side }j\mid r_k)
\ge \tfrac12\Pr(\text{side }j\mid r_j).
\]

`resolved_probe_review/independent_review_check.py` independently constructs exact single-side witnesses at the intended true probability 1/2. For each separately chosen side, the three conditional probabilities are `(1/2,1/8,1/8)`, up to permutation. These are separate one-side instruments, not a simultaneous three-side construction. The equal-prior posterior confidence is 2/3. The wrong-probability sum 1/4 is not an unconditional 25% error rate; equal priors give unconditional false mass 1/12.

The two documentation errors are corrected: the tetrahedral source was located, and the complete continuation's probabilities are constant `(2/3,1/6,1/6)` on its declared accepted family rather than uniform. This does not say that arbitrary individual probe inputs have constant probabilities.

There is also a precise inherited conditional constructor for **one** desired side effect. For the tetrahedral plane

\[
P_j=I-|s_j\rangle\langle s_j|/3,
\]

the second Kraus operator returned by original `atomic_actualization.minimal_face_path(P_j,1/2)` satisfies

\[
J_j^\dagger J_j=\tfrac34(I-P_j)=|s_j\rangle\langle s_j|/4.
\]

The unchanged original constructor and normal family are hash-checked and replayed. This identity credits what the source already supplies. Selecting its projector and strength, obtaining the complete two-side instrument, binding it to the physical probe, and invoking the carrier action remain separate supplied or unresolved steps. The first-resolved theorem rejects that specific selective implementation; it does not prove that every possible realization of the coarse target must retain coherence in the same way.

## 4. What this packet changes and what it leaves open

This work makes the source answer concrete and restores verification discipline. It corrects two inaccurate statements, distinguishes the recent qutrit calculators from an older actual controlled continuation, reproduces the first unsupported bindings, and subjects the corrected PR281 proof and this bounded trace to the standing independent review process.

It supplies no new inherited constraint excluding a blind receiver realization. The native milestone and physical correspondence therefore remain open. No research progress is inferred merely from additional checks, publication, or an accepted review. The v15.14/v15.15 positive is credited to the prior archive.

The next qualifying advance must produce or constrain the event-to-record ownership/access relation itself, or identify that relation in the current native object before the inherited consumer is used. For this old demonstrator, the exact comparison point is `READS[event]` together with the two `EVENTS.index(event)` bindings. In the qutrit route, it is the actual operation/domain reference connecting the accepted occurrence to the joint record-carrier consumer. Replacing those with a new table, dispatcher, decoder, supplied quantum state, or manually chosen operation would leave the physical obligation unchanged.

## 5. Reproduction and review scope

`manifest.json` freezes every file in this packet, each command, and its deterministic output inventory. Run:

```bash
python verify.py --output-dir /absolute/path/outside-this-packet
```

The workflow separately replays the unchanged accepted PR272 packet (five commands and six result files), then requests Gemini through the unchanged existing Actions helper. Review requires same source/workflow/run identity and valid hashes for both replay artifacts. Every new frozen UTF-8 file and all new/inherited replay evidence are passed to the reviewer without truncation. The entire older PR272 proof corpus is not re-submitted for blanket certification; its replay is a prerequisite. PR279-280's other claims and the full foundational stack are outside this review's acceptance scope.

Numerical diagnostics are preserved separately from stable logical outputs; the legacy wrapper emits fresh diagnostic values to captured stderr. The wrapper change affects logging only. Original scientific files remain untouched. Same-model reviews are included as checks for the external reviewer to challenge, not as prior independent acceptance. The PR stays draft; no default-branch merge or numbered-stage closure is claimed.

## Primary source links

- [Original v15.15 coherent producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.15-coherent-records/coherent_records.py)
- [Original v15.14 actual-record continuation](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.14-record-dependencies/adaptive.py)
- [Prior consumer trace](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/record_consumer_trace/TRACE.md)
- [Prior native-state interface audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/record_consumer_trace/NATIVE_STATE_RECORD_INTERFACE.md)
- [Original qutrit source pin](https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization)
- [PR281 corrected theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/2966aec548fd71f9dc2bf2d562124c0a027b7c3b/ResearchHistory/UQCF-GEM/research/physical-bridge/native_probe_producer_boundary/README.md)
