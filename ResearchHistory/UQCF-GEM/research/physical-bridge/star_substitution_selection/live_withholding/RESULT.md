# Withholding one executed loss changes a later receiver write

In a prepared fourteen-site v16.53 call, a leaf loses label 2. A later clearance consults the live sites still holding 2 and copies label 0 onto them. When the worker returns to the leaf, it finds 0 absent and adds it. Suppress only the early loss and the clearance itself gives 0 to the leaf. On re-entry the existing membership check finds 0 already present and skips the write. Both complete paths pass the original verifier, take 31 primitive edits, and reach the same canonical endpoint.

The early cut carries one original in a faithful preparation. The identical native behavior occurs when the complete starting holdings are unchanged and that same cut carries zero originals. This identifies a causal dependency of an actual receiver decision on an earlier loss of membership. The incoming original grade and the internally launched first event remain open. Status is author-reproduced and awaiting independent review.

## The actual read and its intervention

The outer root has a nine-site source branch and a ternary branch. The source branch has four children. Its first child, site 2, has children consisting of a binary subtree and the focal leaf, site 6. Its other three children are leaves. The two-label palette at site 2 initially contains 1 and 2; the outside palette also contains 0. The ordered input has holding masks (7555,9823,1135) and initial rank profile (1,2,1,2,2). Use one original per initial incidence.

The original native worker's first physical edit removes label 2 from site 6. We repeated the full call with a gate that omits exactly that primitive write and its snapshot. The gate matches the physical label and site. It neither patches a returned child path nor restarts a downstream operation. All original branch tests, validation and later writes run. An inert instance of the gate reproduces the original path; the baseline operand traces come from the unmodified worker.

| At physical leaf 6 | Execute the first loss | Withhold the first loss |
|---|---|---|
| Proper sites carrying label 2 when the clearance reads them | 3, 5 | 3, 5, 6 |
| Does the clearance give 0 to leaf 6? | No | Yes, edit 10 |
| Does the leaf hold 0 when its returning normalizer tests membership? | No | Yes |
| Does that normalizer issue its own addition at the leaf? | Yes, edit 20 | No |
| Focal loss that actually moves the original at 6 | Edit 1 | Edit 11, during clearance |
| First ternary read | After 26 edits | After 26 edits |

The set of used *labels* is {1,2} in both arms. There is a unique spare role, 0, at that clearance. The differing operand is the addressed list of sites which hold donor label 2. The second operation reads the 0 bit on the same leaf, a different operand produced by that clearance. The role correspondence is made inside the original helper. Terminal holdings and final ownership of every original agree between the completed interventions. A terminal comparison alone misses the causal distinction. [Primitive and clearance source](https://github.com/proteinfoldingengine/WetLabEngine/blob/040cb8bd278c64d14203eecdf157ccb384e6c2ba/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L35-L68) · [Returning expansion](https://github.com/proteinfoldingengine/WetLabEngine/blob/040cb8bd278c64d14203eecdf157ccb384e6c2ba/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L147-L154) · [Traces](controls.json)

**A conditional occurrence record.** On this route, let E mean that the focal holding of 2 disappears between the first rank-one expansion at site 2 and the later clearance. In the demonstrated interval there is no regain of 2 before clearance. The first expansion makes the holding present even if it was initially absent. Label 0 is absent throughout the proper descendants just before clearance because it is the spare. The clearance gives 0 to the focal leaf exactly when it still holds 2. Between the clearance and the returning expansion there is no other focal 0 write. Consequently the later native addition of 0 occurs exactly when E occurred. Its data operand is one local bit. This implication relies on these inherited operations and exclusions. Arbitrary histories leading to the same bit do not inherit the implication. Both arms eventually lose label 2; the distinguishing event is its loss **before the clearance**.

**Same holdings, different custody.** Begin both preparations with the same complete labeled table and the same original identities. In the second preparation make the admissible source loss at site 6 and regain its membership before invocation. The original has moved to its parent and the regained holding has zero original grade. Both preparatory states have the same exact ranks; invocation holdings are identical. Repeating both treatments gives the same native reads, writes, complete edit words and endpoints. The original at site 6's parent has a different prior custody in this control; the receiving label-0 prior at the focal leaf is the same. Exact P1 gives focal payloads 1 versus 0 for the edit-1 cut and 1 versus 0 for the delayed edit-11 cut. The two preparations also converge to the same final identity ownership. [Exact grade replay](numeric.json)

A separate unmodified run starts with label 2 entirely absent at that leaf. The worker itself adds 2 there at edit 1, removes it at edit 2 with zero originals and makes the same later 0 write. This is positive evidence for the occurrence of a loss in the specified interval and a direct counterexample to reading that later action as evidence of a *positive* loss.

## Controls on admissibility and presentation

- **Another pair of unchanged worker runs.** On a second fourteen-site tree replace the rank-one focal parent by a four-leaf, rank-two parent. Fix the complete physical starting holdings and original units. Exchange only the presentation of two leaves, transporting their addresses back for comparison. In one run the clearance reads physical site 6 and gives it 0 at edit 16. In the other the donor footprint is physical site 3. The re-entry planner finds 0 absent at physical site 6 and the physical lift gives it 0 at edit 25. Its actual re-entry membership read is present versus absent. The original born at 6 moves at edit 17 versus 5, then traverses the same next two edges at edits 18 and 33 in both arms. Both complete paths verify. Other physical endpoint masks differ in this comparison. It supplies a genuine stock counterpart to the write switch; the isolated first fixture supplies the causal control.
- **Opposite top-level presentation.** Visiting the ternary branch first moves its read ahead of all primitive edits. The same within-branch omission still changes the clearance footprint and returning addition. This separates the demonstrated local dependence from ordering relative to the unrelated anchor.
- **All six palette orders on the first fixed input.** Three give label 2 as the first focal loss, three give label 1. Four have a clearance and two have none. Both the initial invocation and the presentation are supplied. There is no presentation-independent launch of this specified contraction in this test.
- **A sharp failure in the earlier tree.** In a version of the [prior handoff](../four_child_provenance_handoff/RESULT.md) with both marked tips occupied on invocation, withhold the early loss of label 1 at site 3. At the later loss from site 2, the used-label set changes from {0} to {0,1} while the child width remains one. The unchanged guard raises `proper union not compact` before performing the onward cut. In the source-first presentation all seven returned counterfactual edits pass the primitive and bounded-excursion prefix checks. The original completes in 20 edits. Both positive-original and zero-original preparations exhibit the same failure. No terminal result is assigned to the interrupted path.

**What the archive contains.** We replayed all 72 registered nested cases having an outer four-child caller at ranks below four. We screened only positive first-pass losses whose site is absent from the later same-label clearance footprint in its own subtree. The 23 distinct matching case/label/site triples all interrupted the worker when that actual loss was withheld. Nineteen raised `inexact interior lift` and four raised `root step not primitive`. Nine had an independently admissible returned prefix; fourteen had already left the prescribed path class. Case 2771 is an example with an admissible returned prefix. The fully verified 31-edit fork above is a new preparation rather than a counted occurrence in this archive screen. [All attempted omissions](archive.json)

## What the numeric path consumes

We tracked every original by identity and separately applied the pinned foundational `Pruning.aggregate` on the actual label-2 contractions in all four successful arms. Each parent increment agrees with the individual originals transferred. We also traced the unchanged v15.56 `pruning_response.run()`. On each of its four fixed examples the array returned by `push` is the very object passed to the coarse `solve`. The caller supplies both carriers and initializes a unit at the final indexed fine address. It returns numerical discrepancies and a classification. Its solve does not dispatch a membership edit in v16.53. The separately inspected v15.56 `source_binding.classify()` declares a source-event/full-address record and leaves amplitude unassigned. These are findings about the named entry points. [Numeric caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/040cb8bd278c64d14203eecdf157ccb384e6c2ba/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/pruning_response.py) · [Binding declaration](https://github.com/proteinfoldingengine/WetLabEngine/blob/040cb8bd278c64d14203eecdf157ccb384e6c2ba/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/source_binding.py) · [Object-identity and exact P1 checks](numeric.py)

This narrows the next search to a receiver operand that can differ across the two matched-custody preparations, or an inherited source rule that forces a positive event independently of the palette. For the inspected stock invocation identical input masks, tree, ranks and order give the same deterministic decisions. The dataflow proved here is early loss → donor membership → receiver membership → re-entry action.

## Reproduce

From the repository root use Python with NumPy available for the archived numerical caller. The scripts verify the original source identities through the preceding handoff's loader. The intervention is confined to the experiment's in-memory copy; the repository worker is unchanged. The input design and source-versus-custody comparison were [registered before execution](PLAN.md).

```sh
D=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/live_withholding
W=ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary
python "$D/controls.py" "$W" > /tmp/uqcf-live-controls.json
cmp /tmp/uqcf-live-controls.json "$D/controls.json"
python "$D/archive_scan.py" "$W" > /tmp/uqcf-live-archive.json
cmp /tmp/uqcf-live-archive.json "$D/archive.json"
python "$D/numeric.py" "$W" > /tmp/uqcf-live-numeric.json
cmp /tmp/uqcf-live-numeric.json "$D/numeric.json"
```

[Read and write instrumentation](assay.py) · [Prepared and unmodified controls](controls.py) · [Registered-case filter](archive_scan.py).
