# Retained relation and writer-selection boundary

The coherent PR264 state already determines a polar pairing between record and active sectors. Together with the individually specified inherited event tuple, it generates the full matrix algebra. Removing cross-sector coherence restores a symmetry that blocks deterministic covariant selection of a cross-sector unitary from those data, even though the supplied PR264 writer can still consume the internal record.

This separates information sufficient to influence an existing interaction from information and rules sufficient to select and launch it. Algebraic generation does not implement a density-matrix-dependent control operation.

## Evidence

- [RESULT.md](RESULT.md): complete result, six-state comparison, controls, parsimony and scope.
- [THEOREM.md](THEOREM.md): stabilizer, relative-phase, cyclic-relation and one-response arguments.
- [SOURCE_AUDIT.md](SOURCE_AUDIT.md): exact inherited call paths and supplied inputs.
- [CONTRACT.md](CONTRACT.md): analytical predictions and frozen campaign, committed before execution.
- [replay.py](replay.py), [results.json](results.json), [execution.log](execution.log): pinned-source execution, complete basis evidence and all 48 conjugations.
- [verify_exact.py](verify_exact.py), [exact_results.json](exact_results.json), [exact_execution.log](exact_execution.log): separate exact reconstruction.
- [REVIEW.md](REVIEW.md): independent in-session review.
- [RELATED_WORK.md](RELATED_WORK.md): existing results and primary literature.
- [ARTIFACTS.json](ARTIFACTS.json): final file identities.

## Reproduce

```bash
python -m pip install -r ResearchHistory/UQCF-GEM/research/physical-bridge/retained_relation_writer_boundary/requirements.txt
python ResearchHistory/UQCF-GEM/research/physical-bridge/retained_relation_writer_boundary/replay.py
python ResearchHistory/UQCF-GEM/research/physical-bridge/retained_relation_writer_boundary/verify_exact.py
```

Source parent: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. Contract commit: 113c46cbbcebfb1c08e29708586948f1cf8dbf22. Publication parent: ff8de84bef04e4ef7e2071b0884cfe6ed8089a35.

Native bridge NOT_DERIVED; physical result not claimed. This is not external peer review, full inherited-stack CI, merge, or post-merge stage closure.
