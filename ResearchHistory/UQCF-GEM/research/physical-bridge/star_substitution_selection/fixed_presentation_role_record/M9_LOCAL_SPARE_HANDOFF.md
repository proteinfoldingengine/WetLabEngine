# M9 local-spare handoff: an inherited writer → holding → reader → persistent descendant record

Date: 2026-12-03 America/Phoenix  
Status: strongest positive construction for independent whole-argument review  
Active research PR: #227  
Scientific classification: necessary mathematics and a conditional native consumer; native P1 event correspondence remains open

## 1. New source evidence unavailable in the previous attempt

The accepted PR #227 result established that the archived M8 `clip → shadow → packet` operation can turn supplied inter-row order in a proposed route into a remote transient holding. It did not identify any inherited operation that used that mark before erasure.

A later stock-caller audit found a different, already archived path: the v16.54 M9 dispatcher calls the unchanged M6 guard producer, lifts that exact parent path into a nested object, and invokes the inherited v16.53 `clear_role` operation when a pending parent loss is still active in descendants. This M6→M9 path is not wired to the M8 transient marker. Its value is narrower and positive: it removes the premise that the archive contains no onward reader of a newly generated local holding.

## 2. Strongest positive construction

Use the existing registered M9 case with `q=4`, `h=2`, `k=6`, the independently reconstructed M9 identity, and its unchanged fixed presentation.

The stock M9 operation first produces the M6 parent path. It then constructs the nested state whose child-root holdings project exactly to that parent path. For every parent edit, it identifies the edited row and role. On a loss of role `x`, if `x` is still active in proper descendants, it computes

```
active = roles held anywhere below that child root
y = min(parent holding before the loss minus active)
```

and calls the inherited `clear_role(current,nodes,child,x,y,masks)` before removing `x` at the child root.

In the factual registered call, parent row 6 (nested child root 19) begins with descendants 20 and 21 holding roles 4 and 5. Its first four local parent commands are

```
+2, +3, -4, -5.
```

The gains of 2 and 3 are written by the unchanged M6 producer before the nested lift processes the loss of 4. At that loss the active descendant set contains 4 and 5, while the same parent row holds 2 and 3 as available spares. The unchanged M9 reader therefore selects `y=2`. The inherited v16.53 clearance writes 2 into descendant 20, removes 4 there, and only then removes 4 at parent row 6. The descendant holding of 2 persists through return. The final factual descendant rows are `({2},{3})`.

This is one inherited writer → holding → reader → persistent-state sequence on a single nested record:

1. M6 writes the spare at the relevant parent row.
2. M9 reads that row's current holding when the pending loss is active below it.
3. v16.53 `clear_role` writes the selected spare into the affected descendant before the parent loss.
4. the descendant distinction remains in the returned nested path after the parent marker has served its role.

The consumer does not receive an explicit query for a spectator coordinate, a supplied READS graph, a copy gate, or a new instrument. It is the already archived M9 branch and inherited clearance operation. The parent marker and descendant consequence belong to the same nested object, and the independent verifier checks the parent projection at every recorded boundary.

## 3. Fixed-presentation causal control

Delay only the first local parent gain `+2` until after `-4`, giving

```
+3, -4, +2, -5.
```

At the first clearance, the unchanged reader now sees 3 as the available spare; at the second it sees 2. The descendants finish `({3},{2})`. The two nested paths satisfy the inherited nested rank, coverage and primitive checks. The altered whole certificate is rejected because it is not the prescribed factual M6 guard/clipping path.

This is a causal control for the reader's dependence on its current parent holding. It is not a second factual stock dispatch, and its rejection may not be relabeled as verifier acceptance of an alternate M6 execution.

## 4. Exact advance

The archive now supplies an existing consumer that:

- uses a newly acquired holding on its own parent row;
- uses it before the pending loss is completed;
- writes a distinct descendant holding through the inherited clearance;
- returns with that descendant distinction still present after the parent marker has been consumed as a spare-selection input.

Therefore “no inherited onward reader or persistent internal consequence exists” is no longer a valid premise for the current construction.

This is a native-acquisition advance only at the level of necessary mathematics / consumer identification. It does not yet complete the requested P1 retained-source trace.

## 5. What remains supplied or unearned

- The M6 parent route, target, fixed presentation, numerical priority, M9 invocation and loss schedule remain supplied by the registered case.
- The membership label newly gained at the parent is not itself a newly created P1 original. A faithful-original overlay can follow original custody, but M9's software reader consumes memberships.
- No source establishes that an already executed P1 contraction causes this same-row spare gain.
- No source connects the accepted PR #226 provenance-bearing root occurrence, or the M8 transient mark, to this M9 parent marker.
- The altered control is not a second verifier-admitted whole call.
- Persistence in the returned nested state does not by itself establish an external observer's later readout.
- The historical minimum over numerical roles is inherited but still presentation-dependent; it is not a derived probability law.
- The broader author screen (four M9 records; aggregate clearance counts) is not frozen here as a new numerical campaign and is not needed for this single-case construction.

## 6. First unsupported correspondence and next falsifier

The first unsupported correspondence is now sharply localized:

> identify an inherited executed P1 source operation whose provenance-bound output causes the relevant same-row parent spare in this factual M9-style object, with the fixed presentation and target already specified, then show the unchanged M9 reader consumes it before erasure and the affected descendant retains the resulting contrast.

A valid completion needs two admissible preparations with the same complete initial receiver restriction and a different retained descendant consequence, without inserting the parent gain, reader, target, or readout by hand. Until that source-to-marker relation is earned, PN/Bl/Side, native receiver availability, the event/state/record correspondence and the Path-A physical bridge remain NOT_DERIVED.

## 7. Exact inspected evidence

- Archived M9 dispatcher and consumer: `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py`, especially `native` and `produce`, at PR #227 science commit `a0075c01e25ea55f22b5851b478c87d203d5e243`.
- Independent case reconstruction and M9 trace verification: `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/verifier.py` at the same commit.
- Inherited descendant writer: `ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py`, `clear_role`, pinned by the M9 source to parent commit `f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8`.
- Author source audit and factual/control trace: https://github.com/proteinfoldingengine/WetLabEngine/pull/227#issuecomment-7392930299
- Prior accepted remote-transient boundary: https://github.com/proteinfoldingengine/WetLabEngine/pull/227#issuecomment-7391631544
