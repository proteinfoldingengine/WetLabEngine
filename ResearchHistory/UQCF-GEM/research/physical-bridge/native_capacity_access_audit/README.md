# Native capacity and retained-record access audit

Read [RESULT.md](RESULT.md) for the findings and mixed verification status. The exact mathematical verification passes. The unchanged floating source fails full-strength unitarity/covariance gates; those failures are preserved. Native resource production, access and initiation remain NOT_DERIVED.

Scientific source: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38.
Prospective contract: 54c7ba9a2625bd777fab1276873f14114834a2a5.
Publication parent: PR266 at b580e3cdfc9bf75b1481d6b2f8a1a2564df358be.

## Reproduce

Tested with Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. From the repository root:

```bash
python -m pip install -r ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/requirements.txt
python ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/source_inventory_replay.py
python ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/verify_exact.py --output /tmp/genesis_native_capacity_exact_results.json
python ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/replay.py --output /tmp/genesis_native_capacity_replay_results.json --continue-after-numeric-failure
```

The final command is expected to return a nonzero exit in the recorded environment while writing the complete 63-case diagnostic output. Omitting the diagnostic flag stops at the first failed gate. This is intentional preservation of the numerical failure, not a passing source replay.

The commands above preserve the committed snapshots. The targeted contracted pointer checks and saved-matrix diagnosis can be reproduced against those committed snapshots separately:

```bash
python ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/verify_shift_pointer.py
python ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/diagnose_saved_julia.py
```

Use the committed results.json for these saved-snapshot checks. The pointer supplement pins its exact input bytes and rejects a different input identity. The diagnosis records its input SHA256 for comparison with the archived diagnostic; it does not enforce a hard-coded input digest. A newly generated results file may differ in environment or path metadata. The pointer supplement passed all 18 named checks and leaves the original numerical failures unresolved.

The source replay and inventory script default to the sibling pinned source directory in a repository checkout. --source-dir allows an explicit source location for those scripts. The exact verifier imports no source and has no source-directory argument. Both scientific executables reject optimized Python. Exact and numerical outputs have different schemas; the independent review compares canonical identities and measured values rather than counting rows alone.

## Evidence and limits

[CONTRACT.md](CONTRACT.md) freezes the domain before execution. [BUILDER_THEORY.md](BUILDER_THEORY.md) and [RETAINED_COPY_PROOF.md](RETAINED_COPY_PROOF.md) state the conditional mathematics. [NATIVE_SOURCE_FINDINGS.md](NATIVE_SOURCE_FINDINGS.md) bounds the source claim. [EXECUTION_HISTORY.md](EXECUTION_HISTORY.md), raw logs, both outputs and [REVIEW.md](REVIEW.md) preserve execution and review status.

The retained-copy construction assumes an accessible correlated outcome copy which the inspected dephasing helper does not return. The output-sector swap is a supplied operation. Existing builders do not establish either resource availability or native initiation.

No archived source was changed to resolve the numerical failure. The paired-SVD discussion is an untested repair proposal. Full inherited-stack GitHub CI, Actions/Gemini review, merge and post-merge closure remain pending. No CLOSED/CERTIFIED status is claimed.
