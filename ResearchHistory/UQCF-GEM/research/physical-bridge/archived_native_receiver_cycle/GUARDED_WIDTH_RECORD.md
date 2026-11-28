# One stock normalization requires a source release, writes at a width-selected receiver, and uses its record

The v16.53 four-child rank-three normalizer exhibits all three properties in one uninterrupted execution. The receiving fork is predictable before the call. In the focal runs its acquisition is the second half of a genuine guarded transfer from the original holder. A subsequent recursive normalization in that same call reads the stored label and moves it to another leaf. These runs use new preparations of the historical producer.

## Why the destination is fixed

The four upper branches are S, A, B and U. S holds {3,6}, U holds {7}, and both A and B hold {0,1,2,4,5}. A and B have identical topology: a four-leaf fork and one further leaf. In the wide branch, the four leaves use 0,1,2,4 separately and the other leaf uses 5. The five roles are distinct. In the narrow branch all five leaves use 0. Swapping those descendant preparations exchanges their required widths, five and one, while leaving every upper holding fixed. The upper cover number is three.

The minimum feasible palette has five positions. A width-five fork uses all five. The other three width-one branches must carry distinct singletons to give cover number three. The historical lexicographic constructor assigns those singletons positions 0,1,2 in traversal order. Positions 3 and 4 can therefore occur only in the width-five fork at completion, for every upper traversal and every leaf order. This is a property of the four-child complement routine's own target allocation. It has a different proof from the disjoint block formula.

A selected label x, either 3 or 6, is at position 3 in the central palette [0,1,2,x,4,...]. Five enclosing rank-two calls can derive that prefix from singleton overlaps with their nested branch, with disjoint spectators. The direct order panel fixes the prefix. Eight complete enclosing runs, including reversals of the global palette and enclosing sibling orders, regenerate the predicted central subpaths. No per-edit command enters those calls.

## Release, write and subsequent use

In the reference run A is wide and x=3. Edit numbers start at one.

| Edit or boundary | Physical change |
|---|---|
| 74 | S releases 3 |
| 75 | A acquires 3 |
| 78 | A's single-leaf child acquires 3 as the stock lift clears its old role |
| 95 | Upper reconfiguration is complete. A and that leaf still hold 3 |
| 96–101 | A's recursive call moves 3 into its four-leaf child and a leaf there, while moving 4 back to its single-leaf child |

Immediately before the release, A is the only upper branch missing x. A premature gain would make x alone cover all four branches and reduce the upper cover number to one. The permitted deviation from the target of three is one. The measured upper ranks before release, after release and after the stock gain are 2,2,2. Three interventions in separate fresh executions gave the same results in all four focal combinations of wide branch and selected label.

- Undoing just the source release in the original complement guard blocks the pending gain with `cover deletion`.
- Restoring the source incidence in the physical lift makes the pending frame require two edits. The lift rejects it with `root step not primitive`.
- Withholding the acquired incidence at the wide branch's root blocks the original descendant writer with `clearance root boundary`.

These are diagnostics on original worker inputs. A second test uses two valid full paths. In the control the wide root initially also holds x; all its descendants start as before. At the subsequent reader boundary the two complete trees agree except at three sites strictly inside the wide branch, where the assignments of x and 4 differ. Both roots and all exterior records agree. The stock reader performs six physical edits in the transfer case and zero in the control, reaching identical central endpoints. The full source atom for each focal release also passes the independent v16.26 verifier. The stored content established here is the selected label.

## How much survives a change of order

The panel covers both possible wide branches, both selected labels, all 24 upper traversals and both orientations of each fork's binary split. The four children inside each smaller four-leaf fork keep their reference order in this panel. The terminal upper allocation follows from the width proof without this restriction. Read-only instrumentation of the original complement planner identifies genuine transfers separately from initial filling.

| How the wide branch first acquires x | Runs out of 384 |
|---|---:|
| Guarded transfer from original holder S | 64 |
| Guarded transfer from another branch that acquired x earlier | 64 |
| Initial filling of an absent incidence | 256 |

All 384 central trajectories passed the original path verifier, retained x in the wide fork and one of its leaves at central completion, and made a subsequent descendant gain of x after the upper lift returned. The twelve interventions and four matched six-edit versus zero-edit comparisons concern the four focal runs. Their traversals put S first and the tested wide fork second. The 384-run panel avoids inferring that every traversal follows their causal route.

As a negative control, we revisited the preceding disjoint packing example. In one source-first exchange, restoring x at S in a copy of the receiving worker's input reproduced all four of its physical edits, with only that restored bit differing. This worker checks the recipient subtree. The complement-transfer guard above checks the other holder as well.

The experiment leaves the occurrence of normalization, the prepared hierarchy, and the inherited update laws as inputs. It establishes neither a universal guarded first hop nor permanent storage after enclosing operations.

[Checker](guarded_width_record.py) · [Numerical results, source records and complete focal paths](guarded_width_record_results.json) · [Earlier destination theorem](WIDTH_SELECTED_DESTINATION.md) · [Historical planner](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py)

From the repository root, run with Python assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/guarded_width_record.py ResearchHistory/UQCF-GEM/demos
```
