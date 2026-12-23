# Batch 43 · Does removing an alternative change the state?

The same update can remove a branch from a record, leave the quantum state unchanged, and leave the minimum number of views needed for full coverage unchanged. A more surprising possibility is that every coverage question detects the same pattern for two mutually exclusive outcomes. The underlying records can still distinguish them.

[Proofs, qualifications and controls](analysis.md) · [Grouped challenge](challenge.md) · [Pinned originals](sources.json) · [Screening receipt](status.json)

**Independent challenge · 22 December 2026.** [Grok](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7974180845) read all ten originals and substantively evaluated 2 result texts, rows 1670, 2925. The other 8 retain coordinator screening. [Review record](GROK_REVIEW.md) · [Source decisions](review-status.json)

## Two October investigations

On October 13, the first investigation distinguished the growing ancestry of a supplied record from the shrinking list of compatible alternatives. A second view has to retain the lost alternatives if the collection is to cover the same tree. On October 15, the follow-up showed that compatible vertex records covering the tree must retain at least one record equal to the whole tree. That forces every minimum child-cover size to remain one. Individual records can still change.

**December recovery.** We qualify how the identity root enters the ancestry and distinguish nesting from forward refinement. We reconstruct precisely what all the labelled coverage answers determine, compare state change with readout change, and test the result across 31 small trees. The new work is separate from the October publications. This is a conditional account of a supplied record. The mechanism by which the receiver gets one remains open.

## Document trail

| Study | Scientific publication | Receipt | Preserved source entries |
| --- | --- | --- | ---: |
| October 13 · Record compatibility | [0a28f285](https://github.com/proteinfoldingengine/WetLabEngine/commit/0a28f2859551b9c3d7de81201b65b926d475f447) | [b498bb1e](https://github.com/proteinfoldingengine/WetLabEngine/commit/b498bb1e4e610cfc68c0b630db75498029c002fe) | 11 |
| October 15 · Compatible history | [9e548d3e](https://github.com/proteinfoldingengine/WetLabEngine/commit/9e548d3e2442120ff8924929d42cb2e492d2a114) | [fca6dc85](https://github.com/proteinfoldingengine/WetLabEngine/commit/fca6dc85ecef559aa3e7b84026ef8c8b79353247) | 10 |

[Lineage checks](lineage.json) bind both source lists to their parents, the original continuation plus each append, and 20 payloads across four manifests. All four commits share one publishing login. The archive describes separate review roles without independently authenticating different reviewers. In row 2921 the final addendum binds the revised report and index. The initial hashes belong to an earlier draft. Rows 2923 and 1668 concern publication integrity. These checks add no scientific runs to October. The ten inventory texts contain no original illustrations.

Run `python3 records43.py > actual.json` and `cmp actual.json records43.json` in this directory with standard Python 3. The [previous review ledger](../batch42/review-status.json) is the baseline for this batch.

### Coordinator cross-check after submission

Run `python3 recount43.py` to compare a second count against the frozen output. It builds the trees by joining disjoint blocks, then counts the answer tables predicted by [the classification](analysis.md) using inclusion-exclusion. The first replay instead builds trees by testing subsets and groups the answers directly. Both counts agree on 4,350 classes from 9,030 compatible covers. Of these classes, 2,776 admit at least two assignments. This [additional script](recount43.py) was written after the grouped challenge was submitted. Its code is outside the independent review.

The optional [selection regression](check_selection43.py) checks the [original v15.11 module](https://github.com/proteinfoldingengine/WetLabEngine/blob/cc689f91a3aa7f0a0b0890fc46de06f9275f395c/ResearchHistory/UQCF-GEM/v15/v15.11/ontology_continuity_audit.py) by digest before importing it. With NumPy installed run `python3 check_selection43.py /path/to/ontology_continuity_audit.py`. All 976 qubit inputs matched the predicted distances and readout changes to absolute tolerance 10⁻¹². The original code rejected both an omitted record and a zero-weight selection. This coordinator regression also follows the frozen submission and has no separate reviewer credit.

## Original records

| Original row | What to check |
| --- | --- |
| [2925 · RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_compatibility_bridge/RESULT.md) | A single refinement preserves an existing full cover exactly when other views retain all excluded leaves, and removing a zero-weight alternative can leave the state unchanged. |
| [2924 · PUBLICATION_RECEIPT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_compatibility_bridge/PUBLICATION_RECEIPT.md) | The receipt binds the revised argument to 0a28f28 and separates acceptance of its provenance from evidence of receiver acquisition. |
| [2923 · PUBLICATION_AUDIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_compatibility_bridge/PUBLICATION_AUDIT.md) | The publication audit verifies eleven source identities, seven changed paths and a 2,325-byte append while preserving the 43,667-byte prior continuation. |
| [2922 · INDEX_APPEND.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_compatibility_bridge/INDEX_APPEND.md) | The continuation distinguishes growth of structural ancestry from contraction of the set of compatible alternatives under a supplied refinement. |
| [2921 · ANALYTICAL_REVIEW_RAW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_compatibility_bridge/ANALYTICAL_REVIEW_RAW.md) | The reviewer’s final addendum binds the revised report and index to their exact hashes and limits the theorem to tree vertices and structural ancestry. |
| [1670 · RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/compatible_history_seed/RESULT.md) | For compatible tree vertices covering the whole tree, some record equals I, so every internal minimum stays one even when a single view loses an alternative. |
| [1669 · PUBLICATION_RECEIPT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/compatible_history_seed/PUBLICATION_RECEIPT.md) | The receipt binds the report and index to 9e548d3 and separates the scientific publication from its five later audit files. |
| [1668 · PUBLICATION_AUDIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/compatible_history_seed/PUBLICATION_AUDIT.md) | The two-stage publication audit matches ten original inputs and seven published files after resolving two interrupted tree reads. |
| [1667 · INDEX_APPEND.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/compatible_history_seed/INDEX_APPEND.md) | The continuation records the all-I seed and explains why the fixed-cover deficit cannot detect every change in a labelled record. |
| [1666 · ANALYTICAL_REVIEW_RAW.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/compatible_history_seed/ANALYTICAL_REVIEW_RAW.md) | The mathematical review verifies the covering-number dichotomy, the common-history restriction and the counterexample using overlapping central sums. |
