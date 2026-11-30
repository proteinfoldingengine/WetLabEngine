# Nested source holdings set the receiver's goals and switch a live relay

Two exterior overlaps in one running recursive normalizer determine the entire three-label goal order of a receiving region. Its first transfer is the same in a paired construction. After receiving c from X, Y sends that c on to previously untouched Z in one arm and retains it at the end of the local call in the other. No per-transfer destination, second command, target label list, or diagnostic reader is supplied to the running receiver. The parent code derives the label order and the receiver executes the writes. The visit order within the receiver still matters.

The [#198 experiment](../collective_receiver_writes/RESULT.md) verified a live relay under a fixed assignment. Its [same-worker stop/relay control](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7268855241) and [prefix counting argument](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7268960084) left the assignment open. The [#195 source inspection](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7267087789) identified one source-dependent column in actual recursion. The present construction composes two such decisions and tests whether the existing receiver uses the resulting order. The positive pair was constructed for this experiment.

## The source intervention

Start with nested regions M and R. R has tips X, Y, Z holding c, a, b respectively. The parent M has children R, a source leaf holding a, and a spectator holding d. The root has children M, an outer source leaf, and a spectator holding e. R holds {a,b,c}, M holds {a,b,c,d}, and the root holds {a,b,c,d,e}. The outer source holds b in one arm and c in the other. All other physical rows match. Both alternatives are reachable from a common source {b,c} by deleting one membership with the full initial cover profile unchanged. This intervention is prepared outside the run.

In the [v16.53 producer](../../../demos/v16.53-four-child-boundary/producer.py), `_normalize` at a ternary parent of cover rank two finds a pair of child heads sharing a label. If the receiving child belongs to that pair and its required width is less than the current palette size, the parent moves that shared label to the front of the child's actual column list. It builds the child state on those columns and immediately calls its normalizer. Each focal parent has exactly one overlapping pair and one label in the overlap. At the outer level that label is b or c. At the inner level it is a. The receiver therefore gets (a,b,c) or (a,c,b) for **every** original palette order. We measured the cover ranks from the holdings and passed them through the existing interface.

For bottom visits X, Y, Z, both arms first do the same four edits. X adds a and drops c. Y adds c and drops a. The local table is now (a,c,b). The two suffixes are:

| Outer source | Next demanded label | Actual remaining local writes | Local return |
| --- | --- | --- | --- |
| b | Y needs b, which Z holds | Y adds b and drops c. Z adds c and drops b. | (a,b,c) |
| c | Y already holds c | No further edit | (a,c,b) |

In the first arm Z's holdings were unchanged through the entire first transfer. The running code sends the label Y just received to the site holding Y's demanded label. Its saturated child loop uses the current role list and `flat.index(y)` to locate that holder. These are four-edit exchanges in nested recursion. The spare-label star in #198 uses a different six-edit exchange. The native verifier permits a total cover-rank departure of at most one per frame, and the focal paths attain one. The two arms reach the same physical endpoint after the entire outer call for each common presentation.

## How much order comes from the holdings?

For a receiving alphabet of q colors, suppose each ancestor on the active chain has one shared label on the selected pair, promotes it, and passes it down to the next selected child. Suppose all these labels belong to the final receiver's palette. Restriction to a subset preserves order. Moving a surviving color to the front commutes with restricting the resulting list to the final palette. Therefore the final order consists of the distinct promoted labels, most recently promoted first, followed by the unpromoted labels in their original relative order. Induction on the chain proves the formula, including repeated labels.

With h distinct promoted labels, all and only **(q−h)!** bottom orders remain possible when the ambient palette order varies freely. At least q−1 distinct promotions determine the full word. This is a statement about an ordered list of *colors*. Assigning that list to named leaves also requires the order of visits.

We replayed a single promotion, a repeat, two distinct promotions, a three-level chain with a repeat, and a four-tip receiver with three distinct promotions. The four-tip case recovered (a,b,c,d) for all 24 relative orders of the active colors. In an exclusion control the outer source shared e only with the exterior spectator. The outer promotion then missed the receiver, and two bottom targets survived. Leaving the outer source unresolved as {b,c} also restored two possible targets.

The primary panel had **930 matched presentations**. It covers all 216 combinations of sibling orders at fixed palette and all 720 combinations of bottom order and five-label palette at fixed ancestor traversals, counting the six shared presentations once. In every pair, the bottom region had identical physical histories through its first visit, and exactly one arm then exchanged the remaining two leaves. A nonempty first exchange occurred in 620 presentations. In 310 the first receiver itself was the next actor and passed the acquired label to the untouched third site. Source b was the continuing arm in 465 presentations and source c in 465. These are deterministic presentation counts.

## Recovering the unordered tree

We added private label f at the outer source and its ancestors and private label g at the inner source and its ancestors. Thus the outer source is {b,f} or {c,f} and the inner source is {a,g}. Both overlaps used by the receiver remain singletons. We enumerated parent assignments on the ten site rows using child-support containment. The enumeration receives neither a proposed edge list nor a designated root. It rejects cycles, disconnected assignments, and disallowed arities. Counts distinguish trees on the same physical sites and ignore sibling order.

| Admissible trees per arm | Original rows | With private labels |
| --- | ---: | ---: |
| Native v16.52 arities 2 or 3 | 40 | **1** |
| Native v16.53 arities 2, 3 or 4 | 280 | 19 |
| Broader arities plus the three named internal cover ranks | 32 | 2 |
| Broader arities with every internal row equal to the union of its children | 24 | 1 |

For the tagged rows only the root, M and R can contain at least two other distinct sites as children. A ten-site tree uses nine edges. Under the v16.52 arity ceiling, each of those three must have three children. The root must take M, the e spectator, and the f-bearing source. After those slots are filled, M must take R, the d spectator, and the g-bearing source. R takes X, Y, Z. This recovers the unordered tree from holdings in the predecessor worker's own model. The additional union condition in the last row is an optional restriction in the broader model.

Using the reconstructed tree, we calculated its cover profile, serialized it in **all 216 sibling orders**, and ran the unmodified [v16.52 worker](../../../demos/v16.52-recursive-ternary-composition/producer.py). Full paths passed its independent verifier. Scrambling the input row indices before reconstruction gave the same physical tree. A further 282 matched tagged presentations passed the v16.53 checks. The reconstruction is our mathematical inverse; the historical worker's API takes an ordered tree as input. If a tagged source is visited first, the stock worker can trim {b,f} to {b}. It computes the overlap before that trim, so this observation alone does not establish a new causal read of the deletion.

## What still selects continuation?

Hold the tagged physical rows, recovered unordered tree, ambient palette, derived goal word and first X-to-Y transfer fixed. With source b, changing only the order of the two remaining visits preserves all five global physical states through that transfer. The local continuation changes as follows:

| Physical visit order | Outer source b | Outer source c |
| --- | --- | --- |
| X, Y, Z | Y sends c to Z | Local return |
| X, Z, Y | Local return | Z sends b to Y |

Once X has acted, the exterior source fixes the only possible direction and payload **if** a second transfer occurs. The order of the two remaining visits decides whether it occurs. With a common remaining order, changing the source flips that decision. The same source and prefix admit both silence and a transfer across the two traversals. A receiver target word has been derived, while an internally selected next acting site and root invocation remain open. The program's eventual canonicalization also erases this local distinction from the common terminal table.

## Archive and reproduction

The result uses original recursion on constructed input states. Separately we regenerated the v16.52 parent campaign certificate and matched its published compressed SHA-256, `374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9`. Among its 7,236 records, 72 cases have the template H and the (2,2,3) profile prefix used in the historical screen. Their entire paths were reverified. Both ancestor promotions executed in 24. None of these 72 exhibited the strict pair of distinct promotions retained at the three-color receiver. The new switching pair is a reproducible extension of the worker, with separate evidence from those historical cases.

The prospective primary, hierarchy, and predecessor-reconstruction tests are in `PLAN.md`, `TREE_PLAN.md`, and `RECOVERY_PLAN.md`. From this directory in the PR checkout, including the two committed stock demos and the v16.52 scientific certificate:

```sh
set -e
python3 -B replay.py > /tmp/nested-primary.json
diff -u expected.json /tmp/nested-primary.json
python3 -B hierarchy.py > /tmp/nested-hierarchy.json
diff -u hierarchy.json /tmp/nested-hierarchy.json
python3 -B recovered_run.py > /tmp/nested-recovered.json
diff -u recovered.json /tmp/nested-recovered.json
python3 -B archive_check.py > /tmp/nested-archive.json
diff -u archive.json /tmp/nested-archive.json
```
