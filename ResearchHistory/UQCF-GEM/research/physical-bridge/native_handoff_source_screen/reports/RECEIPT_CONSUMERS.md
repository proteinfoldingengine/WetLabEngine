# Original receipt consumers, v16.26–v16.33

## Result and evidence boundary

The inspected original code contains a real retained-trigger reader: v16.27 completion `legacy_witness(case)`. It expands previously certified event sequences into complete v16.26-shaped receipts, copies retained trigger values, and adopts each reconstructed state locally. The concrete caller produces and serializes a path-dependence witness. It does not use the trigger to choose a receiver-writing operation: the membership deletion has already been selected from the recorded event sequence before the trigger is copied.

The inspected v16.28–v16.32 routes contain genuine endpoint, interval, state, and profile producers. Their named deletion/interval continuations cannot produce the specific diagnostic receiver gain from `[1,23,43]` to `[1,31,43]` while lineage labels and view indices stay fixed. The original v16.33 move relation can include additions, but every admitted edge preserves the complete local-cover profile q. That relation also excludes this particular correction because the root coordinate changes from two to one.

These are bounded source findings. They do not imply that every original consumer was inspected, that all receiver consequences require gains or restoration, or that no original enclosing operation can retain a genuinely pending event internally. The accepted occurrence remains accepted input. The open task is its association with the relevant inherited operation under the fixed quiet contract.

This report was reconstructed after a local workspace loss by rereading the exact source copies restored from the already frozen source manifest. No inherited scientific module was imported or executed. Original source snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. Every path below is relative to `ResearchHistory/UQCF-GEM/demos/`; the complete 19-file identity table appears at the end. The publication packet carries the original source bytes under `source/` with those same relative paths.

## 1. The original typed receipt and its first consumer

`v16.26-consistency-increment-law/engine.py`, lines 20–26, computes the affected parent, the old and new local cover counts, height difference, and the trigger from the supplied current cover and the actual deletion. The `atomic` operation validates a leaf deletion and same-union condition; it returns both endpoint families together with `index`, `leaf`, `parent`, `tau_before`, `tau_after`, `delta_h`, and `trigger`. The receipt is therefore about a typed transition, not merely the pair `(index,leaf)`.

There is already a real state consumer. In `factor`, lines 27–36, the caller supplies the desired retained endpoint. The routine selects a deletable incidence from the difference to that endpoint, calls `atomic`, appends the returned receipt, and assigns `cur` from `d['after']` at line 34. This is actual local adoption within the factorization. It is not a caller that reads a previously accepted receipt and derives a receiver operation: the supplied endpoint selects the next loss, while the receipt records that loss and becomes the next current cover.

The v16.27 original engine explicitly imports this v16.26 engine at line 3. `legal_steps`, lines 4–13, chooses current leaves absent from a supplied target and calls `v26.atomic`. `paths`, lines 14–20, recursively adopts each receipt's `after` state at line 19. Its continuation therefore uses real receipt data. It still selects the next allowable deletion through the original target endpoint; neither `parent` nor `trigger` is used to select a new operation.

`event_map`, line 32, extracts `(index,leaf) -> delta_h` from already constructed paths. `witness`, lines 33–36, compares the extracted maps, while `produce`, lines 43–50, gathers the comparison and digests it. These are diagnostic consumers of completed paths. The main block at lines 52–53 prints the resulting document. The precise conclusion is not “there is no receipt reader”; it is that these visible receipt consumers drive endpoint factorization and attribution diagnostics, without the sought occurrence-to-receiver association.

## 2. Strongest retained-trigger reader: `legacy_witness`

Original file: `v16.27-increment-attribution-closure/completion/producer.py`.
Git blob: `4b171179d719372e855aa802b89e655496e4b6fa`.

The complete producer derives retained trigger values in `certify(raw,before,after)`. Its input contract requires componentwise endpoint retention and same union (lines 17–40). It derives the finite deleted-event set from the endpoint difference (line 63), recursively deletes admissible leaves (lines 69–75), and stores each path's event sequence, heights, profiles, deltas, and trigger sequence (lines 67–68). The recursive call at line 75 computes each trigger from the actual current and next cover and the deleted node's parent. `produce`, lines 117–135, obtains cases from the original endpoint enumerator and calls `certify`, including transported presentations.

`legacy_witness` then performs the following exact operations:

| Original lines | Operation | What it establishes |
|---|---|---|
| 137–142 | Select a dependent case and two retained paths with differing delta maps. | Path selection has already occurred before trigger expansion. |
| 143–146 | Initialize `cur` from the case's original `before`; iterate `(i,v)` from `row['events']`; construct `nxt` by removing `v` from row `i`. | The recorded event sequence selects the concrete write. |
| 147–151 | Construct a v16.26-shaped receipt with endpoints, indices, parent, local profiles, heights, deltas, and `row['triggers'][k]`. | This is an actual read and copy of a retained trigger, not an absent field or inferred reader. |
| 152–153 | Assign `cur=nxt` and return the expanded path. | The reconstruction adopts state locally and continues from it. |
| 154–155 | Return both expanded paths and changed-event identifiers. | Its result is a witness document containing complete receipts. |
| 157–165 | Call `produce(4)`, select the witness, and write certificate, witness, and production files. | The visible original caller serializes the diagnostic result. |

The original campaign wrapper `completion/run_campaign.py`, lines 17–32 and 36–52, invokes the producer, a verifier, regression tests, and a historical producer comparison. Its output consumers are execution records and count comparisons, with source/evidence archiving at lines 54–69. The referenced test and verifier modules are not all part of this 19-file screen, and this report makes no claim to have inspected their entire transitive graph or rerun their campaign.

Two distinctions prevent both under-crediting and over-crediting this reader. First, trigger copying is real and reconstruction is locally adopted. Second, the trigger is copied after the next membership write has been determined from `events`; the routine does not branch on it to activate a receiver gain. Moreover, authentic provenance is conditional on the inspected original `produce`/`certify` chain. `legacy_witness` itself accepts a case dictionary and copies its supplied arrays; it is not an independent authenticity validator for arbitrary input cases.

The accompanying original `TYPE_AND_PROOF.md` P3 and completion `PROOFS.md` C2/C5 agree with this distinction: the local trigger belongs to the current typed state transition. Reusing a bare event identity after a compensating change can change its trigger. No step in this screen supplies permission to replace an already realized loss with a new precompensated event.

## 3. Later endpoint, relation, and reconstruction consumers

| Version and original file | Exact inspected producer/caller edge | Result and remaining limit |
|---|---|---|
| v16.28 `producer.py` | `parent_data` 19–22 reads a pinned compressed v16.27 certificate archive. `produce` 117–125 passes each stored case's `parents,before,after` to `certify`. `certify` 75–115 derives an event poset, deletion ideals, diamond differences, and explicit witness paths. | Genuine relation and witness construction from archived endpoint data. Trigger bits do not choose the generated receiver operation. The archive itself was not replayed by this screen. |
| v16.29 `producer.py` | `cut` 31–37 performs the supplied leaf deletion. `certify` 54–71 constructs and consumes the four actual state values for two supplied events. `parent_groups` 109–124 reconstructs intermediate states from archived event masks and calls `certify`. `produce` 136–146 also constructs new finite specifications through `inputs`. | Genuine supplied-state continuation and local/global profile classification. Reconstructed intermediates are used in computation; this is more than a textual certificate. The inspected caller remains a certificate/experiment producer, not an accepted-occurrence binding. |
| v16.30 `producer.py` | `current_events` 37–44 derives legal current leaf candidates. `produce` 47–61 enumerates state families and candidate pairs, then calls `square`; `square` 15–21 deletes the pair in local constructed states and computes mixed profiles. | A real state-derived event enumerator and consumer. The current state comes from the campaign enumeration, not an identified accepted event handler. No general absence conclusion follows merely from the argument list. |
| v16.31 `producer.py` | `inputs` 13–34 validates supplied endpoint retention. `certify` 83–115 derives events, admissible deletion masks, profile states, local components, and witnesses. `produce` 156–164 supplies enumerated endpoints and transported counterparts. | Genuine component-certificate construction. `states` contains profiles obtained from constructed retained subsets. This does not derive a new post-occurrence repair target or receiver activation. |
| v16.32 `producer.py` | `signature` 10–15 computes declared value-level data; `reachable_states` 38–48 derives interval states; `produce` 58–73 groups those states by equal signatures and returns collision evidence. | The title “retained-state reconstruction” names an injectivity question. The inspected producer searches for collisions; it is not an inverse that reconstructs and adopts the correct live state from a retained signature. |
| v16.32 `verifier.py` | `verify_collision` 28–29 independently reconstructs an endpoint interval and checks the two supplied states' equal signatures. `verify_document` 30–36 checks the document's declared result. | A real collision checker. Its output is a validity/verdict record, not a native receiver continuation. |

The v16.28 and v16.29 `run_campaign.py` files invoke producer/verifier/test commands and archive execution records. The v16.31 campaign additionally preserves a historical failure replay before the current command list. Reading those callers establishes their campaign role; this screen did not execute them, and the campaign's declared test counts are not new verification results here.

The strong positive throughout these versions is that original routines construct and consume actual typed state values and relations. The precise missing edge is an original invocation justified by the accepted occurrence and the fixed current/quiet context. An internally generated pending event could supply that edge if its original enclosing operation were actually identified; an explicit receipt parameter is not required in principle.

## 4. Exact deletion invariant for the named continuations

Fix the parent map, lineage labels, and indexed view positions. Write the starting view family as `Y=(Y_i)`. For the following named deletion/interval continuations, every constructed intermediate view `C_i` is a subset of its corresponding starting view `Y_i`:

- v16.26 `atomic` and repeated `factor` calls: `engine.py` lines 24–36.
- v16.27 original `legal_steps`/`paths`: `engine.py` lines 4–20.
- v16.27 completion `certify` DFS and `legacy_witness.expand`: `completion/producer.py` lines 61–82 and 143–153.
- v16.28 `certify`'s deletion ideals and witness extension: `producer.py` lines 75–111.
- v16.29 `cut`, its `certify` continuations, and `parent_groups`' retained-state reconstruction: `producer.py` lines 31–37, 54–71, and 109–124.
- v16.30 `square`'s local `dele` and candidate deletion check in `current_events`: `producer.py` lines 15–21 and 37–44.
- v16.31 `certify`'s retained-subset construction: `producer.py` lines 83–92.
- v16.32 `reachable_states`, and the verifier's independently written `reachable`: respective files lines 38–48 and 18–27.

For a single deletion, a coordinate changes by removing an element; all others are copied. Repetition preserves the subset relation by transitivity. For interval construction, each state is explicitly the initial coordinate with a subset of its declared events removed. Both arguments are direct source-level deductions, requiring no execution.

This claim deliberately excludes initial-state enumerators such as `legal`, `covers`, `shapes`, and `endpoints`: they generate different initial objects. It also excludes a literal fixed-coordinate interpretation of `transported` or `transport`, which relabel nodes and permute views. The subset property transports covariantly if the corresponding original coordinate identification is transported too. It is not a claim about every state-valued constructor in these files.

Apply this invariant only to the fixed structural diagnostic in the frozen scope. The parent vector is `(-1,0,0,0,1,1)`. The accepted loss is `A=[1,23,47] -> Z=[1,23,43]` at view 2, leaf 2. The proposed diagnostic receiver correction is `Z -> E=[1,31,43]`. Bitmask 23 denotes `{0,1,2,4}`, whereas 31 adds node 3. Therefore the receiver coordinate of E is not a subset of that coordinate of Z. No composition of the named deletion-only continuations, starting at Z with those fixed coordinates, can produce E.

This excludes the particular gain route through those constructors. It does not exclude a separately sourced gain constructor, quantum/coherence response, another non-restorative receiver consequence, or another legitimate physical objective. The earlier original source event is preserved throughout this argument; it is not replaced by an idle control or a retyped pending request.

## 5. v16.33 allows both directions but stays in one q fiber

Original file: `v16.33-consistency-quotient-kernel/producer.py`.
Git blob: `c065c8bb6a323b561d8e779a21af9e80832e9fd4`.

`q(p,ys)` at line 7 is the complete tuple of local minimum child-cover counts. `adjacent`, lines 17–20, requires exactly one incidence difference and equality of this complete tuple. Its use of symmetric difference is not deletion-only: an admitted edge can point in either direction. The `class_info` traversal, lines 21–31, adds a state only after an `adjacent` check. `produce`, lines 52–66, first groups all candidate states by q at line 57 and then applies that traversal within each group. The independently written verifier uses the same q-preservation condition at line 20 and reconstructs the grouped classes at lines 40–51.

For any finite path of these admitted edges, repeated equality gives `q(C_k)=q(C_0)` at every step. This is a definition-level invariant for any legal inputs admitted by those definitions, not a numerical inference from finite enumeration.

In the fixed six-vertex diagnostic, the root children are `{1,2,3}`. At Z, the two nontrivial views cover `{1,2}` and `{1,3}` at the root, so two views are needed. At E, the receiver view contains `{1,2,3}`, so one suffices. Thus `q(Z)_0=2` and `q(E)_0=1`; the requested correction crosses q fibers and cannot be connected by this original q-preserving adjacency, even if some allowed edges add an incidence.

The original `produce` default is `bound=4,maxviews=3` at line 52. Its main block calls that default at line 68. The original enumeration therefore does not execute this six-vertex diagnostic, and this screen has not run any enumeration. The stopping argument is the exact invariant just proved. It also does not deny that other receiver changes may occur within a q fiber. The named campaign studies class minima/connectivity; no occurrence-activated selection or adoption of a representative is established by the inspected caller.

## 6. Admission decision and next source obligation

No complete native event-to-receiver example is admitted from this 19-file screen. Preserve three positive findings: the original receipt-driven state recursion, the genuine retained-trigger reader with local reconstruction adoption, and original state-derived relation/candidate producers. Preserve two precise stopping arguments: fixed-coordinate deletion cannot add the diagnostic receiver incidence; the original quotient adjacency cannot change the diagnostic q value.

Re-entry should identify an original caller or enclosing operation that uses the accepted occurrence, or its genuinely retained pending context, to bind the relevant producer and receiver domain, then adopts and consumes the result while leaving the declared quiet family fixed. It must trace the actual type and origin of operands, not merely supply a fresh adapter around a conditional constructor. A new candidate should be reviewed on that actual source edge. These findings do not license an archive-wide impossibility claim or require restoration as the only valid response.

## 7. Frozen original source identities

The following table is copied from the frozen source inventory and rechecked against the restored bytes. SHA-256 hashes and byte counts are included in the accompanying `SOURCE_MANIFEST.json`; all table Git blobs belong to snapshot `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

| Original path below demos/ | Git blob | Bytes |
|---|---|---:|
| `v16.26-consistency-increment-law/engine.py` | `c10ac57f988a439144e21898bd2b33ece0838a9b` | 4677 |
| `v16.27-increment-attribution-closure/TYPE_AND_PROOF.md` | `24a2b86b6fba843e61f656a99bdd47bf1646a311` | 918 |
| `v16.27-increment-attribution-closure/completion/PROOFS.md` | `009fca549c15e7bccad81925a9c15f30db81330a` | 8974 |
| `v16.27-increment-attribution-closure/completion/producer.py` | `4b171179d719372e855aa802b89e655496e4b6fa` | 8270 |
| `v16.27-increment-attribution-closure/completion/run_campaign.py` | `da099fc328cde949e14ecb9afbd3d6217f6b7366` | 4551 |
| `v16.27-increment-attribution-closure/engine.py` | `48f132d141167d9cd85ff79ec41720b5dca4f8bb` | 2480 |
| `v16.28-diamond-attribution-closure/producer.py` | `36c894db328c0865007df3ca273ddb059475fe4a` | 6508 |
| `v16.28-diamond-attribution-closure/run_campaign.py` | `ea0e225c8c8f12cc24f183420f213fc73a83f697` | 3533 |
| `v16.29-local-profile-closure/producer.py` | `fc4a77fc4f01fce33fdb562423eca274cfb0c648` | 7333 |
| `v16.29-local-profile-closure/run_campaign.py` | `6c3b87f71efb0a6b03420788584df417e0cb846d` | 3516 |
| `v16.30-interaction-component-closure/producer.py` | `6eb31eeb51386e7c92c64cd8ad48372eadcfa61d` | 3300 |
| `v16.31-global-component-factorization/producer.py` | `92535851f622fbfa106ea732610e0247c7b0e506` | 7522 |
| `v16.31-global-component-factorization/run_campaign.py` | `c3db6fde04955bf9d6bb17553aac4322c6215141` | 4482 |
| `v16.32-retained-state-reconstruction/PROOFS.md` | `e1023f728c97b941c9201f3c32785fcf09c4602d` | 3610 |
| `v16.32-retained-state-reconstruction/producer.py` | `02deee583786089dcf14f5f410efe33d02166882` | 3789 |
| `v16.32-retained-state-reconstruction/verifier.py` | `769e39155b4501128ba05ad051502f871ef06553` | 2399 |
| `v16.33-consistency-quotient-kernel/PROOFS.md` | `bad3b19f50b1593350e4a23e0e86fabee6c48593` | 1102 |
| `v16.33-consistency-quotient-kernel/producer.py` | `c065c8bb6a323b561d8e779a21af9e80832e9fd4` | 3433 |
| `v16.33-consistency-quotient-kernel/verifier.py` | `c6cf3143423da17c09bbdbbc2eab4800c91acc24` | 3848 |
