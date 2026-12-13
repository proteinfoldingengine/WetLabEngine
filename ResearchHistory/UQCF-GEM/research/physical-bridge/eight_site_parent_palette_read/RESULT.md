# A parent’s holdings can change a child’s next branch visit

In [PR #236](https://github.com/proteinfoldingengine/WetLabEngine/pull/236), the ordinary M1 packet reached the child without consulting its parent’s current labels. This experiment asks whether an already existing operation can make a different decision with the child held fixed. It runs the archived v16.52 recursive normalizer on the same eight-site topology. It does not wire that routine into M1.

## Matched preparations with no intervention

Keep the marked child and its sibling unchanged. In the modified preparation, put only label 2 on the opposite branch, including its three leaves. The two branches under the root now have disjoint label sets. Within each pair, change exactly one membership: label 0 at the marked child’s parent. The target profile, initial child, topology, traversal and label priority are identical within the pair. The normalizer is called once per arm. No observation hook, supplied child address or intermediate edit is used in these runs. The normalizer itself enters the branch, obtains the labels held at its parent, and uses that list to encode the recursive problem.

| Marked child gains label 0 | Parent initially holds 0 | Parent initially lacks 0 |
|---|---:|---:|
| During its branch visit | 1,152 | 0 |
| At any point on the complete path | 1,152 | 288 |

Both complete paths in all 1,152 pairs passed the archived verifier and ended at the same canonical holdings. Each denominator represents two mirrors, 24 sibling orderings, and 24 label priorities. Later operations can therefore erase evidence of the difference at the branch visit. For the recorded default order, the first child gain occurs at edit 3 with the parent initially holding 0 and at edit 7 with it initially missing. In 864 initially missing presentations the child never gains 0 anywhere. In the **original** overlapping preparation, expansion at the root fills the missing parent label before recursion. Both arms then give 0 to the child during the visit in all 1,152 pairs. All 2,304 of those complete paths also verify.

## Before and after the parent is read

On the original overlapping preparation, start the parent with label 0. After root expansion, impose one diagnostic removal immediately before the existing parent-support reader runs, or immediately after it returns. Let the same outer call continue in each arm. The histories up to removal and the full holdings immediately after removal match between the two timings. The sham reproduces the untouched trajectory. For verification, insert the imposed edit into the recorded timeline at its actual position.

| During the branch visit | Sham | Loss before read | Loss after read |
|---|---:|---:|---:|
| Parent’s captured list contains 0 | 1,152 | 0 | 1,152 |
| Child actually gains 0 | 1,152 | 0 | 1,152 |
| Complete path passes verifier | 1,152 | 864 | 0 |

With an early loss, all runs completed the branch without writing 0 to the marked child. The remaining 288 early-loss paths missed the required canonical endpoint. With a late loss, the list already contained 0 and the child received it while its parent lacked it. Every late-loss path failed state admission. Neither diagnostic loss arm restored 0 at the parent after the intervention. The transcript includes a valid early-loss example and a failed one. This isolates the read that matters to the recursive delivery. The routine samples the parent before entering the branch, so a loss after that read is too late to change the captured list.

## Scope and reproduction

A parent membership can gate a child gain on an ordinary, verified call in the disjoint preparation. The change in the opposite branch is deliberate and common to both arms. The original preparation supplies the complementary intervention and overwrite controls. The existing recursive operation carries a parent distinction into its child branch once entered. The tree, target, traversal, and entry call are supplied. Neither experiment shows the original M1 packet invoking the rule, a spontaneous parent loss, or a physical mechanism.

[Prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d8eed48673383ac7a3b26887e2f1364d6e8a24e/ResearchHistory/UQCF-GEM/research/physical-bridge/eight_site_parent_palette_read/CONTRACT.md). To reproduce, run `python3 -B replay.py /path/to/v16.52-recursive-ternary-composition > actual.json` and compare with `result.json`. The script checks the producer, verifier and coverage dependency at archive commit `63bdb1e6c38b13385213e3003b1415374914afb4`. The evidence includes the measured target, priority, complete trajectories, phase boundaries, and exact verification failures for the examples.
