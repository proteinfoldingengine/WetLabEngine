# Prospective all-parameter M5 canonical event-history collision theorem and historical controls

Date 2026-12-05 America/Phoenix. Builds on [CANONICAL_EVENT_AMNESIA_CONTRACT.md](CANONICAL_EVENT_AMNESIA_CONTRACT.md) for the fixed (4,6) example and the historical (3,5)/(4,4) module-pair precedent. This is a **normal-form audit**, not a claim of physical discovery.

## Model and predicted mathematical theorem

Take n>=h+1, h>=2, k=2n. Compare:
- EVENT input: exactly all h-edges of complete disjoint modules sizes (n-1,n+1), in the inherited ordered presentation, supplied M5 `form=module`, `balance_route` invoked once.
- NO-EVENT input: exactly all h-edges of complete disjoint modules sizes (n,n), plus D full-palette padding rows.
- D = C(n-1,h-2), and number of rows should agree:
    C(n-1,h)+C(n+1,h) = 2 C(n,h)+C(n-1,h-2).
- Both have exact initial transversal (cover) number q=2(n-h+1), since full C_h of s labels has cover number s-h+1 and full-palette extras cannot lower the disjoint-core bound.
- The original noncyclic M5 balance algorithm (not a generic physical law) should perform exactly one size-based relocation on EVENT, none on NO-EVENT. The EVENT's old mover-star count C(n,h-1) exceeds new-star C(n-1,h-1) by precisely D. The stock canonical-target assembly replaces D full-palette rows by first canonical edge duplicates and then sorts the entire row list.
- Therefore both outputs should coincide as the **identical full ordered list of rows**, not only as isomorphic unordered hypergraphs. This is a claim about the literal code's normal form under its supplied group-label/row-order conventions.
- This collision implies every endpoint-only statistic, even a reader of the full numbered storage rows, gives equal outputs on these two different event histories; at least one additional accessible historical distinction is needed to tell event-versus-no-event *for that pair*. It does not imply equal inputs or receiver starting conditions, nor that such a distinguishing record is natively written.

## Prospectively frozen historical tests

Import the exact unchanged original `mechanisms.py`, `model.py`, and `verifier.py` at commit 3558f52 and assert blob identities. Run **both** original full `balance_route` calls and independent original `verifier.verify_record` in each cell:
- (n,h)=(4,3): EVENT (3,5) vs NO-EVENT (4,4)+3 full pads; 11 rows, q4.
- (n,h)=(5,3): EVENT (4,6) vs NO-EVENT (5,5)+4 full pads; 24 rows, q6.
- (n,h)=(5,4): EVENT (4,6) vs NO-EVENT (5,5)+6 full pads; 16 rows, q4.
- Optional larger (n,h)=(6,3) **only if included before first run** (not currently included).
Check equality of **every final ordered row**, positive/zero relocation count, and distinct complete primitive paths; fail closed on any original independent verifier rejection or source hash drift. The previous (4,6) donor-slot projection hypothesis is separately checked on the same branch and may be false; do not infer receiver-acquired source from equality alone.

## Adverse controls and review boundary

Report each sample's exact initial and final row counts, D and q, actual edit lengths, moves and original verifier result. Record failures without replacing the model or supplying an adapter. Do not include the canonical sorting rule as a derived physical principle: it is the program's supplied ordering. The all-parameter algebraic proof is separate from the finite original-stock tests. Any external source and event detector using before/after pairs is not an original consumer.

Register here before implementing the new multi-cell script and before running it under GitHub Actions. Keep PR #229 DRAFT/UNMERGED, independent scientific review pending; native source access and pre-time physics NOT_DERIVED.
