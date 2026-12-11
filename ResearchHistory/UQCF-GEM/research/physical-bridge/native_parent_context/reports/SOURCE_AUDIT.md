# Original source audit: parent context, donor choice, and adoption

## Evidence boundary

All original sources are pinned to `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. The corrected prospective inventory contains **59 distinct original paths**. Its [SOURCE_MANIFEST.json](../SOURCE_MANIFEST.json) records immutable original paths, Git blobs, SHA-256 hashes, and byte counts. The packet copies are under `source/<path below demos/>`; their bytes were independently checked against those recorded identities without importing the scientific modules.

The first assembly had 60 records because the same v16.26 engine was listed twice, as well as four local-path aliases. Before scientific execution, the canonical unique inventory was published at `498137240ec2ee525bacf4093a9ff6c5e370e4f3`; original scientific bytes and SCOPE were unchanged. [ASSEMBLY_CORRECTION.md](../ASSEMBLY_CORRECTION.md) preserves that correction and the earlier scope commit `4db95e866eec15ccafc972b66650edca16e878ab`. The corrected source-inventory SHA-256 is `b18467c2f89e999fe3ef708c18252fe2faef06a9e3e679224a8663fa58c1219e`.

This report's direct semantic screen covers the following **28 originals**. The remaining sources in the 59-file union support the separately reported earlier-binding, proof, and control work. This is a named-definition/caller audit, not a complete census of every file in these version directories or the archive.

| Directory below `ResearchHistory/UQCF-GEM/demos/` | Complete files in this screen | Count |
|---|---|---:|
| `v16.26-consistency-increment-law` | `engine.py` | 1 |
| `v16.34-fiber-component-invariant` | `producer.py` | 1 |
| `v16.35-fiber-barrier-closure` | `producer.py` | 1 |
| `v16.36-barrier-law-closure` | `producer.py` | 1 |
| `v16.37-certified-closure` | `producer.py`, `verifier.py`, `run_campaign.py`, `PROOFS.md`, `PREREGISTRATION.md` | 5 |
| `v16.38-six-vertex-barriers` | `run_campaign.py` | 1 |
| `v16.39-theorem-validation` | `construct.py`, `check.py`, `campaign.py`, `run_campaign.py`, `test_gate.py`, `STRUCTURAL_THEOREM.md`, `OBSTRUCTION_EXAMPLE.md` | 7 |
| `v16.40-coordinate-obstruction` | `producer.py`, `run.py`, `run_campaign.py` | 3 |
| `v16.41-unit-barrier-dichotomy` | `producer.py`, `verifier.py`, `run.py`, `run_campaign.py`, `test_gate.py`, `THEOREM.md`, `ADDENDUM.md`, `README.md` | 8 |

Reading source and checking its hashes is distinct from the separately scoped replay. The source conclusions below do not assert that a historical full campaign or its inherited regression stack was executed here.

## 1. Original current-state selection activates the inherited writer

The v16.39 `local_path(initial,target,k,r)` operation retains `current` and `goal` after shrinking its two endpoint support families. Its nested `recolor` adds the new label, records that adopted intermediate state, removes the old label, and records the new singleton state. Later iterations consume the modified `current`. This is real native adoption and continuation, not just output formatting. [Original construct.py, lines 21–48](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.39-theorem-validation/construct.py#L21-L48)

Two phases use retained context differently:

- **Palette alignment, lines 37–39:** the enclosing loop retains `old,new` labels derived from the two endpoint palettes and applies `recolor` to the remaining positions with the old label. A strict local loss can be followed by a gain in another indexed view through that original loop. The frozen alignment diagnostic tests this phase; it is not the missing-label branch.
- **Goal-position repair, lines 40–47:** when the adopted singleton state uses r−1 labels, the operation derives `missing=set(goal)-used`, requires a unique missing label, selects the first goal position containing it, and invokes `recolor` with that goal label. The goal-position relation, not merely the missing label, selects the next incidence.

An explicit receipt parameter is not required for either phase: the original operation has real pending context. Nevertheless, a goal supplied to the enclosing task is not thereby derived from an arbitrary external accepted occurrence.

The original structural proof gives the same separate palette-alignment and position-fixing constructions. It assumes that both endpoint support families have the same exact transversal number and explains the one-unit bound. It does not identify profile preservation with unchanged membership or a physical quiet guarantee. [Original structural theorem, lines 27–37 and 68–72](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.39-theorem-validation/STRUCTURAL_THEOREM.md#L27-L37)

## 2. A source-bound original caller supplies the small witness

The two-leaf star `p=(-1,0,0)`, k=2, q=(2,0,0), has only two exact-profile states, `[3,5]` and `[5,3]`. Its two child supports must be disjoint nonempty subsets of a two-label set, hence distinct singletons. An addition lowers the cover to one; a deletion destroys coverage. Both exact-profile states are therefore isolated.

The original v16.37 producer enumerates every admitted state, groups exact-profile components, and chooses each component's first member for every unordered component pair. It consequently generates this pair without an added receiver argument. The v16.38 wrapper includes the same graph in its bound-six parent campaign. The v16.39 campaign consumes the returned graph representatives and calls `construct.build`, which passes the derived child supports and q coordinate to `local_path`. [Original v16.37 producer, lines 57–95](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.37-certified-closure/producer.py#L57-L95) [Original v16.39 campaign, lines 31–45](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.39-theorem-validation/campaign.py#L31-L45)

The hand-predicted construction is `[3,5] -> [3,7] -> [1,7] -> [5,7] -> [5,3]`. The prospective replay determines whether the unchanged functions and independent verifier reproduce it. The original caller derivation is separate from the 324 supplied endpoint-API diagnostics; it does not establish that the original component-pair campaign selected every diagnostic endpoint.

The present canonical replay deliberately calls the public v16.37 functions at bound three and sends the **complete** resulting base certificate to v16.39. It is not a replay of the original fixed bound-five/bound-six wrappers. The original v16.37 verifier accepts an explicit bound and reconstructs the complete graph/component/pair identities independently; the matching bound must be passed. v16.39's verifier derives its expected record universe from all supplied base pairs. [Original v16.37 verifier, lines 99–139](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.37-certified-closure/verifier.py#L99-L139)

## 3. The actual adoption boundary

The local `current` state is written and consumed inside `local_path`. By contrast, `build` first obtains the **complete local route** at line 74, then replays its support differences into the full support array `M` at lines 75–82. The later full-state loss does not call back into a freshly activated missing-label selector. Its route has already been retained. The code checks the normalized endpoint and returns converted full states; the campaign converts those states to graph IDs and the checker consumes them as a proof path. [Original construct.py, lines 70–85](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.39-theorem-validation/construct.py#L70-L85)

This distinguishes two real adoptions instead of collapsing them into an invented event callback. Trace observers in the frozen replay are allowed to observe the original frames; they must not modify state, arguments, selection, or dispatch. Extracted receipts are verification observations and are not fed back to activate a new consumer.

The small missing-goal example also changes two local support positions within the **same full indexed view**. The alignment-phase diagnostic provides a separate case of a later gain in another indexed view. Those roles must be reported from the actual incidence coordinates, not inferred from a local variable named `position` or `label`.

## 4. Accepted receipt types and fixed controls remain distinct

Original v16.26 `atomic` computes the affected parent and cover values from the actual before/after state and derives its trigger by asking whether every old minimum cover was destroyed. A retained endpoint parameter r is not the receipt's old covering number. [Original engine.py, lines 20–26](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py#L20-L26)

For the hand-derived missing-goal paths, the deficit-entering loss is 1→1 with trigger false; the later 1→2 loss reaches the goal in the named examples. A phase-specific source proof explains why immediate entry to another missing-label iteration follows a cover-preserving loss. It does not exclude strict losses and later continuation in the palette-alignment loop or other longer tasks.

The accepted fixed active event remains `A=[1,23,47] -> Z=[1,23,43]` at view 2, node 2, on `p=(-1,0,0,0,1,1)`. Its quiet partner is the different actual event declared in SCOPE. The common Z has q=(2,2,0,0,0,0), k=3, and node-1 support `{1,2}`. The active skeleton edge 0→1 has no saturated descendant and its initial support is not full. Therefore both original admission conditions are false and `build` rejects this starting state before its constructive continuation. The alternate BFS branch remains a separate graph experiment; this classifier failure is not an archive-wide impossibility theorem. [Original classifier and admission guard](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.39-theorem-validation/construct.py#L10-L19)

The smaller star tasks cannot replace that quiet family. Their receiver coordinates, original state type, and event triggers are reported separately. No quantum family or operation is changed or executed by this replay.

## 5. A second genuine donor selector, with a different native domain

The v16.41 `proof_path(p,x,y)` routine selects a donor leaf from the current state by the target label obtained from destination y. It derives ancestry chains and a lowest common ancestor, then adopts its four-stage exchange into `state`, consuming that state in later moves. This is a real current-state donor restriction followed by an inherited consumer. [Original producer.py, lines 26–45](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.41-unit-barrier-dichotomy/producer.py#L26-L45)

Its inspected original caller selects destination endpoints from enumerated component representatives and invokes the construction only for partition profiles q=outdegree (96–115). The theorem requires k leaf labels forming a bijection. The current six-vertex Z has root q=2 but outdegree 3, and four leaves but three indexed views. It is outside that construction's native caller contract. This route is source evidence only in the present packet; no v16.41 numerical campaign is executed here.

## 6. Bounded source conclusion

The surrounding v16.34–v16.38 interfaces provide real minimum-cover signatures, graph localization, path reconstruction, and original imported campaign callers. v16.40 supplies explicit directed graph inputs and constrained path/cut certificates. These positives are retained; their research outputs are not automatically occurrence-bound receiver operations.

The source advance is concrete: original code already contains current-state selection, retained parent goals and loop operands, active writers, local adoption, full-state route adoption, and actual result consumers. The remaining physical association is whether the accepted event belongs to such a natively justified parent context on the unchanged domain with the unchanged quiet guarantee. An explicit serialized receipt is unnecessary if that context is genuinely sourced. Supplying a new goal or changing the event type does not discharge it.

The six executable originals required by the bounded replay are v16.26 `engine.py`; v16.37 `producer.py` and `verifier.py`; and v16.39 `construct.py`, `check.py`, and `campaign.py`. Their nonstandard dependencies are only the manifested v16.39 `construct`/`check` imports; the rest are Python standard-library modules. No prior acceptance or finite source screen certifies the present physical claim.
