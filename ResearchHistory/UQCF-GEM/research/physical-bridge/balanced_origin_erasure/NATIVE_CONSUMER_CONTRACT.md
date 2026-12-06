# Preregistered intra-relocation causal-consumer test — December 5, 2026

**Parent:** PR #229 endpoint-erasure and transient-source proof; exact original-worker parity previously passed in GitHub Actions run 47589340755. This is an operational fault-control test on the frozen historical v16.54 M5 `relocate` implementation at blobs `mechanisms.py=ab3541cba29d5e1ebd4fe6c56128daf020c1a81f`, `model.py=a4a6407990c36084ab3b6e8e7da9022a4f9d63a8`. No new native writer or reader is authorized.

## Question

Does the original M5 worker **consume** the unique source identity that its own first completed row replacement makes structurally accessible in the unordered current table? Or are the next writes fixed by precomputed `slots/newstar` and local row contents, even when a controlled edit changes the global source-witness status?

## Frozen intervention and negative controls

Start from exact no-padding noncyclic M5 (3,5), k=8, h=3; initial groups `{0,1,2}`, `{3,4,5,6,7}`, mover 3, `relocate(1,0)`. Use the **unchanged original** `group_parts/group_core/relocate/Path.replace/Path.toggle` functions and immutable blob checks. A separate independent standard-library source-orbit verifier already established: after first replacement, mover orbit 1; at initial state orbit 5; full endpoint orbit 8.

1. **Factual stock worker:** capture the 27 primitive edits and its first-complete-rewrite boundary (edit 4). No correction is inserted.
2. **Single-replacement reversal control:** in a diagnostic run, wrap the *existing* `Path.replace` method and immediately after the first completed stock replacement, issue **only an additional reverse Path.replace on the same slot back to its original exact h-edge**, with all 4 reverse primitive edits recorded. This turns the entire unordered table back to the original (3,5) core, whose source is orbit-size 5, while the already-mutated `groups` metadata and other not-yet-rewritten rows are unchanged. Let the original `relocate` proceed without editing its algorithm, target, ordered `slots`, `newstar`, or caller. Compare **all subsequent original-issued primitive edits** from the first completed rewrite against the factual suffix, ignoring only the 4 deliberately injected reverse edits. Prohibit interpreting this fault-injected path as a valid stock complete execution.
3. **Pending-slot positive sensitivity control:** after first completed rewrite, append one extra label to a different, still-pending exact old-star row through `Path.toggle`, then continue the original worker; future local row replacement must detect and remove the extra label, changing the emitted edit suffix. This proves the test does not falsely call the worker state-blind and identifies the actual operand class (its selected row).
4. **Admissibility and endpoint:** record whether full stock endpoint is restored after the injected revisions and whether original verifier admits each mutant; any mutant failing verifier must stay a *fault control* and must not be described as a legal new trajectory. Do not silently repair the endpoint.
5. **Static dependency audit:** inspect the exact pinned `relocate` and `Path.replace` source. State clearly which data are read before first replacement, during each primitive, and when the next balance loop reevaluates. A source-orbit decoder that is not invoked by this code is NOT an inherited consumer.

## Frozen outcomes

- A: reversing the first completed replacement removes the unique source witness; **no change to subsequent stock-issued primitive edit word** once pending `slots,newstar` are fixed. Alternative: worker genuinely branches on the intervening global content, in which case record the exact changed edit and native reader.
- B: perturbing a still-pending row changes its local `Path.replace` primitive word. Alternative: no changed suffix, which would refute the proposed local-dependency distinction.
- C: the fault-injected run is not asserted to be a legal admissible full execution; source orbit recovery remains a **mathematical available effect**, not necessarily a receiver-owned action.
- D: a scoped functional noninterference theorem: if `relocate`'s precomputed (slots,newstar,groups,order) and subsequent selected slot inputs are held equal, changing only other rows cannot influence its next primitive actions; the converse may fail for a selected slot. This is about **this worker** and not a universal UQCF-GEM impossibility result.

## Verification / rejecting criteria

- Register this protocol on GitHub before executing the intervention script.
- Run original scripts against immutable pinned blobs, include every primitive signed edit, the unchanged factual control, and rejecting controls. Preserve actual script stdout and complete job logs in GitHub Actions.
- A Python wrapper used **only for counterfactual injection** is expressly supplied, never a native producer/reader; no claim of source erasure during a stock run.
- Exact output and verification claims must be based on completed runs. Any failure is to be preserved and scope-corrected, not declared success by intent.
- Keep the PR draft; independent agent mathematical/scientific review and publication audit needed for promotion. No physical first-event, original quantum custody read, or emergent spacetime claim.

**Status:** PRE-EXECUTION FROZEN TEST; substantive extension from prior transient availability to causal non-consumption. Native bridge NOT_DERIVED.
