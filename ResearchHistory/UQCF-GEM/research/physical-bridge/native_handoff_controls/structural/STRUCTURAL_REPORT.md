# Original state reuse does not complete the live handoff

## Result

The original `layers` routine really does pass its changed native state into its next packet operation. That is a verified, existing producer-to-consumer dependency inside the routine. **It does not satisfy the requested live occurrence-to-consumer handoff.** The routine constructs a certificate path, reverses one construction leg and clips away the starting states. The candidate first occurrence never appears as the same complete directed transition in the emitted path. Its choices also depend on numeric label order.

The prospective contract was published and read back at commit `4d51835b3b789c8746f3453617562a76365f9dd5` before scientific execution. The test used unchanged originals at commit `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. All source hashes matched the preserved source manifest. Native binding remains **NOT_DERIVED**.

## What ran

The primary checker executed 1,762 cases:

| Panel | Cases | Scope |
| --- | ---: | --- |
| Original `layers` subdomain | 304 | Every nonempty tail and allowed tail floor for k=4,5,6, with q=3 |
| New diagnostic inputs | 4 | A, B, Mask and Ambiguous, declared before execution |
| Label renamings | 1,440 | All 720 label permutations of each of A and B |
| Row rotations | 14 | All seven cyclic rotations of each of A and B |

The unchanged original full `verify_record` accepted every returned certificate. Four additional uninstrumented replays of the diagnostic inputs exactly matched the instrumented outputs. Three deliberately malformed certificates were rejected. This validates the bounded replay and its checking apparatus; it does not make the scientific handoff conditions pass.

The original domain comprises 32 cases at k=4, 80 at k=5 and 192 at k=6. The 272 cases at k=5 or k=6 contain a genuine second packet on each construction leg. The previous-output reuse check is vacuous for the 32 one-packet k=4 cases, and they are not counted as demonstrations of a second interaction.

Instrumentation used `sys.settrace` to observe direct calls from the unchanged `packet_family` into unchanged `Path.packet`. It captured the exact pre-call state object, the packet's captured `base`, the produced states and the next packet's input object. It did not replace any method, change any source bytes, add a continuation, supply a receiver list or influence a branch decision.

## The positive result: an original call chain retains and reuses current state

Every observed packet captured the current `leg.last` object. In every observed multi-packet leg, the next packet's input was the very state object produced by the preceding packet. The routine itself recomputed the cover and invoked the next packet. No separate retained event-history register was needed for this construction-level continuation.

For the original singleton-plus-tail domain, however, the complete packet schedule is fixed by the singleton anchors. The forward sequence is `(0,1),(0,2),...,(0,k-3)`; the reverse sequence uses pivot `k-1` with decreasing second labels. Every one of the 304 cases matched this source-derived prediction. Changing the tail affects that tail's own additions or skips but cannot retarget a fixed singleton receiver at these complete-packet boundaries.

The reason is structural. After a forward packet merges role y into label 0, the unmerged singleton rows still require every remaining label in the minimum cover, while singleton row 0 requires 0. The tail does not change those requirements. Thus data reuse is real, but this original domain does not supply the proposed relation-only retargeting experiment.

## The diagnostic arms: a conditional retargeting result with explicit limits

The new diagnostic inputs keep probe rows 5 and 6 fixed at `{2,4}` and `{3,4}`. They differ only in remote row 2. In every arm the first construction edit is the identical local occurrence: row 1 changes from `{1}` to `{0,1}`. This does not mean the entire global transition is identical.

| Arm | Remote row 2 | Next forward packet after `(0,1)` | Probe 5 after the forward leg | Probe 6 after the forward leg |
| --- | --- | --- | --- | --- |
| A | `{2}` | `(0,2)` | `{0,2,4}` | `{3,4}` |
| B | `{3}` | `(0,3)` | `{2,4}` | `{0,3,4}` |
| Mask | `{4}` | None; q=3 is reached | `{2,4}` | `{3,4}` |
| Ambiguous | `{2,3}` | `(0,2)` | `{0,2,4}` | `{3,4}` |

A and B demonstrate conditional retargeting through the unchanged constructor. The same two probe states receive different forward continuations when the remote membership changes. The ambiguous case exposes the numeric tie choice: retaining both candidate roles does not make the response unique under label symmetry.

The Mask arm is a valid, nonempty construction input. Its first local edit is valid, and both probes remain unchanged during its forward leg. But this is **not selective erasure at a fixed second-event boundary**: the intervention reduces the starting cover number from 5 to 4, so the first packet reaches the supplied stopping threshold q=3 and the loop ends. It changes continuation selection and stopping together.

Moreover, Mask is **not globally quiet**. The complete emitted certificate connects its forward endpoint to its reverse endpoint. At that reverse endpoint both probes have gained label 5, becoming `{2,4,5}` and `{3,4,5}`. Quietness is therefore limited to the prospective forward continuation being probed, not the full returned transformation.

All four remote relations are supplied as initial fixtures. This test does not derive an earlier original operation that created and bound those particular relations. The diagnostic panel is outside the original enumerated universe, even though the unchanged original verifier accepts its certificates.

## The decisive lifecycle failure

The candidate first construction edit is not an accepted initial live event of the final certificate domain. A, B and Ambiguous begin at cover number 5, while Mask begins at 4. The final emitted path is required to stay at cover number at most q=3.

The original function builds two lowering legs from the input. It reverses the first, joins it to the second, then uses `clip` to replace states above q. The returned path starts at the completed forward-leg endpoint, not at the original input. In all 304 original cases:

- The original input state was absent from the emitted path.
- The exact first construction occurrence was absent from the emitted path.
- The current-state reuse and subsequent packet calls occurred inside the construction process, not as a preserved live occurrence in the returned path.

In the four diagnostic cases, even the local edit pattern “row 1 gains 0” was absent from the emitted path. The complete candidate transition appeared once in reversed orientation in the pre-clipping path, then disappeared from the emitted path.

The domain mismatch was identified and recorded before execution. The replay confirms it; it is not a post hoc reason to redefine the successful event. An original certificate can be valid for its mathematical construction while failing the proposed live-interaction interpretation.

## Label and row ordering are material

The preregistered comparisons distinguish oriented endpoints, the weaker unordered pair of endpoints, and the full emitted path.

| Comparison | Covariant cases | Total cases |
| --- | ---: | ---: |
| Label renaming: ordered endpoints | 12 | 1,440 |
| Label renaming: unordered endpoint pair | 24 | 1,440 |
| Label renaming: full emitted path | 5 | 1,440 |
| Label renaming: full path up to reversal | 5 | 1,440 |
| Cyclic row rotation: ordered endpoints | 14 | 14 |
| Cyclic row rotation: full emitted path | 6 | 14 |

These are exhaustive counts over the two declared fixtures and their transformations, including the identity transformation once per fixture. They are not sampling probabilities or an archive-wide covariance theorem. Failure of the unordered-endpoint test shows that label dependence is not merely reversal of the chosen path orientation.

One explicit failure is A with labels 4 and 5 exchanged. The transported forward endpoint agrees, but the actual reverse endpoint uses the new numerically largest label as its pivot. It differs from the transported original reverse endpoint. The full actual and expected paths are retained in `STRUCTURAL_RESULT.json` under `first_covariance_failures.label_permutation`.

For row rotations, endpoint states transport correctly in all 14 comparisons, while eight full paths differ. This distinguishes endpoint dependence from the row enumeration used to order primitive additions. The first full-trace witness is A with row order `[3,4,5,6,0,1,2]`; its endpoints agree and its intermediate path does not.

## Rejecting controls

The original verifier rejected all three deliberate certificate mutations:

| Mutation | Rejection evidence |
| --- | --- |
| Omit the middle emitted vertex | Nonprimitive transition; false recorded cover numbers |
| Replace a row of the first emitted endpoint | Nonprimitive transition; layer endpoint mismatch; prescribed merge endpoint mismatch |
| Replace a row of the first pre-clipping endpoint | Nonprimitive transition; layer endpoint mismatch |

The unchanged outputs passed the same verifier. A rejection was never counted as a quiet state or a successful suppression of a response.

## Reproduction and evidence

Run with Python's standard library; no third-party package is required for this structural panel:

```sh
python check_handoff.py --authorization-commit 4d51835b3b789c8746f3453617562a76365f9dd5
```

The checker first verifies all four original Git blob hashes and SHA256 hashes, then executes the fixed finite panels. It produces:

- `STRUCTURAL_RESULT.json`: counts, diagnostic packet traces, explicit covariance witnesses, rejection reasons and scope.
- `CASES.json.gz`: all 1,762 input cases and complete original returned certificates.
- `ARCHIVE_TRACE.json.gz`: all 304 original-domain packet schedules and lifecycle observations.
- `COVARIANCE.json.gz`: every label and row comparison and its result.
- `PACKED_ARTIFACTS.json`: raw and compressed byte lengths and SHA256 hashes.

The compressed files use deterministic gzip metadata. Running the checker recreates both the raw JSON and compressed files. `primary_run_001.log` preserves the first scientific execution. `primary_run_002.log` records the same finite experiment after adding deterministic compression, the explicit 272 multi-packet count and a scope-wording clarification. Those changes did not alter the fixture domain or scientific algorithm. The original source files remained untouched throughout.

The independently authored checker separately reconstructs covers, packets, clipping and the exact finite case universe. Its comparison is recorded in the companion independent packet. No external review, full inherited-stack CI, integration, merge or post-merge certification is claimed here.

## Sources

- [Original packet and clipping implementation](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py)
- [Original layers caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py)
- [Original finite universe](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/universe.py)
- [Original independent certificate verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/verifier.py)
