# Which clone acts, what the endpoint forgets, and what survives one change of scale

In both 13-site marker preparations from PR #186, the holdings identify a unique ordered M4 clone if we require its addressed effect to be independent of presentation and to add exactly one incidence with no erasure. The same command is the unique presentation-independent clone that strictly reduces the nonempty family of compatible rooted trees. The first criterion uses no tree. Both are proposed selection principles. The archived worker still takes an operations list as input.

Two one-write histories then reach the same named holdings through different edited sites. The endpoint determines X's parent while forgetting which site received the write. Repeating the same clone has zero effect. Folding the new exchange symmetry can preserve X's parent if the merged site counts twice; the folded holdings admit no further exchange. These conclusions refer to finite holdings tables and the specified bounded-arity tree class.

[Pre-execution plan](https://github.com/proteinfoldingengine/WetLabEngine/blob/7a60c589631181e0ee0b5bc88947b6d65de3a9b2/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/clone_repetition/PLAN.md) · [Frozen inputs, compatibility rule and two original tree enumerators](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0ed374287abb3bc34b173ec108a37dd5862eab4/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood/RESULT.md) · [Stock M4 source](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0ed374287abb3bc34b173ec108a37dd5862eab4/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L107-L130)

## A selection test on the holdings

Let a site's row list its labels. An incidence is a pair consisting of a site and a label it holds. For an ordered pair of distinct labels (u,v), take the rows with u alone of the two labels as slots, and those with v alone as donors. For each distinct donor row, M4 makes a demand by replacing v with u. It assigns demands to slots, filling any surplus slots with the entire palette. This study uses uniform row floors of one, as in PR #186. Names track physical sites and labels across presentations.

When there is one slot a and one donor b, removing u from a and v from b leaves two residues. If the first is a proper subset of the second, M4 adds their difference at a. This test is invariant under renaming the labels and reordering the sites. In either active input only (8,9) passes. The difference is one marker. Removing the marker from the preparation turns the test off. So does completing the write.

| Preparation | Marker written | X's possible parents before | X's parent after | Unweighted fold | Fold counting both sites |
|---|---:|---|---|---|---|
| Z holds {9,2} | 2 at Y | A or B | B | A or B | B |
| Z holds {9,5} | 5 at Y | A or B | A | A or B | A |
| Z holds {9} | No edit | A or B | A or B | — | — |

We also tested all 90 ordered pairs on each active input. In either case 37 are refused for too few slots. For 46 others, exchanging the presentation positions of two slots changes the addressed output. Three further commands fill slots with the entire palette. Each adds more than one incidence. Only four changing singleton commands remain.

| Ordered pair | Incidences added / removed | Cover number after | Trees after | Old trees surviving |
|---|---:|---:|---:|---:|
| (8,9) | 1 / 0 | 4 | 1 | 1 |
| (9,8) | 0 / 1 | 5 | 10 | 3 |
| (4,7) | 2 / 2 | 4 | 0 | 0 |
| (7,4) | 2 / 2 | 4 | 0 | 0 |

For the 46 presentation-sensitive commands, the inputs have distinct rows and distinct donor demands. The first two target rows differ even when there is only one demand, because a surplus slot receives the full palette. Swapping their presentation therefore witnesses dependence. In the full-palette cases any surviving old tree would yield a new admissible tree by exchanging its original root with a newly universal site. This new root was impossible before. These commands therefore cannot produce a nonempty proper subset of the original tree family. The tree class throughout permits zero, two, three or four children and requires a child to hold a subset of its parent's labels. A physical root address is never supplied.

The complete panel covers 594 ordered commands across the two marker inputs, their outputs, their quotients and the neutral input. Every accepted command and its two-command repetition passed the stock verifier. Each refusal was checked against the separate slot-count inequality. The archived safe and exact indicators are both true for (4,7) and (7,4) on the marked inputs, even though both eliminate every compatible tree. The original M4 predicates by themselves therefore do not select the desired write.

## Identical endpoints after different writes

Fix marker m equal to 2 or 5. Compare the original input with the input obtained by exchanging sites Y,Z and labels 8,9 together. All other sites and labels are fixed. In both histories the unique presentation-independent single addition is enabled.

| History | Initial Y | Initial Z | Enabled command | Edit | Final Y and Z |
|---|---|---|---|---|---|
| Original | {8} | {9,m} | (8,9) | Y gains m | {8,m}, {9,m} |
| Exchanged | {8,m} | {9} | (9,8) | Z gains m | {8,m}, {9,m} |
| Direct preparation | {8,m} | {9,m} | Empty list | None | {8,m}, {9,m} |

Every named row and every label agree at the endpoint. The two active histories each take exactly one primitive edit. Following either with the very same (8,9) command inside the original worker gives an identical second clone fact, including both path offsets, and zero further edits. The first clone facts and incoming paths still differ. The stock clone reads the current rows and the next supplied pair to compute its next move.

**Lower bound on provenance.** A decoder of the common endpoint alone cannot return the correct last recipient in both active histories. Equivariance gives an independent argument: the endpoint is fixed by the exchange, while neither candidate site is fixed. If the required decoder distinguishes no event, an edit at Y and an edit at Z, its additional accessible state needs at least three distinguishable values over this endpoint. This bound is attained as a representation by the added-incidence set, empty for direct preparation and respectively {(Y,m)} or {(Z,m)} for the active transitions. The exchange fixes the empty set and interchanges the other two. A single occurrence bit suffices if occurrence is the only question. Binding the recipient-bearing record to an inherited consumer, and launching its use, are separate open requirements. No elapsed-time input or path position is needed for the lower bound.

## Repetition of an accepted fixed command

For any accepted M4 pair with fixed palette, floors and presentation, the endpoint operation is idempotent. The donor rows are untouched. If there are d distinct demands, the first d slots in the worker's floor/index ordering become their assigned u-exclusive demands. The remaining slots receive the full palette and cease to be exclusive. On the next call, the same demands and precisely those first d slots remain in the same order. Every assignment is already satisfied, including the case d = 0. Hence repeating the pair makes zero primitive edits. Clipping the intermediate path preserves its endpoints. The result holds for the fixed command even with nonuniform floors and repeated donor rows. Another enabled operation or a transformation of the state would require an additional argument.

## What survives the symmetry quotient

For both marker arms, the full type-preserving automorphism group of the holdings has order one before the edit, two after it and one after folding its orbits. The unique nonidentity automorphism of the fine output is the simultaneous site and label exchange above. Identifying Y with Z and 8 with 9 changes 13 sites and 10 labels to 12 sites and 9 labels. The names Z and 9 in the checker are quotient representatives. The worker produces the fine symmetry; taking a quotient is an analyst-supplied operation.

The fine table admits one tree. Each unweighted quotient admits three. At the parent of the merged site, their physical child counts after lifting are 4, 5 and 5. Only the first is legal. The factor two comes from the cardinality of the site orbit. It recovers the fine answer in both preparations without fitting a weight to the parent.

**Lifting argument.** Suppose an involution swaps exactly two sites a,b and exactly two labels u,v, with a holding u alone of the pair and b holding v alone. All other sites and labels are fixed. In an invariant rooted tree the two sites are incomparable by holdings, and a fixed child cannot have either as parent since it would need both. They are therefore leaves sharing one fixed parent. Fixed rows contain both exchanged labels or neither. For fixed-to-fixed edges and for the edge from the merged leaf to a fixed parent, containment descends and lifts exactly. Thus invariant fine trees are in bijection with rooted coarse parent assignments in which the merged site is a leaf and each parent's total number of physical children is zero or between two and four. Count the merged leaf twice and every other child once. A single coarse child of weight two is legal. The replay includes that boundary case. The fine tree here is unique and hence invariant. This argument does not recover arbitrary finer trees that break the symmetry.

The folded tables are rigid, and the all-pairs scan finds zero presentation-independent single additions there. These examples supply one exact coarse description; they do not establish repeated scale change, a scaling exponent or a nontrivial scale-invariant limit. The original pre-anchor contraction and its causal handoff remain open in the separate star-worker line.

## Reproduce and challenge

From the repository root run the following with Python 3.9 or later. The script checks the Git blob IDs of all four upstream modules before calling the archived producer and verifier.

```sh
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/clone_repetition
archive=ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity
python "$audit/check.py" "$archive" > /tmp/uqcf-clone-repetition.json
diff -u "$audit/results.json" /tmp/uqcf-clone-repetition.json
```

The frozen plan named the singleton-command panel, repeat and quotient tests. The full ordered-pair panel, single-addition criterion, mirrored histories, provenance lower bound and multiplicity lift are follow-up analyses. The main open test is to find an inherited operation that uses the distinct added incidences in the two equal-endpoint histories to change its next physical action with the same next input. A positive witness would have to identify where the receiving operation already accesses the record.
