# Counterexample queue · What survives scrutiny?

The [Batch 86 queue](../batch86/queues.json) contains 174 distinct documents tagged by counterexample or refutation language. Each was already screened. The [context audit](audit.py) rechecked every length and Git identifier against the [inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/ba9763c1c3dc4e07335fdebb3196ddf7ed29cd32/docs/research-documents.json). It found 260 matching lines.

- 28 documents have action-related language within one line of a match. These include false positives. [1948](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/IDENTITY.md) uses identity in the title of a Gram-volume study.
- 54 more match possible review boilerplate around every occurrence. An empty list of counterexamples is not a counterexample.
- 92 other records remain available for targeted follow-up. A missing keyword never rules out a useful result.

Run python3 audit.py CACHE research-documents.json with the [source cache](../batch85/SCREENING.md). [Rows](contexts.json) contain inventory index, blob, queue, matching lines, nearby action hits and possible boilerplate hits. Lines start at one. Classifications serve discovery only. The following source comparisons were selected for their bearing on whether a response must happen, including records the action filter missed.

| Source | What it allows | What remains supplied |
| --- | --- | --- |
| [1526](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/adaptive_dependency_screen/INDEX_APPEND.md) | An adaptive event can ignore an earlier control bit at zero coupling despite the same readiness graph. | Coupling strength |
| [1662](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/common_response_reentry/INDEX_APPEND.md) | Different proper actions can yield a common readable consequence in the witness family. | A proper action and access |
| [1686](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/constructions/pruning_occurrence/CONSTRUCTION.md) | An append changes an aggregate but adding a known amount is injective. Reversed deliveries can erase order in a totals-only record. | The append, transport and choice of retained record. Read section 14 before the opening claims. |
| [2637](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_record_followup/roc1_coupling_origin/AUTHOR_ADJUDICATION.md) | A constant response of one satisfies scalar composition. | Strict attenuation |
| [3173](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/view_local_pruning/REVIEWED_DRAFT.md) | Identity and a smaller output can both be safe and idempotent. | A reason to choose |
| [2584](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_information_boundary/REVIEWED_DRAFT.md) | A certified descendant can establish that a terminal entry is removable. | A reason to remove it |

The [new proof](README.md) isolates the exact overlap premise in one restricted class. It does not infer that premise from the archive or turn an output condition into an event. No blanket recertification follows.