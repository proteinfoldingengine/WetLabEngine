# Carrier–record capacity audit

The resolved archive obeys a balance obstruction for closed dynamics on the existing pair. The coherent archive has spare quiet dimensions, but preserving its source image imposes a historical-label cost. A supplied clean ancillary qubit realizes directed repair with exact quiet-state and label preservation.

A weaker one-use coherent control succeeds only by changing the quiet source subspace; a second use creates matches with probability one half. Likewise, reapplying the pure-blank control at full strength returns the blank to zero while undoing the carrier repair. Neither construction provides automatic renewal or native initiation.

Read [RESULT.md](RESULT.md) for the answer, [COHERENT_PROOF.md](COHERENT_PROOF.md) and [RESOLVED_PROOF.md](RESOLVED_PROOF.md) for exact scope, and [SOURCE_AUDIT.md](SOURCE_AUDIT.md) for inherited versus supplied operations.

## Reproduce

Tested with Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. From the repository root:

```bash
python -m pip install -r ResearchHistory/UQCF-GEM/research/physical-bridge/record_carrier_capacity_audit/requirements.txt
python ResearchHistory/UQCF-GEM/research/physical-bridge/record_carrier_capacity_audit/replay.py
python ResearchHistory/UQCF-GEM/research/physical-bridge/record_carrier_capacity_audit/verify_exact.py
```

The production script defaults to the sibling genesis_covariant_actualization source directory and rejects a source whose bytes differ from the pinned record_dilation.py blob. Use --source-dir for a separate source checkout and --output to write elsewhere. Both executables reject Python -O.

## Provenance and status

Scientific source: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38.
Prospective contract: 76d6eea3e2a6a0ae7e77bea82f7b576248e4adf5.

Earlier shared-thread findings are explicitly credited in the result and proof files. Both executable runs passed on their first scientific execution. This is local source replay plus independent exact verification and in-session review. Full inherited-stack CI, Gemini review, merge and post-merge closure remain pending. Native initiation is NOT_DERIVED; no physical emission claim is made.
