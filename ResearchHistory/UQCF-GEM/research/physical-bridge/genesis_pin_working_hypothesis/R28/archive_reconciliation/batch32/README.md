# Batch 32 · How many roots must change together?

One edit touches one root. Yet an arbitrarily large number of roots may have to be between their old and new supports in the same state. The October A5 proof established the growing lower bound. We now obtain [two exact minima for the same family](PARTICIPATION.md).

| Array size | Slots including the duplicate | Best peak with temporary edits | Best peak with destination edits only | Peak of the original transpose method |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 7 | 3 | 4 | 7 |
| 7 | 8 | 4 | 5 | 8 |
| 8 | 9 | 5 | 6 | 9 |
| 12 | 13 | 9 | 10 | 13 |
| m ≥ 6 | m+1 | m−3 | m−2 | m+1 |

The table counts roots away from both of their own endpoint supports. It measures neither simultaneous operations nor changes in the minimum cover size. Every construction keeps that cover size at m−1 or m. In the six-row example the temporary route uses 118 edits and the two directed constructions each use the minimum 70. We make no claim that 118 is the shortest route at the lower peak.

## What the earlier methods could do

A guard is a group of roots that by itself requires at least q−1 labels to hit it. Each support has a positive minimum size. The archived studies work with a fixed finite palette and labelled slots. The three replays here are new finite checks. For directions that prove only a lower bound, inherited upper-excursion removal retains its original conditions and need not preserve edit order.

- **A1 · row 884.** When two qualifying guards share only one slot, every small set hitting their exclusive roots must miss both versions of the shared slot. Their union is safe. In 3,600 small endpoint pairs, 1,272 needed the shared slot because the exclusive roots alone fell short.
- **A2 · 1006.** For each small cover of the fixed roots without a permanent witness, one new missing root must be completed before the last old one is changed. Acyclic choices of these precedence constraints characterize the one-pass order. With four singleton slots on five labels, 1,536 of 1,920 fixed preparations passed the full-union test. A sequential order rescued 360 more. The remaining 24 failures concern this preparation and method only.
- **A3 · 882.** Removing the proposed buffer from the fixed constraints can expose additional small covers. In row 883 at floor three, the old buffer exposed nine of 18 obligations. Checking only those nine admits a bad replacement. Among 4,017 eligible supports, 3,934 permit no order, 82 permit one, and one permits both. Each successful order with that final choice restores all slots in 36 edits.
- **A4 · 881.** With a chosen buffer and order, at each active union exclude every label belonging to any small hitting set of the other roots. There must remain enough labels for the buffer floor. The pool can change between stages because two safe supports at the boundary can be joined through their union.
- **A5 · 1009.** The lower bound m−3 disproves a universal method using any fixed number of temporary roots and one active root. The explicit row-to-column path still exists. [Exact peak comparison and proofs](PARTICIPATION.md).
- **A6 · 1007.** Fix the backgrounds and the slots containing at least one of two labels. Split hitting sets by whether they use neither, the first, the second, or both labels. Their four minima give the exact cover size. Saturating both labels gives a one-unit route between exact endpoints in this class. Our replay checks 50,625 four-root tuples on four labels. The three-label saturation in row 1008 can fall from three to one while a different repair stays at two or three. The later A7/A8 results limit chaining of completed exchanges.

### A changing buffer can rescue an order

Take five disjoint blocks of size h, labelled 0 to 4. Initially each slot holds its own block. The final list is (3,4,0,1,2). Reserve slot 0 and process slots 1 to 4 in order. The four safe pools, in block notation, are {0,1}, {1}, {2}, {2,3}. Indeed the minimum hitting triples at those unions use respectively 234, 43 with 2 or 0, 40 with 3 or 1, and 401. Each label of each listed block can occur. Excluding those choices gives the stated pools.

Their intersection is empty. After the second replacement, the other slots are (4,0,3,4). Change the buffer from block 1 to 2 through their union while the cover size is four. The full construction uses 14h edits. At h = 1 and h = 3 we checked all 24 orders. Eighteen permit a fixed support, two require changing it and four fail both tests. This is a strict advantage for the specified order. It gives no prescription for choosing an order.

## Reading the historical record

At stranded state D the first native escape must revisit **one of** two completed slots (689, 999 lines 94–98). Row 1001 line 83 overstates the result if read as requiring both. Its A9 shorthand also means inactive transversal **at least** q−2 (879). Rows 681/995/998 extend through X61. X34 derives an eligible order under a counting bound, X36 interleaves changes where every whole-root order fails, and X61 needs an actual cover at each hybrid boundary and common or ordered pair witnesses. The later X62–X64 records already appear in Batch 21. No universal directed schedule follows. X15 and X20 separately cover unrestricted root repair at target four for uniform original floor three and uniform original floor four. Lifting retains the child-interface assumptions. X47’s early passage in each of 681/995/998 contains five backspace characters. The readable proof is at 4372e9fc, blob 29d5a612. The earlier X18 degree correction, X44 schedule restriction, X49 copy qualification and X55 labelling order still apply.

## Historical v16.55 disposition

Rows 999, 1001 and 1010 reflect the earlier proposal. Row 994 accepted the corrected design only after R4 fixed original slot 7 at floor five despite size four, with every other floor three. Row 991 rejected stale machine status. Row 992 accepted a corrected partial 3,293/3,763 report only. Row 993 records the later report-only acceptance after another stale-field correction. Rows 681 and 998 (lines 539–549 of 998) give the terminal 4 October 2026 record. The original timeout remained incomplete, recovery was separate and actual-merge replay 37211847122 at 3183c298 passed 31 jobs with 32 matching scientific files.

The archive reports **bounded R1–R5 certification**. Row 1010 specifies the design. The [completed run report](https://github.com/proteinfoldingengine/WetLabEngine/blob/61c860e7eb5c0df3c3a4e7418112adfdeeb34656/ResearchHistory/UQCF-GEM/demos/v16.55-renewable-guard-repair/CLOSEOUT.md) lists 604 + 560 + 2,592 + 4 + 3 = 3,763 identities for R1 through R5 respectively. Row 993 gives 1,601 paths, 1,728 nonexact inputs, 433 unmet sufficient bounds and one invalid floor. These totals reconcile without rerunning the campaign. Refusals establish no disconnection. The record discloses zero common-degree greedy transfers, no strict-slack X15S coverage and 4,110 protected vacancy levelings. R5 specifies child-star clearance with reached interiors. Arbitrary nested destinations, general mixed floors, higher targets, universal directed scheduling, speedup and any physical inference remain outside the certificate.

[Corrected X47 source](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X47_REDUNDANCY_ORBIT_OBSTRUCTION_CORRECTED.md) · [X47 erratum](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X47_SOURCE_INTEGRITY_ERRATUM_CLOSEOUT.md) · [A9 condition](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A9_DEFECT_BOUNDARY_RENEWAL.md) · [X1 first move](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_SAFE_PREFIX_NONEXTENSION.md).

We checked the [v16.55 closeout](https://github.com/proteinfoldingengine/WetLabEngine/blob/61c860e7eb5c0df3c3a4e7418112adfdeeb34656/ResearchHistory/UQCF-GEM/demos/v16.55-renewable-guard-repair/CLOSEOUT.md) and the [terminal review](https://github.com/proteinfoldingengine/WetLabEngine/blob/61c860e7eb5c0df3c3a4e7418112adfdeeb34656/ResearchHistory/UQCF-GEM/demos/v16.55-renewable-guard-repair/INDEPENDENT_V16_55_WHOLE_REVIEW.md) against the summaries. The [actual merge run](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/37211847122) lists 31 successful jobs. The 2,162 non-path outcomes preserve their separate reasons. This historical status check does not recertify the original computation.

## Independent challenge

[Grok’s versioned verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7938317418) conditionally supports the six original claims and both new minima. The reviewer reconstructed the two paths for every size from 6 to 12, repeated the three checkers twice on Python 3.13.5 and matched the Python 3.12 outputs. Permitting a corner at the handover reduced the minimum cover to m−2 in tests at 6 and 7. The lower bounds for general m follow from the proofs. The review distinguished 25 supporting records from the six proofs read in full. We corrected the source for the five historical totals above. No counts or mathematics changed.

[Verbatim review](GROK_REVIEW_RAW.md) · [Six review updates](review-status.json) · [Batch 31 follow-up on allowed assignments](../batch31/REVIEW_NOTES.md).

## Reproduction and source accounting

Python 3.12 with assertions enabled, twice with hash seeds 11 and 37. Compare each stdout stream with its adjacent JSON file. These tests do not depend on the original computation or any third-party package.

```sh
set -e
for test in buffer32 roles32 spokes32
do
  for seed in 11 37
  do
    PYTHONHASHSEED="$seed" python3 "$test.py" > "$test.actual"
    cmp "$test.actual" "$test.json"
  done
done
```

[Guards and buffers](buffer32.py) · [output](buffer32.json) · [Orders, distributed roles and transpose](roles32.py) · [output](roles32.json) · [Two optimal constructions](spokes32.py) · [output](spokes32.json).

All 31 records match the [inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/88766aef59e9d0017e3d2e663a4b9c2f0653b0ef/docs/research-documents.json) by Git identity and bytes. Ten source, example and closeout SHA-256 values agree with the six October analytical receipts in rows 985–990. The five chronological records (681, 995, 998, 999 and 1001) overlap. Repeated descriptions add no independent verification. Earlier proposal and partial reporting states are preserved.

The folder contains 339 distinct records. Three closeouts (847, 850, 853) already have path links to the claim ledger. The other 336 now all have screening dispositions. A link is not a scientific verdict. [Batch 31 direct reviews](../batch31/review-status.json) and [31 new screenings](status.json) bring the archive to 685 of 3,258 distinct texts at submission, including 204 directly reviewed and 481 coordinator-screened, with 2,573 remaining. [Hypothesis trace](../RECURRING_PATTERNS.md).

| Row | Frozen source | Role | Bytes | Git blob |
| --- | --- | --- | ---: | --- |
| 681 | [A11_PROGRESS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_PROGRESS.md) | Context | 179,301 | `17002ee77c726174ecb83acc9b60ba17404a3809` |
| 881 | [ADAPTIVE_BUFFER_RENEWAL](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/ADAPTIVE_BUFFER_RENEWAL.md) | Proof | 7,941 | `ab9b33dbd3a68bcb0487616436a77e132163a6a8` |
| 882 | [CYCLE_BUFFER](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/CYCLE_BUFFER.md) | Proof | 8,064 | `d5d6abb7e3be4324dbce97be9e870be1d72a511b` |
| 883 | [CYCLE_BUFFER_EXAMPLE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/CYCLE_BUFFER_EXAMPLE.md) | Example | 4,068 | `ad69f787cd6f355a7e4d09a32d96614a63bfaf51` |
| 884 | [GUARD_HANDOVER](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/GUARD_HANDOVER.md) | Proof | 7,457 | `806bb76a50c8b5e7e7234f71296b3968ec53ac86` |
| 985 | [INDEPENDENT_BUFFER_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_BUFFER_REVIEW.md) | Review | 2,158 | `4fb51b3e73ed72e477e4c7f9bb3d2f971c391bfe` |
| 986 | [INDEPENDENT_PARTICIPATION_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_PARTICIPATION_REVIEW.md) | Review | 2,370 | `3262d25afcea4860e8f4865d585e54a6605da7c7` |
| 987 | [INDEPENDENT_RENEWAL_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_RENEWAL_REVIEW.md) | Review | 2,768 | `0815907e538c452d849c5b0813842e10c8cb8d4c` |
| 988 | [INDEPENDENT_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_REVIEW.md) | Review | 2,114 | `3ce6be3193d26c05f20c289707e0140883acc495` |
| 989 | [INDEPENDENT_SEQUENTIAL_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_SEQUENTIAL_REVIEW.md) | Review | 1,935 | `ba41726e1ade201fe3723b874c430a89b091135c` |
| 990 | [INDEPENDENT_TWO_LABEL_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_TWO_LABEL_REVIEW.md) | Review | 1,995 | `1f3effd1ae58be7873c3c0f1f0ce2991717e6902` |
| 991 | [INDEPENDENT_V1655_ANALYTICAL_RECONCILIATION_18B7_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_V1655_ANALYTICAL_RECONCILIATION_18B7_REVIEW.md) | Review | 2,619 | `d12a02cedf210fb2394beec600b39023d150f2aa` |
| 992 | [INDEPENDENT_V1655_ANALYTICAL_RECONCILIATION_2EC3_ACCEPTANCE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_V1655_ANALYTICAL_RECONCILIATION_2EC3_ACCEPTANCE.md) | Review | 2,233 | `c264545ff1a6f3bcac3bf3220f59f644fa8eba31` |
| 993 | [INDEPENDENT_V1655_FINAL_REPORTING_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_V1655_FINAL_REPORTING_REVIEW.md) | Review | 6,551 | `0bebb1b99caf31a14082dec9c3f87825eb0a8015` |
| 994 | [INDEPENDENT_V16_55_PROSPECTIVE_REVIEW](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/INDEPENDENT_V16_55_PROSPECTIVE_REVIEW.md) | Review | 3,031 | `dec6c45d9b4a5cd83f1c10a5397ce00b8aa7d901` |
| 995 | [KNOWN_RESULTS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/KNOWN_RESULTS.md) | Context | 181,564 | `59d2abba7f9ebd0389e044a612d87598b20450c8` |
| 996 | [METHOD_COMPLETENESS_DECISION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/METHOD_COMPLETENESS_DECISION.md) | Context | 2,213 | `9fef91b043adc787b42d18f6c441d58f5de549af` |
| 997 | [METHOD_LIMITS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/METHOD_LIMITS.md) | Context | 1,858 | `109f30234f4183ce9c5a2b97eb3482f7ead6d26a` |
| 998 | [NEXT_OBLIGATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/NEXT_OBLIGATION.md) | Context | 99,111 | `c63fd6fcd6434e2300b49577e62788c252a689a6` |
| 999 | [PHASE_TRACKER](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/PHASE_TRACKER.md) | Context | 84,393 | `0f5704b1352cff29904ebdaf7c743b82c9368c2c` |
| 1000 | [PROOF_OBLIGATIONS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/PROOF_OBLIGATIONS.md) | Context | 1,737 | `4e51ce64f50f53a0d05e893e5efa050d8583ac28` |
| 1001 | [README](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/README.md) | Context | 90,112 | `c080063aed09d3e8d33df434bf9e84909ec34985` |
| 1002 | [RENEWAL_SCOPE_CLOSEOUT](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/RENEWAL_SCOPE_CLOSEOUT.md) | Context | 3,434 | `e2bf5a375e3646afc80ecb605dce2e3a3550a404` |
| 1003 | [RESEARCH_BRIEF](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/RESEARCH_BRIEF.md) | Context | 4,619 | `fc2ef322f8c53afabbd3eb57b228b39200f1dcc1` |
| 1004 | [SCOPE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/SCOPE.md) | Context | 1,839 | `c9a0e7a1121f5b76e043ac71094ff8a3d4d2138c` |
| 1005 | [SEQUENTIAL_EXAMPLES](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/SEQUENTIAL_EXAMPLES.md) | Example | 3,490 | `309cf3706846e58e14a1e020e68697d04b4c75af` |
| 1006 | [SEQUENTIAL_HANDOVER](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/SEQUENTIAL_HANDOVER.md) | Proof | 7,683 | `b754237cf56ab4592eec82c81ebf00817f85ab43` |
| 1007 | [TWO_LABEL_DISTRIBUTED_EXCHANGE](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/TWO_LABEL_DISTRIBUTED_EXCHANGE.md) | Proof | 6,492 | `a9ac456fb12e590cc55b8103fd494fce7e4cf234` |
| 1008 | [TWO_LABEL_EXAMPLES_AND_LIMITS](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/TWO_LABEL_EXAMPLES_AND_LIMITS.md) | Example | 4,614 | `1748942f5ad24c6978f416e6f5796606bda1e1bd` |
| 1009 | [UNBOUNDED_REPAIR_PARTICIPATION](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/UNBOUNDED_REPAIR_PARTICIPATION.md) | Proof | 7,828 | `bdab80fa21cf830f5ee012f616d075489ef93e57` |
| 1010 | [V16_55_PROSPECTIVE_EXECUTION_PROTOCOL](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/V16_55_PROSPECTIVE_EXECUTION_PROTOCOL.md) | Design | 20,294 | `e4627a37ff551249ec2d14169207784677f39dd1` |
