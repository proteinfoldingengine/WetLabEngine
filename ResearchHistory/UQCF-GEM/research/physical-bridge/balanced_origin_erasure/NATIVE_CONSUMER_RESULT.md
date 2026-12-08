# M5 within-relocation nonfeedback: an intrinsic source witness without an inherited consumer

**Date:** 2026-12-05 America/Phoenix. **Status:** AUTHOR-SIDE SOURCE-AUDITED FUNCTIONAL THEOREM and preregistered original-worker fault controls. The first two harness runs failed and are retained. The corrected full-contract historical verification PASSed in [Actions run 47590126856](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47590126856). A subsequent byte-exact frozen-output closeout/independent whole-argument review is separately required. Draft/unmerged; native physical bridge **NOT_DERIVED**, scientific_breakthrough=false.

## 1. Question and source grounding

[TRANSIENT_RESULT.md](TRANSIENT_RESULT.md) established that original-style M5 (3,5),h=3 relocation produces a single-label source-identifying uncolored intermediate structure at primitive frames 4 through 22. The scoped original-worker [parity run 47589340755](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47589340755) confirmed all 28 primitive tables exactly against unchanged original historical source blobs.

But does the inherited M5 worker **read** that newly produced relational distinction when deciding later writes?

Pinned source:
- [v16.54 mechanisms.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/3558f52ae88e62f24e2a32aebb40c1b58a303a21/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py), Git blob `ab3541cba29d5e1ebd4fe6c56128daf020c1a81f`.
- [v16.54 model.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/3558f52ae88e62f24e2a32aebb40c1b58a303a21/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py), blob `a4a6407990c36084ab3b6e8e7da9022a4f9d63a8`.

No modified historical source was used; injected controls wrap the original `Path.replace` and are explicitly **non-stock**.

## 2. Theorem — fixed-plan row-locality prevents transient global feedback

In one original `mechanisms.relocate(route,groups,i,j,h,cyclic,k)` call, before any primitive row replacement:
- the source label `u=min(groups[i])` is chosen using **numerical presentation order**, not the emergent transient overlap witness;
- `oldcore` and the ordered list of *physical storage slot indices* `slots` are computed;
- the mutable `groups` are updated and the ordered target `newstar` is computed.

The ensuing loop is exactly

    for index,z in enumerate(slots):
        route.replace(z, newstar[index] if index<len(newstar) else range(k)).

The original `Path.replace(z,T)` reads **only its selected current row z**, adds elements in T\row(z) in numerical order, then removes elements in row(z)\T in numerical order. It never scans the whole hypergraph to recover the source-via-component-intersection relation.

**Theorem N (within-relocation nonfeedback).** After a completed replacement at slot `slots[m]`, hold fixed the original precomputed slot/target sequence and the row values on every not-yet-processed slot. Arbitrary changes to rows already processed or outside that list cannot change the future primitive **worker-issued edit word** of this same `relocate` call. This remains true if those changes alter the current whole-table source-identity orbit. Altering a pending selected row **can** change the emitted word because `Path.replace` actually reads that row.

**Proof.** The next target slot/row is fixed by the prepared lists. Its `Path.replace` additions and deletions depend only on that row's current set and its target. By hypothesis those sets agree in the compared arms, so the entire next signed word agrees; the resulting state agrees on all remaining pending slots. Induction proves the full suffix. The source-identifying graph invariant is not a function argument, branch condition, or later read during this loop. QED.

The theorem is bounded to one `relocate` call. It does not claim global state blindness: the outer `balance_route` may inspect groups again **after completion**, and other M5 records show legitimate onward use of row *values*. It also does not show that the prior choice of u or target is intrinsic rather than presentation-dependent.

## 3. Preregistered original-worker controls and actual outcomes

The [NATIVE_CONSUMER_CONTRACT.md](NATIVE_CONSUMER_CONTRACT.md) was committed before intervention execution, and the controls are implemented in [native_consumer_fault.py](native_consumer_fault.py).

**Factual:** exact original (3,5),h=3 full first relocation, 27 primitive edits, original independent verifier ACCEPTS its canonical relocation trace.

**Erasure fault:** immediately after the first completed row replacement (frame4), inject four further primitive edits, using original `Path.replace`, that undo **only that replacement**. The entire uncolored membership table is then the exact pre-relocation (3,5) table, where the previous full-table mover orbit has size five instead of one. The already-updated software groups/slot plan are held fixed. The original worker's remaining 23 issued edits are **byte-for-byte identical** to the factual worker-issued suffix (all 27 original-issued edits agree including the first four). The terminal table differs and the original independent verifier rejects this mutant with `relocation core mismatch`. This is a deliberately supplied, rejected fault intervention, NOT a second legal stock execution or a native erasure event.

**Pending-row sensitivity:** instead add one label to a different, still-pending selected source row. The worker actually reads that changed row and emits one extra primitive removal (28 worker-issued edits versus 27), restoring the factual endpoint after replacement. The historical verifier correctly rejects the injected path as non-prescribed (`omitted or false prescribed star/schedule evidence` and `star/canonicalization complete trace mismatch`). The **positive** is sensitivity to its actual selected-row operand, not source-aware access.

These paired controls rule out the trivial claim that the worker is insensitive to all received data. It is **row-local state sensitive** while **not consuming the transient whole-table source witness**.

## 4. Failure history and independent checks

The original experimental harness lacked the required `facts.relocation` evidence record for the historic independent verifier. First red [run 47589779992](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47589779992) stopped at a false `factual.valid` assertion. The diagnostic [run 47589949845](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47589949845) exposed `malformed transformation certificate: KeyError: 'relocation'`, while preserving the distinct factual and injected endpoints and the local row behavior.

The test harness was corrected by supplying the **original** relocation evidence fields `source,destination,label,slots,new_star,start,end`, without changing the stock worker or the intervention. The full independent historical verifier then accepted the factual trace and rejected the erasure and pending-row mutants for their stated reasons. The corrected [run 47590126856](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47590126856) completed SUCCESS with all scoped steps green and original evidence/artifact upload.

An additional fresh output-freeze revision removes diagnostic chatter from machine-readable stdout and compares the output byte-for-byte with [native_consumer_expected.json](native_consumer_expected.json). Report that final CI run separately; do not conflate author-side success with independent whole-argument review or post-merge certification.

## 5. A second independent obstruction: first source selection

For complete modules of sizes (n−1,n+1), the initial uncolored h-hypergraph has an automorphism group `S_(n−1) × S_(n+1)`. The larger group has no single label fixed by its full symmetric group; a deterministic permutation-equivariant source-vertex selector cannot choose one of its n+1 members. The archived source selection `min(groups[i])` therefore imports numerical presentation priority. This statement coexists with the positive fact that *after that source is selected and its first row is changed*, the resulting global intermediate structure can identify it invariantly.

Thus both event **launch/source selection** and subsequent **consumer feedback** remain unearned at the desired Genesis Pin standard.

## 6. Disposition and next narrow search

**New scoped necessary result:** a transient whole-table origin-identifying distinction is actually generated by M5, but the existing original `relocate` micro-loop is an open-loop consumer with precomputed target rows; it has no native feedback of that global source witness. Its selected-row access is real and separately controlled.

**Not derived:** an internally selected source label, a reader owned by the receiver, preservation of origin across the final symmetry-restoring update, an original-bearing P1 packet carried in the M5 rows, an intrinsic event order, a quantum systemhood operation, or spacetime geometry.

Future constructive research should target a *named inherited operation* that either (a) genuinely reads the newly distinguished relation before this single-call interval ends, without adding a callback/dispatcher or supplied coupling, or (b) natively retains the origin in an accessible record after it ends. Avoid repeating the same micro-loop or treating its software group/priority state as the receiver's physical record.

**Status:** AUTHOR-SIDE SOURCE-AUDITED THEOREM + corrected original verifier controls. Independent scientific review and final publication closeout pending. PR remains DRAFT.
