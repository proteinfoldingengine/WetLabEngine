# Archive reconciliation Batch 04 — four-child normalization and higher-floor construction boundaries

20 December 2026 MST. Historical source audit, not new native or physical work. 21 full source documents independently blob-matched to the frozen inventory by the coordinator. Cumulative 70 / 3,258 unique unmatched blobs screened, 3,188 remain. Of the 70, 31 primary texts have fresh direct review from Batches 01–03; 39 are coordinator-screened original records with differing historical acceptance. One additional thematic independent review requested, not one call per source.

## Findings for independent review

1. **The four-child join resolves a previously uncontrolled shortcut, not a physical trigger.** [FOUR_CHILD_INTERFACE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/FOUR_CHILD_INTERFACE.md) supplies all six inherited interface clauses on fixed finite ordered trees of arities 2,3,4 by structural induction; exact endpoints normalize through a common endpoint with total excursion at most one. The target-three case derives no label in three roots, sum of root sizes <= 2k, hence complementary capacities >= 2k >= k+1; reconfiguration maintains coverage and exact child interiors during parent-root moves. Old unguarded transport can take exact target 2 to 4 and exact target 3 to 1. These are failed paths, not proof of a nonunit obstruction. [INDEPENDENT_PROOF_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/INDEPENDENT_PROOF_REVIEW.md) independently accepted the analytical proof after canonical encoding clarification (child-major order, 1 precedes 0). [REPORT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/REPORT.md) records 1,150 inherited + 43 new controls and 45 byte-matched files, but its capture-time actual-merge gate had not yet closed. The later historical [NATIVE_ADMISSIBILITY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/NATIVE_ADMISSIBILITY.md) cites completed parent f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8 and independently completed closeout bf172aabe335a8f8ce54ae7f2058dd371f2048a2; those receipt bytes have not been freshly recertified. The proof uses supplied target profile, palette order and legal operations; not an intrinsic launch.

2. **Higher-floor cloning needs a genuine guard.** [HYPEREDGE_CLONE_BOUNDARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/HYPEREDGE_CLONE_BOUNDARY.md) gives roots {u,v,w},{u,a,b},{v,c,d},{w,e,f}, all width three. Equal degrees of u and v and co-occurrence do not suffice: replace {u,a,b} with {u,c,d}; hitting number 3 -> 2. Two disjoint copies give 6 -> 5 -> 4, violating the lower one-unit band of target 6. A prescribed sequence fails, not every path. [CONTRACTION_CLONE_GUARD.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/CONTRACTION_CLONE_GUARD.md) proves the exact slot-compatible contraction guard tau(new)=min(1+f,lambda), where f is the hitting number of roots not containing u and lambda is the hitting number of retained roots contracted by {u,v}; empty contracted edge means infinity. For tau(old)=t>=3, no loss iff lambda>=t, exact iff additionally f=t-1 or lambda=t. Positive specimen {u,v,a},{u,v,b},{u,v,c},{u,d,e},{v,f,g},{a,b,c}, replace fourth by {u,f,g}; f=2, lambda=4, tau(old)=tau(new)=3 without a pair root. [INDEPENDENT_HYPEREDGE_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_HYPEREDGE_REVIEW.md) and [INDEPENDENT_CONTRACTION_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_CONTRACTION_REVIEW.md) document historical analytical acceptance. Guard establishes permissible paths under supplied moves, not compulsory activation.

3. **Module capacity counterexample and endpoint boundary.** [MODULE_CAPACITY_OBSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/MODULE_CAPACITY_OBSTRUCTION.md): cyclic parts A,B,C with intrapart triples and two labels in one part plus one in its cyclic successor. Every four-set has a root, one from each part is independent; alpha=3, tau=k-3. For equal a>=2, r=a(a-1)(2a-1) slots; required exact complete-module state needs choose(3a-1,3) distinct triple slots, greater by (a-1)^2(5a-2)/2. The unequal (3,2,2) example has 7 labels, 12 roots, tau=4; complete-module needs 20 slots. Positive slack does not suffice. [EXACT_ENDPOINT_CAPACITY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/EXACT_ENDPOINT_CAPACITY.md) supplies stronger exact endpoint redundancy and capacities, saturated constructive regime, but no unrestricted iteration on merely lower-guard states; [INDEPENDENT_MODULE_CAPACITY_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_MODULE_CAPACITY_REVIEW.md) and [INDEPENDENT_CAPACITY_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_CAPACITY_REVIEW.md) document historical review. This rules out the chosen normal form, not native connectivity. [NATIVE_ADMISSIBILITY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/NATIVE_ADMISSIBILITY.md) cautions an abstract width-floor graph is sufficient, not necessarily necessary for native repairs; child excursion could temporarily undercut exact width. [README.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/README.md) reports bounded M1–M9 certification (83 controls, 1,193 inherited checks, 77 matched files) and explicitly leaves universal higher-floor connectivity OPEN; original run archives/receipts not reexecuted here.

## Bounded coordinator archival arithmetic

Recomputed finite hitting numbers directly from the recorded examples (not a new formal scientific campaign):
```json
{
  "oldShortcuts": [
    [
      2,
      4
    ],
    [
      3,
      1
    ]
  ],
  "failedClone": [
    3,
    2,
    2,
    2
  ],
  "guardedClone": [
    3,
    2,
    4,
    3
  ],
  "twoCopies": [
    6,
    5,
    4
  ],
  "cyclic": [
    {
      "sizes": [
        2,
        2,
        2
      ],
      "roots": 6,
      "tau": 3,
      "neededModule": 10
    },
    {
      "sizes": [
        3,
        2,
        2
      ],
      "roots": 12,
      "tau": 4,
      "neededModule": 20
    },
    {
      "sizes": [
        3,
        3,
        3
      ],
      "roots": 30,
      "tau": 6,
      "neededModule": 56
    }
  ]
}
```
Each clone row is [old tau, f, lambda, new tau]. Cyclic roots are generated by the exact inclusion rule and exhaustive finite cover counting. No original full campaign or large tree search rerun. These checks are diagnostics, not proofs of the universal statements; independent reviewer should read primary sources and check symbolic arguments, as well as adversarially distinguish source claim, scope and failed shortcut.

## Frozen source crosswalk

All 21 full records read; source statuses are historical, independent acceptance applies only where recorded, not all transitive artifacts. Source blob and original frozen path preserved. Other retrieved but not fully screened records excluded.

| Index (0-based) | Source | Blob SHA | Routing |
|---:|---|---|---:|
| 3679 | [v16.53-four-child-boundary/SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/SCOPE.md) | `8fbb0156d2996d8c3e31f6d9a060754e7d19c433` | 1 |
| 3677 | [v16.53-four-child-boundary/README.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/README.md) | `1c71d8dbf680fcffaa9973516d88b1d52094c262` | 3 |
| 3678 | [v16.53-four-child-boundary/REPORT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/REPORT.md) | `6c3c066d54ec87d32648e59734baea377457913d` | 3 |
| 3673 | [v16.53-four-child-boundary/INDEPENDENT_PROOF_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/INDEPENDENT_PROOF_REVIEW.md) | `ed790f441e5318f938f33c0a5424bba3f82ed727` | 4 |
| 3680 | [v16.53-four-child-boundary/SOURCE_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/SOURCE_REVIEW.md) | `1f9f7a7772b8217e5af059a2fd11c38b1df4bca9` | 4 |
| 3672 | [v16.53-four-child-boundary/FOUR_CHILD_INTERFACE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/FOUR_CHILD_INTERFACE.md) | `7d903c609a94bdee960bc6c90c4a458f077ffcb9` | 6 |
| 3674 | [v16.53-four-child-boundary/NATIVE_ADMISSIBILITY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/NATIVE_ADMISSIBILITY.md) | `ebc315f7f2f6423fe9f6861cc3b8a0cfcf8420f2` | 6 |
| 3675 | [v16.53-four-child-boundary/NEXT_VALIDATION_GATE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/NEXT_VALIDATION_GATE.md) | `83c385f576e43bbd5427249dc63ef9cb26a3f198` | 6 |
| 3676 | [v16.53-four-child-boundary/PROGRESS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/PROGRESS.md) | `5fd54381e4783551bca066f4208618fea41ab62e` | 6 |
| 3693 | [v16.54-parent-support-connectivity/HYPEREDGE_CLONE_BOUNDARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/HYPEREDGE_CLONE_BOUNDARY.md) | `ac6d6a4dd96c2effda4d12dd9a141c1402c9e2c9` | 1 |
| 3714 | [v16.54-parent-support-connectivity/MODULE_CAPACITY_OBSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/MODULE_CAPACITY_OBSTRUCTION.md) | `f1a9961c5f9f3f86b63d110ceaf9575067f7ff53` | 1 |
| 3721 | [v16.54-parent-support-connectivity/README.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/README.md) | `ed0fe76a658e77d626c88dd364d7ed4aff430007` | 3 |
| 3696 | [v16.54-parent-support-connectivity/INDEPENDENT_CAPACITY_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_CAPACITY_REVIEW.md) | `e3172bafe3b436146f99264b6b47509c9d79f71d` | 4 |
| 3697 | [v16.54-parent-support-connectivity/INDEPENDENT_CONTRACTION_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_CONTRACTION_REVIEW.md) | `aa9eea92b30357b40e236f7e82b761b3b582de6e` | 4 |
| 3702 | [v16.54-parent-support-connectivity/INDEPENDENT_HYPEREDGE_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_HYPEREDGE_REVIEW.md) | `1b286ea6269778608804197e3ad321b46f406b99` | 4 |
| 3704 | [v16.54-parent-support-connectivity/INDEPENDENT_MODULE_CAPACITY_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_MODULE_CAPACITY_REVIEW.md) | `fb887285d4d2e947a1cd7274e0b7c0ecc37997cd` | 4 |
| 3709 | [v16.54-parent-support-connectivity/INDEPENDENT_PROTECTED_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_PROTECTED_REVIEW.md) | `768ba0ebeb9af32ceb6dc00047644dc24c77d660` | 4 |
| 3710 | [v16.54-parent-support-connectivity/INDEPENDENT_RELOCATION_REVIEW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/INDEPENDENT_RELOCATION_REVIEW.md) | `db8d3cac615f0b164986f6b0d2ab3fad7d1cf250` | 4 |
| 3684 | [v16.54-parent-support-connectivity/CONTRACTION_CLONE_GUARD.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/CONTRACTION_CLONE_GUARD.md) | `36ac104ee30bb2a6be8091209b66c8e8efcb7b62` | 6 |
| 3686 | [v16.54-parent-support-connectivity/EXACT_ENDPOINT_CAPACITY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/EXACT_ENDPOINT_CAPACITY.md) | `37bca96a3d07f037094b85a8c3b22b04c7803dc5` | 6 |
| 3715 | [v16.54-parent-support-connectivity/NATIVE_ADMISSIBILITY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/NATIVE_ADMISSIBILITY.md) | `3e3ea504234cb089748ede67de9001e9da5fa702` | 6 |

## Disposition

Pending fresh grouped review. Historical boundary evidence only. No changes to adopted R28, reference register, breakthrough flag, pillar 3 OPEN or physical/native bridge NOT_DERIVED. Preserve original files and any archived visuals; none modified. Do not equate failed algorithm, abstract disconnectedness, actual impossibility, or initiation.
