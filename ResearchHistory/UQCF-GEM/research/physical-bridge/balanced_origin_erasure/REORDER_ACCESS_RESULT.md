# Native M5 canonical row reordering does NOT deliver the mover to initially receiving slots

**Date:** 2026-12-05 America/Phoenix. **Verified scope:** pinned original v16.54 M5 noncyclic (4,6),h=3,k=10,q=6 **full unmodified call** and exact independent historical verifier, [GitHub Actions run 47600840661](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47600840661), source head `33773f061685db11ca165b664f3174418c42dad4`. All scoped steps passed. Science proof is **author-side** pending external whole-argument review; native bridge NOT_DERIVED, scientific_breakthrough=false.

## 1. Registered positive alternative and its rejection

The prior original-M5 [minimal certificate](MINIMAL_ACCESS_RESULT.md) uses old complete receiver triples 023,123 and first newly written source triple 014. This source label v=4 is uniquely degree-one in the three-edge uncolored current hypergraph. In the **actual stock relocation**, new 014 is written to an old donor slot 4, not one of the receiver's original row indices 0,1,2,3.

[REORDER_ACCESS_CONTRACT.md](REORDER_ACCESS_CONTRACT.md) prospectively asked whether the *original stock* `balance_route` after completing the relocation might transfer that source-bearing row into one of those originally receiving storage indices in its canonicalization/row-reordering suffix. The first candidate script incorrectly expected the answer to be YES and failed in [red run 47600570942](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47600570942) at the assertion `first_arrival is not None`.

The answer from the **unchanged original full call is NO**. The experiment was scope-corrected to retain this adverse result, not modified to create a positive receiver.

## 2. Exact original execution and phase boundaries

[reorder_access_stock.py](reorder_access_stock.py) checks immutable blobs of original `model.Path`, `mechanisms.balance_route/relocate` and independent `verifier.verify_record`. It performs the unmodified full balance call and separately reconstructs the original steps using the same original methods, checking **every primitive table** for byte-exact equality. Both original verifier and reconstruction PASS.

| Full-call phase | End primitive offset |
|---|---:|
| Initial/extras normalization | 0 |
| Original actual relocation | 52 |
| Canonical label renaming | 52 (no action in these labels) |
| Full-palette pad repair | 80 |
| Original `Path.reorder` | 132 |

Let `P_R(H_t)` denote the **ordered projection onto storage rows at fixed initial indices 0,1,2,3**, which originally contain the small group C3({0,1,2,3}). Then:

- `P_R(H_t)` stays exactly equal to its entry value through primitive offset 80; the first change to any of those indices occurs at **offset 81**, within the canonical row-ordering phase.
- **Label 4 never appears in any of those four row slots at any time** during the entire 132-edit original full execution. `first_mover_arrival_to_original_receiver_slot = null`; no source orbit can be computed in that projection.
- At final offset 132, all four of those slots contain exactly **012,012,012,012**. The canonical target's repeated first edge has overwritten the particular initial old receiving-edge pattern; it has *not* delivered source 4 there.
- The donor-side and whole-table transient source-identifying positive result at offset 4 is unaffected: global membership and these four initially receiving slot values are **different observation domains**.

These are concrete execution claims, not a statement that row indices denote independently existing physical receiver registers. Original row order, canonical sorting and prior grouping are supplied software structure.

## 3. Narrow no-access theorem for this observed interface

For every original primitive frame `H_t` in this specific full stock call,

    4 not in union(P_R(H_t)).

Any function of the current four original receiving-slot values cannot recognize the physical mover label 4 **as a member of those values**; and during the 52-step relocation the entire projection is constant. This rules out the hypothesized donor-slot-to-original-receiver-slot value delivery within this exact program and interface. It does not rule out a consumer with access to other table rows or to the software's mutable `groups` metadata; those are different, mostly supplied, observation interfaces.

The future M9 consumer of locally retained leaf membership is a different inherited state model; no automatic cross-family handoff is implied.

## 4. Independent event/no-event control

The companion preregistered [CANONICAL_EVENT_AMNESIA_CONTRACT.md](CANONICAL_EVENT_AMNESIA_CONTRACT.md) compares this one-relocation original stock run to an *already balanced* original M5 preparation of sizes (5,5) with four full-palette padding rows. The [corrected full-stock run 47600840661](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47600840661) confirms that both complete **ordered** terminal tables are identical despite one relocation versus zero, and both have first four rows `012,012,012,012`. This is **not** a fixed-starting-state comparison. Its generalization and mathematical proof are separate in [ORDERED_COLLISION_RESULT.md](ORDERED_COLLISION_RESULT.md).

## 5. Actual boundary / next constructive challenge

The required smallest new uncolored value for the previous 3-edge source certificate is still available in a **donor** storage slot at offset 4. It is not placed in the original receiving slot projection by any stock step. So the first unresolved positive arrow is exactly how a receiver *natively accesses* the donor-held source-bearing relation and then *uses it* in a decision without a supplied route, reader, reentrant call, rank order or actor.

This result strengthens the negative **for fixed historical row indices**, but a physical receiver-local structure is not yet derived from the row indices themselves. No quantum event/geometry interpretation is made. PR #229 must stay DRAFT/UNMERGED pending independent science review.
