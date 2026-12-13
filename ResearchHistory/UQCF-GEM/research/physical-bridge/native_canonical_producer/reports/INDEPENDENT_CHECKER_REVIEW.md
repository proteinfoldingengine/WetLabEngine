# Independent-checker author review of the canonical producer replay

## Verdict and review identity

**The bounded indexed producer/consumer chain is verified. Its physical admission remains open, and the selected generic ternary operation fails the fixed receiver-quiet guarantee.**

This review is written by the ChatGPT agent that authored `independent_verify.py`. The checker is independently implemented from the primary replay and imports neither that replay nor any original scientific module. The reviewer also cross-read the separately authored primary observer and rejection controls. This is same-model work with explicit authorship; it is not external or Gemini acceptance and does not represent the checker author's own code as externally reviewed.

The first full authorized local pipeline succeeded. No failed implementation execution preceded it. This review inspected the actual verification and rejection-control result files from `canonical_local_runs/attempt-1/results`. Subsequent GitHub reproduction and external full-packet review are separate obligations.

Original scientific source commit: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. Final prospective scope and prior-knowledge pin: `825cdafb406033d87854eaa812cab05424d459db`. The checker verifies the exact scope, source manifest, both prior-knowledge files, and all 121 original source identities. This inventory count does not mean that all 121 source files were executed.

## 1. Complete original caller and independent finite reconstruction

Unchanged v16.43 `produce(domain=((3,3),))` supplies the complete three-leaf, three-view star graph and all its normalization records. Its q for each record comes from that state's native profile table. The original verifier accepted the explicit reduced domain with successful classification/construction outcome, empty failure lists and zero nonunit pairs.

The checker reconstructs legal states from nine-bit indexed incidence matrices with every leaf represented and every view retaining the root. It sorts full-view tuples into native indices, computes covers from view unions, discovers edges by pairwise one-incidence differences, and computes exact/unit partitions with independent disjoint sets. Every graph state, edge bitmask, profile identity, component member and representative-pair identity is compared, rather than accepting aggregate counts.

The successful [VERIFICATION.json](../results/VERIFICATION.json) records:

| Verified object | Result |
| --- | ---: |
| Complete legal states | 343 |
| Undirected primitive edges | 1,323 |
| States with q=1 | 169 |
| States with q=2 | 168 |
| States with q=3 | 6 |
| Exact-profile components across the three fibers | 8 |
| Packed component pairs | 15 |
| Original normalization records | 343 |

Every original normalization is checked for its exact input identity, state-derived q, canonical indexed endpoint, native primitive moves, and allowed profile deviation. For nonpacked paths this is complete path/endpoint correctness, not an independent reproduction of every scheduling choice. For all packed paths and all packed pair constructions, a separately derived six-permutation transposition schedule additionally checks their exact order.

The scalar barrier bounds are independently justified by exact-fiber separation and the valid unit witnesses. The serialized LEX triple names the separately checked scalar objectives; it is not a claim about lexicographically shortest state-index walks. No shortest-path property is needed or claimed by this checker.

The endpoint rule is indexed: q=1 gives `[15,1,1]`, q=2 gives `[11,5,1]`, and q=3 gives `[3,5,9]`. Deriving q from the current state and constructing this endpoint inside the original producer is positive source evidence. Numerical label priority remains part of the native rule.

## 2. Native adoption and later consumption are observed in the original caller

The actual traced chain is original `produce` to original `normalize` to original `graph.proof_path`. The observer also sees `proof_path` calls made during graph-pair certificate construction and labels those separately. It does not present those calls as normalization ownership.

The successful trace contains one original producer entry, 15 graph-component-pair proof calls and six normalization-owned proof calls. Across those 21 calls it records 28 donor selections and 112 membership writes. Those totals span separate original invocations; they are not the length of a single physical history.

The observer reads original frames without writing them or patching functions. At source line 28 it identifies the original input object and the newly copied working list. At line 37 it observes the donor selected from that working state. At line 43 the primitive mutation has occurred and the new state is about to be copied into the path. Return is observed at line 45. The original complete document from the traced run equals the separately ordinary original run.

The independent checker reconstructs each call's exact source caller and enclosing chain, start and internally bound target, donor selection state, all original incidences, final state and event order. It checks 165 stable observer object labels, including the distinction between the unchanged input, adopted working list and copied snapshots, and verifies that later reads use the same working-list owner. These labels are audit metadata, not native physical memory records. JSON cannot by itself establish a read-only observer; that claim also rests on the primary source review.

The designated normalizer path is:

`[9,3,5] -> [9,11,5] -> [11,11,5] -> [11,9,5] -> [3,9,5] -> [3,9,13] -> [3,13,13] -> [3,13,9] -> [3,5,9]`.

Its fourth edit removes child3 from view0 with authentic cover change 2 to 3. The next original gain adds child3 to view2. The current working state from the first swap is actually adopted and read to select the next donor in the second swap. The enclosing target is three, so this is restoration to the parent target; it is not the v16.39 target-r to r+1 palette-decoder phase.

## 3. Strict losses, exact factor controls, and the new receipt-agreement limit

Across the six packed canonical paths, the checker verifies 28 primitive moves, 14 losses and seven strict losses. It reconstructs every complete original v16.26 receipt and the matching original factor output. Each factor control executes the authentic loss, adopts its exact post-state and returns. It does not activate the normalizer's continuation.

Only two of the seven strict losses have a following move. The complete strict-loss grouping in `VERIFICATION.json` is:

| Adopted state | Strict-loss occurrences | Distinct complete receipts | Following behavior |
| --- | ---: | ---: | --- |
| `[3,5,9]` | 5 | 3 | All stop |
| `[3,9,5]` | 2 | 2 | Both gain child3 in view2 |

The second group includes loss of child2 from view0 with pre-state `[7,9,5]`, and loss of child3 from view0 with pre-state `[11,9,5]`. The receipts differ, but the adopted state and remaining canonical continuation agree. This was disclosed in the prospective prior-knowledge amendment before execution and is now verified within the frozen six-path universe.

The canonical normalizer therefore does not reproduce the v16.39 reciprocal example in which distinct authentic losses at a shared post-state select different first receiving labels. These are different inherited operations and context classes. The canonical result establishes a current-state-derived pending request and actual native adoption; it does not show that every retained receipt distinction must affect the next action.

## 4. Presentation dependence is an observed boundary

All six packed states are compared under all six view-label permutations, with the exact source paths and actual normalizations of transported inputs identified from the complete original output. The result is six equal endpoints/paths and 30 unequal endpoints/paths.

Every original normalization still ends at the fixed indexed canonical state `[3,5,9]`. Transporting an original path instead transports that endpoint. A nonidentity view permutation changes it. The comparison therefore correctly exposes indexed priority; it does not refute the original theorem, which concerns indexed labels and leaves.

The checker does not silently transport the target into the actual normalizer call. Consequently this bounded positive cannot be reported as an intrinsic selection rule for unlabeled information.

## 5. The fixed quiet family is preserved and the generic candidate fails it

All twelve original six-vertex active/quiet receipts remain exact, along with their factor controls and common post-state. All six original v16.39 calls retain the established sufficient-domain rejection. No adapter bypasses that rejection.

The separately supplied v16.52 generic API probe uses the actual quiet input, its actual internal profile `(2,2)`, the explicit DFS vertex isomorphism, and the whole transported palette order. It does not claim that the original default campaign selected this particular ordered tree or initial state, and the original complete campaign verifier is not represented as having run. The original generic profile/path contracts are the relevant checks.

For each of the six transported contexts, the verified 14-state route contains the exact fixed quiet occurrence as its first edit, then continues. In original coordinates, its initial segment is:

`[5,23,43] -> [1,23,43] -> [3,23,43] -> [19,23,43] -> [19,7,43]`.

The first change to nominated receiver view1 is the fifth state: it loses node4 at edit4, three moves after the quiet receipt. It is not confused with the earlier writes to view0. The complete route ends at `[23,43,1]`; the generic checker accepts its native state/move/profile contract. The six transported presentations preserve this same violation because both view labels and palette order are transported.

Thus this particular original generic operation fails the receiver-quiet guarantee on the approved family. This is not an impossibility claim for other operations or an alteration of the quiet requirement. No quantum operation or coherent-family preservation test was performed.

## 6. Adversarial checks and source-review findings

The independently authored corruption suite passed all **56 controls at their exact intended rejection type and message**, covering **48 distinct exact messages**. [REJECTING_CONTROLS.json](../results/REJECTING_CONTROLS.json) retains every mutation and actual rejection.

Controls cover frozen source/scope/knowledge identities; missing or duplicated graph, component-pair and normalization identities; false profiles/barriers; altered endpoints and illegal moves; complete receipt/factor corruption; false presentation covariance; changed fixed receiver/domain/quiet conclusions; and native caller, working-object, donor-read, snapshot and chronology assertions.

The chronology mutation moves the second donor read ahead of the preceding loss while preserving the per-kind event lists. It therefore tests causal ordering rather than only schema validity. The input/working alias and snapshot/working alias controls test the claimed ownership distinctions. An unexpected exception or a different rejection guard is not counted as success.

The control suite copies the checker, frozen original sources, knowledge inputs and result inputs into an isolated temporary packet. It imports only the independent checker. The restored baseline report is exactly equal to the initial passing baseline, and the actual input/checker bytes remain unchanged. Result records contain no execution timestamps or temporary paths.

Review of the primary found no frame mutation, function patch, receipt dispatcher or replacement receiver-write routine. Review of the controls found no semantic bypass or unexpected-exception acceptance. These are same-model source reviews. Fresh GitHub output reproduction and actual external review response must still be reported on their own evidence.

## 7. Claim boundary and reviewed bytes

The supported positive is an existing **indexed state-derived parent operation whose original consumer adopts full membership states and uses them in a later write**. The full graph and every admitted star input are covered in the declared finite domain. The particular goal is no longer an external endpoint argument to the original producer.

Three separate limits remain: the target uses indexed numerical priority; receipt-only activation remains unproved because an existing factor can perform the same event and stop; and the tested generic route violates the fixed quiet guarantee. The coherent quantum connection is untested. These outcomes do not justify physical status DERIVED, full inherited-stack certification, CLOSED or CERTIFIED.

| Reviewed artifact | SHA-256 |
| --- | --- |
| `primary.py` | `3500b17d7f7c4527092010d8ce3d36f979594ad402fc4c35bbb5cfba15c2e692` |
| `independent_verify.py` | `a4bc305bd472134eeb41e42fa597237e791b8f50d84e97643793622c4b773495` |
| `rejecting_controls.py` | `6fcc87a28308cd01b419609cd016875222905882c69ea02d15ffe684099d4c6a` |
| `VERIFICATION.json` | `6099977f25b2138bc894e92d2d249a5573f042494f6d21dd8f46baa6234a7b60` |
| `REJECTING_CONTROLS.json` | `5a05e21179da552186e173182a9726d72fd7d1e357bede72316b3b59f88b726a` |
