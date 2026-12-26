# Batch 44 · Can one reader tell the two phases apart?

**Yes, under a specified operation.** In the original five-label writer, a fixed coherent test starts at equal probabilities for two inputs. An archived correction changes them to 9/16 and 1/16 while preserving every outcome probability. Another correction keeps that test blind. A physical phase flip swaps its answers without changing even the individual branch operations. The full coherent tag was already informative before correction.

[Argument and limits](analysis.md) · [Scope and disclosure](scope.md) · [Grouped challenge](challenge.md) · [Original identities](sources.json) · [Screening decisions](status.json)

**Independent challenge · 22 December 2026.** [Grok’s review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7975589649) supports specific claims in 6 texts, rows 1379, 1898, 1899, 1900, 2639, 3119. The remaining 4 retain coordinator screening. [Review record](GROK_REVIEW.md) · [Source decisions](review-status.json)

## From software records to receiver access

The V1172 package illustrated an evolving field and a chain of events. The October investigations separated the entries written in advance from values actually computed by the engine. October 20 supplied a criterion for one reader that works across different event actions. In December the stopped receiver provided a concrete writer on which to ask that question.

We preserve the original [animation code](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%206/v1172_full_stack_package/v1172_6d_gpu_full_stack_genesis_provenance_engine.py#L470-L532) as an illustration. Its event highlights depend on the frame index. No original figure is embedded in the ten source texts. The three-use comparison is a new reconstruction.

The [October 17 manifest](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/inherited_event_record_reconciliation/SOURCE_MANIFEST.json) matched all 13 baseline blobs plus one concurrent revision. Both sources in the [October 19 packet](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_record_writer_trace/SOURCE_PACKET.json) matched the recorded bytes, Git identities and SHA-256 digests. V1172 also matches the original archive at be1ab286. These checks establish source identity. The new tests address the writer interface, without rerunning the full GPU study or recertifying the other historical programs.

## Reproduction

Use Python 3.12 with NumPy, assertions enabled, and a local copy of [physical-bridge at 7c65bf4a](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge). Point BRIDGE at that directory. Run the following from this batch directory.

```bash
export OPENBLAS_NUM_THREADS=1
python -B check_stock44.py "$BRIDGE"
python -B check_tag44.py "$BRIDGE"
python -B compression44.py
python -B tags44.py
python -B controls44.py "$BRIDGE"
python -B cert44.py "$BRIDGE/native_record_writer_trace/SOURCE_PACKET.json"
```

The [source list](manifest.json) binds 15 Python files. The [replay receipt](replay.json) records two byte-identical passes against the four archival outputs, with 534, 265, 10 and 867 reported checks per pass. The [single-call test](tag44.json), [three-use reconstruction](tags44.json) and [additional controls](controls44.json) are separate. The last command also needs PyTorch, pandas, Matplotlib and tqdm. Its [numerical output](cert44.json) is CPU-specific. The first commit [ccf35270](https://github.com/proteinfoldingengine/WetLabEngine/commit/ccf35270f1beb1f4908ce5350e327b8734d780db) distinguishes exploratory observations from the subsequent tests. No numbered milestone or adoption is requested.

## Original records

| Original | What it contributes |
| --- | --- |
| [86 · README_V1172.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%206/v1172_full_stack_package/README_V1172.md) | The package guide identifies the combined pruning and provenance model and its two output modes. |
| [87 · V1172_FULL_STACK_UPGRADE_REPORT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%206/v1172_full_stack_package/V1172_FULL_STACK_UPGRADE_REPORT.md) | The upgrade report states full-run acceptance criteria. Its animation description needs the source-level qualification above. |
| [1379 · COUPLED_C3_V1172_LEDGER_PAYLOAD_C2.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/COUPLED_C3_V1172_LEDGER_PAYLOAD_C2.md) | The fixed ledger payload alone cannot decode an unsupplied change of named root assignment. |
| [2154 · RECONCILIATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/inherited_event_record_reconciliation/RECONCILIATION.md) | The reconciliation separates a conditional grade transfer from the source, operation and record access needed to realize it. |
| [2639 · ASSESSMENT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_record_writer_trace/ASSESSMENT.md) | The source trace locates the actual writer in runtime telemetry and certification. It distinguishes field inputs from caller labels. |
| [1898 · CONSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_record_acquisition/CONSTRUCTION.md) | The convex separation test identifies when one initially matched pair and one fixed reader have a common signed response across the action family. |
| [3120 · SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/stopped_record_correction/SCOPE.md) | The prospective plan separates tests specified before the original replay from later additions and asks who invokes the correction. |
| [3119 · README.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/stopped_record_correction/README.md) | A supplied two-label correction preserves all five outcome effects. Protecting only the opening law leaves a counterexample to forced reset. |
| [1900 · SCOPE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_record_continuation/SCOPE.md) | The fixed-processor scope requires one stationary vacuum and the same finite cell on every use, with no external program memory. |
| [1899 · README.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_record_continuation/README.md) | For the unsettled input and three allowed anchored slots, three consecutive exact uses are attainable. The fourth coherent anchored weight is one half. |
