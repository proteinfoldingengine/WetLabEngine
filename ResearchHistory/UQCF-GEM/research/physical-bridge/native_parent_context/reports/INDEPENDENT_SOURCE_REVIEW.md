# Independent same-model source review of the bounded replay

## Decision and review scope

**The inspected primary replay and independent checker conform to the frozen bounded scientific scope. No unresolved source-level defect was found in the reviewed versions.** This is a separate same-model agent's code and source review. It is not Gemini acceptance, independent empirical measurement, or complete foundational-stack validation.

The review covered the complete `primary.py` and `independent_verify.py`, their unchanged original scientific dependencies, the source bindings, and the retained primary/verification JSONs. The reviewer did not rerun the original scientific modules during this review. Separate mutation controls and fresh GitHub reproduction are required gates and are not claimed to have passed merely because this source review is favorable.

Reviewed identities:

| File | SHA-256 |
|---|---|
| `primary.py` | `cc40cbebe1ddc3a6014ac1f5d5b4293346ec04ef595c5afddb03da32cf19a073` |
| `independent_verify.py` | `d7a9aa3cf8c39506befc29b06f475eba4f96fae0c529ad72aea4de68b970761f` |
| Frozen `SOURCE_MANIFEST.json` | `b18467c2f89e999fe3ef708c18252fe2faef06a9e3e679224a8663fa58c1219e` |
| Frozen `SCOPE.md` | `f3025dc3e2188bda97ef5b0b70a76421838b89ac24f6d114f3d041c019624832` |

Corrected prospective scope/inventory commit: `498137240ec2ee525bacf4093a9ff6c5e370e4f3`. Original source snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. The pre-execution assembly correction, including the earlier duplicated inventory record, is disclosed separately in `ASSEMBLY_CORRECTION.md`.

## 1. Original source immutability and actual caller roles

Before importing a scientific module, the primary hashes the frozen scope and inventory, rejects noncanonical/traversing source paths, checks their original-to-copy mapping, rejects duplicate original identities, and checks every original byte count, SHA-256, and Git blob (`primary.py` 32–53). It requires the complete 59-source inventory. The independent checker separately verifies the same frozen source identities without importing the primary or original scientific modules (`independent_verify.py` 69–94).

The reviewer also checked all 59 copied originals against the frozen recorded identities. This is a local byte-identity check, not a claim of a second network retrieval of every original. The direct 28-source semantic screen and immutable source references are documented in `SOURCE_AUDIT.md`. The publication integrity gate must separately bind the copies to the pinned Git tree and executing commit in Actions.

The primary loads the six declared executable originals by exact path. Registering the original `construct` and `check` modules for the original campaign's imports does not replace their functions. The primary contains no monkeypatch of an original scientific method, no new event-driven receiver writer, and no feedback of extracted receipts into an added continuation (`primary.py` 56–63,84–94,197–209).

It passes the complete `producer.produce(bound=3)` result to the original v16.37 verifier with the same explicit bound and to the original v16.39 campaign producer/verifier. The distinct original campaign caller remains visible in the trace. The direct endpoint diagnostics are correctly identified as calls from the new primary driver. Neither role is presented as execution of the original historical bound-five/bound-six wrapper.

## 2. The observer is read-only

The observer's entire implementation was inspected (`primary.py` 125–179). It reads `frame.f_locals`, code names, source filenames, line numbers, and return values. It copies the integer-valued local lists into its own event records. Writes are confined to the observer's own `events` list and `full_states` dictionary. There is no assignment through `frame.f_locals`, no modification of a native argument or list, no patch of a function, and no alternate scientific dispatch from the trace callback.

The observer temporarily installs its trace function only when no prior trace is present, and removes it in `finally`. The traced campaign result is compared with an ordinary untraced campaign call. Each designated direct traced call is likewise compared with its ordinarily produced proof (`primary.py` 204–209,238–241,248–254). These equality checks support absence of an output change; the stronger read-only conclusion comes from inspecting the observer implementation, not from JSON alone.

The returned trace distinguishes the actual two-stage adoption boundary:

1. Original `local_path` writes its local `current`, then uses that state to select subsequent original `recolor` calls.
2. The local route is completely returned.
3. Original `build` consumes the retained route and applies its differences to full support array `M`.

No full-state-loss callback into a newly activated local selector is asserted. The first full-state snapshot is permitted before the local call, while all **changed** full-state snapshots must follow the local return. The independent checker explicitly verifies this order.

## 3. Complete frozen universes and authentic events

The primary's enumeration matches the frozen domains:

- The complete canonical bound-three original base is passed through unchanged, including all four rooted shapes and all k=1,2,3 cases. The retained result has 12 graphs, 98 states, and one component pair.
- The singleton endpoint domain contains all 18 ordered three-position assignments using exactly two of the three singleton labels. Every ordered endpoint pair is included, giving 324 cases. No representative-pair filter is applied to these direct API diagnostics.
- All six view-label permutations of the disclosed r=1 stop context are retained. Each executes the same genuine loss as the corresponding active twins before stopping; it is not an idle substitute for that event.
- All six permutations of both fixed six-vertex source events are replayed, retaining 12 complete authentic receipts. Both the actual profile's constructive rejection and the old-profile normalization rejection are preserved.

Loss receipts are obtained by observing a single-incidence loss already present in an original returned path and calling unchanged v16.26 `atomic` on its actual before-state. The result must adopt the same after-state. These observer-produced receipts are never supplied to a new receiver dispatcher (`primary.py` 84–94). The independent checker reconstructs each full receipt from the native state sets and old minimum covers, including source index, leaf, parent, cover values, height values, delta, and trigger (`independent_verify.py` 150–184).

The retained endpoint r is not substituted for a receipt's old local cover. Missing-goal repair, palette alignment, and stopping are kept distinct. The missing-goal examples change another local child-support position within the same indexed view; the alignment example separately verifies a strict 2→3 loss followed by a gain in another indexed view. The fixed active 1→2 event is not replaced by either star example.

## 4. Independence and adequacy of the checker

The checker imports only standard-library modules and does not import the primary, original producer, or original verifier. Its reconstruction differs materially from the original implementation:

| Object | Independent method |
|---|---|
| Bound-three rooted shapes | Explicit exhaustive classification: one vertex, one edge, three-vertex star, three-vertex chain. |
| Native states | Nonempty nested vertex-support assignments, converted to indexed views. |
| Primitive edges | Pairwise symmetric differences of the view sets. |
| Exact-profile components | Union-find. |
| Bottleneck objectives | Floyd–Warshall min/max closure, including independently constrained lexicographic levels. |
| Diagnostic routes | Closed palette substitution followed by the increasing mismatch schedule, justified for the frozen r=2 singleton domain. |
| Receipts | Independently enumerated minimum covers and direct transition semantics. |

The closed route reconstruction does not copy the original missing-label dispatcher. For exactly two target labels, when only one used label remains, the remaining mismatches are precisely positions requiring the absent target label. Consequently the original missing-label selection and increasing-mismatch schedule agree on this declared domain. This argument does not generalize the checker to arbitrary support families or r values; its separate r=1 logic covers only the frozen stop contexts.

The checker validates exact schemas and identities, not just summary counts. It verifies every state, q value, edge, component, representative pair, path, lower cut, endpoint, complete receipt, comparison role, next incidence or stop, and fixed control. Its exact JSON comparison distinguishes booleans and floating-point values from the expected integers. It checks all 18 singleton identity paths for pathwise quiet; the six real-loss stop contexts are explicitly separate continuation controls (`independent_verify.py` 389–651).

## 5. Trace coverage and review corrections

The initial checker version treated trace provenance as a separate manual source-review obligation. Before finalization it was strengthened to include `TRACE.json` as a fifth hashed input and independently reconstruct its semantic content. This closes the risk of accepting an incorrect phase label, caller role, incomplete observer set, or reversed adoption chronology while the endpoint mathematics still passes.

The final `verify_trace` checks the exact 20 observation identities: one original caller, twelve supplied active twins, six supplied stop contexts, and one supplied alignment context. It reconstructs every original verifier result, call context, support-state path, goal selection, missing-label guard, recolor call/return pair and path length, full-state snapshot, and complete event order. It distinguishes original `campaign.produce` caller provenance from supplied calls in `primary.run`. All changed M snapshots must occur after the local route returns (`independent_verify.py` 654–776).

The retained verification output reports 82 full-state snapshots, 28 recolor pairs, 26 goal selections, and 13 missing-goal selections across those 20 observations. Those counts are consequences of the exact per-case checks, not acceptance criteria substituted for identity or sequence verification.

A second review correction separates the quiet wording: **18 singleton identity paths are pathwise quiet; the six stop contexts execute a real loss and test absence of continuation.** Neither result certifies the fixed six-vertex or coherent quantum quiet family. These corrections changed verification/reporting coverage, not the original sources, scientific domains, or primary result states.

## 6. Scientific conclusion supported by this review

The code supports a bounded, source-generated parent-context continuation and the stated reduced-factorization controls. A retained goal-position relation or pending loop operand can select an inherited next writer. Identical primitive receipt and current membership do not identify that context; the complete native control state still contains it.

The code does not derive that parent context from the presently accepted external six-vertex event, does not silently repair its receipt, and does not change the fixed quiet family. The original constructive admission failure is retained. The independent output therefore correctly keeps `physical_binding=NOT_DERIVED`, reports no full-state callback into `local_path`, and leaves fixed six-vertex constructive admission false.

This review clears the source/code interpretation of the bounded replay. Final publication still depends on the separately retained rejecting controls, complete fresh reproduction and exact-byte comparisons, publication-integrity checks, and external whole-packet review. Their results must be reported as their own evidence.
