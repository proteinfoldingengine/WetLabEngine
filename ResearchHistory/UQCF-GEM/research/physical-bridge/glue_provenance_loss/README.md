# Genesis Pin: original overlap gluing erases a proposed receiver distinction

**Status:** GPT-only bounded source audit and independent exact-formula replay. **Native bridge NOT_DERIVED.** No Gemini, no other AI reviewer, no physical interaction demonstrated. Stacks on [PR #295](https://github.com/proteinfoldingengine/WetLabEngine/pull/295), retaining the original fixed active/quiet controls and the prior PR294 source-provenance analysis.

## Source examined

Pinned source tree `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`:
- Original v16.23 `overlap-descent/engine.py` Git blob `b18f52109ccff9c7dc77542d3b8f3e5d5989102a`. Functions `push`, `glue`, `glue_many`, `glue_response`, `case` and `produce` were inspected.
- `push` aggregates exact rational grades from a retained view to an ancestor-closed restricted view.
- `glue` checks equality of the two grade pushforwards on their intersection, then returns a coefficient vector on the supplied union. `glue_many` iterates that operation.
- The original `case/produce` call path calculates maps and serializes certificates. **It does not consume a v16.26 loss receipt, select a receiver, or adopt any membership gain.** No cross-domain identification of these grades as physical signals has been demonstrated.

The [standalone replay](replay.py) follows the exact pinned formulas using fractions and tests the *separate, newly proposed* PR292 all-tied minimum-deficit precommit response rule. It is an independent reconstruction, **not** an original module import. Executing original `glue` is not equivalent to executing the proposed physical interaction.

## Exact matched two-world counterexample

Tree `p=(-1,0,0,0,1,1)`, indexed views 0,1,2. Both admissible original loss events delete root child1 from source view1, and nominated receiver view0 starts and ends with holdings mask3:

| | First event | Second event |
|---|---|---|
| Before | `[3,15,51]` | `[3,15,55]` |
| After | `[3,13,51]` | `[3,13,55]` |
| Source view1 after | `{0,2,3}` | `{0,2,3}` |
| Receiver view0 after | `{0,1}` | `{0,1}` |
| Other view2 after | `{0,1,4,5}` | `{0,1,2,4,5}` |
| Proposed gain at receiver view0 | children2 and3 | none |

Use the same explicitly **supplied** positive global source-grade `g=(1,1,1,1,1,1)`, and produce local grades by the unchanged mathematical `push` definition. The two source restrictions are identically `(4,1,1)`, and the two receiver restrictions identically `(3,3)`. Both original-style `glue(source,receiver)` computations return identical support `{0,1,2,3}` and coefficient vector `(1,3,1,1)` and pass compatibility and positivity.

Even adding view2 as a third gluing input produces the same **complete global union and final grade** `(1,1,1,1,1,1)` in both cases, because this consistent gluing reconstructs the fixed global source-grade. The third raw view support differs, and its local pushed grade differs, but neither survives in the *final glued grade output*. An enclosing operator that additionally reads those raw inputs could distinguish them; no such event-bound native consumer is shown here.

Thus `glue` does not provide the needed relational comparison simply by being an information-combination operation. A deterministic consumer of only the source/receiver pair's glued result, or only the fully glued global grade plus its unchanged own holdings and source identity, must behave identically on these two worlds, contradicting the PR292 proposed response. This is **not** a no-go for other grades, other admissible response policies, or an operator preserving additional input support information.

## Finite scope and exact counts

The independent replay enumerates all 20 ancestor-closed masks on the fixed six-vertex tree, all covered three-view states and all admitted root-child deletions whose cover rises **1→2**. It checks **2,721 source events** and **5,442 nominated non-source receiver observations**. Each view receives the `push` restriction of the same constant positive global grade; applying `glue` successively to all three views reconstructs precisely the original global unit grade in all 2,721 cases. Grouping proposed receiver outputs by (source role, receiver role, receiver holdings, entire glued global output) leaves **36 conflicting fibers out of 96**.

This is a deliberately degenerate, but fully compatible, grade preparation. It proves that the original operation does not **universally** transmit enough for the specified receiver decision; it does not prove no specially prepared grade could encode the missing comparison. Any such grade encoding would require an independently derived producer, physical semantic justification, routing, and active consumer.

## Narrow source-level conclusion

Original v16.23 gluing is a valid exact **passive** grade-composition mechanism; it does not autonomously create a receiver membership edit. Even a complete global grade may not expose the source/third-view incidence relations needed by the **new conditional** PR292 action. The missing information is not merely an arithmetic choice between positive grade values: it is an *event-associated, receiver-accessible relational record*.

A source-native success must name (1) where the comparison or another physically justified response-relevant distinction arises, (2) which unchanged code or physical mechanism transfers it, (3) the unchanged receiver read and adopted state change, and (4) why the exact active/quiet matched controls—and separately the quantum quiet family—hold. No precommit replacement can be counted as execution of the already committed original event.

**Unchanged status:** `native_bridge_status=NOT_DERIVED`, `complete_native_example_qualified=false`. No new postulate was silently added; no GitHub Actions or independent review claimed; no default branch merge or manuscript promotion requested.
