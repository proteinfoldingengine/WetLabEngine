# A leaf gain can protect the parent's surplus and supply a later stock write

The [target-withdrawal experiment](https://github.com/proteinfoldingengine/WetLabEngine/blob/b85efe5b8bf1cef597c7a8e1be50a07975cbe00e/ResearchHistory/UQCF-GEM/research/physical-bridge/nine_site_start/target_free/RESULT.md) compared *different preparations under one map*. Here we compare pruning and keeping from the *same surplus preparation* in each of the two nine-site examples. The distinction can enter a child and affect what the program does next. The starting choice remains supplied.

## Competing moves under the inherited rules

From the surplus state the parent can lose the extra label, or either of its children can gain that label. If the parent loses it first, both immediate gains become illegal because children must draw their labels from the parent. If a child gains it first, the addressed v16.26 parent loss is rejected as `non-leaf`. Reapplying the target-free October hull then leaves the entire gained state intact. The child’s own holding now records the distinction. Its own loss remains legal, so the protection lasts only while it holds the label.

For each preparation two independently computed sets of allowed signed edits agree exactly. There are 20 legal single edits from the surplus state and 18 immediately after pruning. The only edits unique to the surplus state are the parent loss and the two child gains of that label. The only edit unique to the pruned state is the gain restoring that membership at the parent. These counts exclude the option to make no edit. The legal-set comparison uses the rooted tree and membership conditions, with no endpoint target or priority. It establishes availability. Applying one of the alternatives remains a separate premise.

## What the program actually did

We ran the unmodified v16.52 normalizer with its supplied call, rank profile and priority. We varied all 720 label priorities for each preparation under the original branch order, then reversed the binary siblings and repeated. Both preparations gave the same counts. The table uses physical leaf identities traced through the change of presentation.

| First edit from surplus, per preparation | Original sibling order | Binary siblings reversed |
| --- | ---: | ---: |
| Parent loses the surplus | 120 | 120 |
| Leaf 3 gains the surplus | 240 | 120 |
| Leaf 4 gains the surplus | 120 | 240 |
| Another edit | 240 | 240 |

Both leaves initially lack the label. On the pruned arm no matched run had the same surplus gain as its first edit. The stock verifier checked the complete paths and the endpoints matched between arms within each schedule. Applying the hull or testing the parent loss immediately after the first leaf gain was a separate diagnostic intervention. The stock run itself proceeded without an inserted call. These frequencies describe an exhaustive sweep of software input orders, with no physical probability measure.

## Did any existing operation use the holding?

In a follow-up after the registered first-edit test, we observed the unchanged outer `replace_role` calls. We required uninterrupted retention of the leaf's newly gained label up to a later call and checked the full series of writes made by that call. The worker reads which sites in the branch still hold the donor label and writes its replacement at those sites. In 252 of the 360 leaf-first schedules in each preparation and sibling order, an outer call used the original surplus in exactly this way. The other 108 did not meet this particular continuous-retention and outer-call test. Every observed path matched its unobserved control frame for frame.

For example, in the canonical preparation under physical label order (0, 1, 3, 4, 5, 2), leaf 4 gains surplus label 5 at frame 1. At frame 3 the outer worker finds that leaf among the sites holding 5. It writes label 3 there at frame 5 and removes label 5 there at frame 6. The receiving holding participates in a later write in the same invocation. The outer worker has access to the branch; an autonomous observer or leaf-local decision mechanism is a further claim.

## What still chooses the receiver?

A simultaneous swap of the two binary leaves and their initially private labels fixes the complete surplus holdings, the rooted tree as an unordered tree, and the legal move set, while interchanging the two candidate receiver gains. The replay checks the full menus and holdings. Consequently a deterministic rule that respects that symmetry cannot select exactly one of those two gains on these inputs. Both leaves acting, neither acting, a symmetric probability law, or an additional physically available distinction are different possibilities. This symmetry does not exchange the parent loss with a child gain and cannot decide between them. While the program demonstrably uses a transient record, its supplied ordering can favor a physical receiver and the final holdings do not distinguish the earlier fork.

## Reproduction and scope

The [prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/d03b62b6415d5998a44183272547315fb5713528/ResearchHistory/UQCF-GEM/research/physical-bridge/nine_site_start/parent_child_choice/CONTRACT.md) distinguishes previously known material from the paired tests. Run `python -B test_choice.py` for [the registered outputs](evidence.json) and `python -B observe.py` for [the additional donor-read audit](observed.json). The scripts invoke the original producer, state and path verifier, atomic worker, and receipt verifier. This finite replay awaits independent review.
