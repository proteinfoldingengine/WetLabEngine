# Prospective no-event canonical collision control — 2026-12-05

**Question:** A fixed *initially receiving row-slot* projection may display a unique-degree label after the stock M5 full-call canonical reorder. Is that a genuine record of an event, or merely a property of the canonical target, also present in an equally valid stock call with **no relocation**?

## Frozen original stock comparison

Pinned unchanged original v16.54 `mechanisms.py`, `model.py`, `verifier.py` at archive commit `3558f52ae88e62f24e2a32aebb40c1b58a303a21`, exact Git blobs as in [REORDER_ACCESS_CONTRACT.md](REORDER_ACCESS_CONTRACT.md).

- Arm A ("event"): noncyclic complete modules sizes `(4,6)`, h=3, k=10, q=6, exactly 24 initial rows: C_3({0,1,2,3}) ∪ C_3({4,...,9}), no extras; `balance_route` makes one original relocation in the supplied direction, then canonicalization and reorder. Original stock first four rows are `C_3({0,1,2,3})`; preserve these four *numerical row indices* for a later projection, not physical ownership.
- Arm B ("no event"): already balanced complete modules sizes `(5,5)`, h=3, k=10, q=6; 20 exact initial core triples plus exactly four full-palette rows (all ten labels). Same total row count 24, same original **stock code**, same mode and independent verifier. `balance_route` should have zero relocation records.
- Both full original independent `verifier.verify_record` calls must be accepted. Do not modify input after run, do not inject an intermediate bridge, and don't claim initial states are equal; they are deliberately different.
- Inspect full final **ordered** physical row tables, not merely unlabelled isomorphism. If endpoints differ, report rejection of the proposed collision rather than forcing equality.
- If endpoints agree, compare a fixed row index projection onto **the first four** rows. The projection's unique-degree label (if any) will be the same in both arms, demonstrating that a current-state source-like identifier does not prove a historical transfer event. Distinguish row ordinal priority from an intrinsic receiver address.
- Exact adverse comparison: full execution paths, number of relocation records and event-facts must differ. If their return states agree despite different event histories, explicitly state that a detector using only endpoint rows cannot tell them apart.
- This does not refute the prior *transient* actual source witness during the unbalanced arm, nor the new-mover incidence in a projection. It tests **causal history retention**, not combinatorial recognizability.

## Scientific limits

The 2n precursor and endpoint symmetry obstruction is already known at the abstract unordered hypergraph level. This test explores a stronger, **ordered-stock-code** control involving the specific new receiver-slot fingerprint and a no-relocation counterpart, without claiming mathematical novelty for canonical normal forms.

Verification: preregister now, write original-worker test with pinned source hashes and independent full certificate checks, freeze stdout after first completed run, publish CI and failures, request adversarial review of canonical versus causal interpretation. Do not use balanced comparator as "same initial receiver starting state": that claim is false. Keep PR #229 DRAFT/UNMERGED; native source-to-receiver causality, quantum bridge and physical Genesis Pin remain NOT_DERIVED.

**Status:** pre-execution test, all predictions provisional.
