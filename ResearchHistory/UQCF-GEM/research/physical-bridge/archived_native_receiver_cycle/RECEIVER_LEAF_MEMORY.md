# A source distinction survives in the receiver's leaves and changes its next repair

Two legal single deletions start from the same seven-node tree. Both remove an incidence at branch 1. Removing label 0 results in both leaves under branch 3 storing label 2. Removing label 1 results in both leaves storing label 1. At a later boundary the two trees agree at every site except those two leaves. The original lift reads the leaf contents when executing the same next local withdrawal. One execution requires four extra physical writes.

## How the record is made

The root has children 1, 2, 3 and 6. Branch 3 has leaves 4 and 5. The initial four label masks are [59,7,67,67]. Branch 1 holds {0,1,2,3}, branch 2 holds {1}, branch 3 and both its leaves hold {0}, and branch 6 holds {2,3}. The independent profile checker reads [3,1] before and after either deletion. The original atomic verifier accepts both records, each with zero rank change and a false trigger.

The v16.53 normalizer builds its root plan from the post-deletion state. When that plan removes 0 at branch 3, the old label still supports both leaves. The original lift finds an unused label present at the branch and copies it into both leaves before withdrawing 0 there. With 0 cut at the source, the receiver then holds {0,2,3} and selects 2. With 1 cut at the source, it holds {0,1,2,3} and selects 1. This is an existing writer with an existing downstream reader. The normalizer receives no receiver, receipt, replacement label, or root path as an argument.

| Boundary | Cut 0 at branch 1 | Cut 1 at branch 1 |
|---|---|---|
| Receiver and both leaves at preparation | {0}, {0}, {0} | {0}, {0}, {0} |
| First replacement of 0 on both leaves | 2 | 1 |
| First matched exterior, frames 13 and 11 | Full masks [71,77,123,75] | Full masks [71,125,75,75] |
| Withdraw 2 at branch 3 after seven further matching exterior edits | Add 1 on both leaves, remove 2 on both leaves, then remove 2 at branch 3 | Remove 2 at branch 3 |
| Canonical endpoint | [7,57,65,1] | [7,57,65,1] |

At the matched boundary, masking out leaves 4 and 5 gives [71,77,75,75] in both runs. All twelve remaining upper-branch edits agree. Restarting the original lift separately at the matched full states with that identical suffix reproduces every subsequent physical frame in each uninterrupted run. The receiving leaves are the sole differing input to this restart. Matching uses a structural boundary. The two frame numbers need not agree.

## Which event the local record can identify

The original atom admits exactly six single deletions from this fixed preparation. All leave the original receiver subtree untouched and admit the same rank profile. The checker runs every deletion, plus a no-deletion control, through the original normalizer.

| Cut site | Cut label | First label remaining on both leaves after 0 disappears |
|---:|---:|---:|
| 1 | 0 | 2 |
| 1 | 1 | 1 |
| 1 | 2 | 2 |
| 1 | 3 | 2 |
| 6 | 2 | 2 |
| 6 | 3 | 2 |
| No cut | — | 2 |

Thus the first replacement being 1 identifies the full source event within this fixed-prior, at-most-one-cut experiment. Its label and site determine the original atomic record given the common prior. The receiver stores a distinguishing label. Dictionary reconstruction across unknown priors or identifying the event from an untimed final snapshot are stronger claims. The focal pair was found by searching alternative preparations. This panel demonstrates existence and specificity on one prior.

## Relationship to the frozen archive

Historical cases 1515 and 390 have identical complete terminal masks and identical optional normalizer trace metadata. Their global path fields preserve distinct paths. The original record stores no additional state field at the flat receiver. Giving branch 3 one rank-one binary fork in those exact cases still yields the same clearance of 0 to 1 in both. The positive example uses four labels and a different preparation on that seven-node tree. It is a new admissible run of the original code. The checker regenerates the frozen certificate to Git blob 9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e and uses the original independent path verifier on the new paths.

The experimenter selected the initial tree, source alternatives, and invocation of normalization. The stock planner supplied the destination of the descendant writes, their contents, and their subsequent use, under its inherited palette and traversal order. The two runs coalesce at the canonical endpoint. An endogenous choice of initiating cut and a record surviving full normalization remain open.

[Checker](receiver_leaf_memory.py) · [Atomic records and complete focal paths](receiver_leaf_memory_results.json)

Run from the repository root with Python assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/receiver_leaf_memory.py ResearchHistory/UQCF-GEM/demos
```
