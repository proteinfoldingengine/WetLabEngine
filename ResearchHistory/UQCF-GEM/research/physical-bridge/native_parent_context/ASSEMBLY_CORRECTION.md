# Prospective source-copy packaging correction

The first scope commit, `4db95e866eec15ccafc972b66650edca16e878ab`, contained 60 source lookup records. Four records used earlier workdir-relative aliases. One of those originals was also listed under its canonical packet path; the other three were distinct original files. These aliases are transport metadata, not additional scientific objects.

Before any selected scientific module was imported or executed, this correction derives every packet path from its immutable original repository path and removes the one identical duplicate. The resulting inventory contains 59 unique original paths, with exactly the same original source bytes and original commit. The scientific SCOPE.md is unchanged. Both prospective commits remain available; no scope is retrospectively claimed. Runtime integrity rejects traversal paths and never follows the old workdir aliases. Stray copies created by initial assembly outside the intended packet were removed.

Alias normalization record:

```json
[
  {
    "canonical": "source/v16.26-consistency-increment-law/engine.py",
    "git_blob": "c10ac57f988a439144e21898bd2b33ece0838a9b",
    "old": "../../native_handoff_source_screen_packet/ResearchHistory/UQCF-GEM/research/physical-bridge/native_handoff_source_screen/source/v16.26-consistency-increment-law/engine.py"
  },
  {
    "canonical": "source/v16.53-four-child-boundary/cover.py",
    "git_blob": "7680cbacb22eac984f5377ad0b679e95b4632785",
    "old": "../../native_handoff_source_screen_packet/ResearchHistory/UQCF-GEM/research/physical-bridge/native_handoff_source_screen/source/v16.53-four-child-boundary/cover.py"
  },
  {
    "canonical": "source/v16.53-four-child-boundary/feasibility.py",
    "git_blob": "9e995e21c9a477034a2fd4be615e28a2551b0bf9",
    "old": "../../native_handoff_source_screen_packet/ResearchHistory/UQCF-GEM/research/physical-bridge/native_handoff_source_screen/source/v16.53-four-child-boundary/feasibility.py"
  },
  {
    "canonical": "source/v16.53-four-child-boundary/producer.py",
    "git_blob": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "old": "../../native_handoff_source_screen_packet/ResearchHistory/UQCF-GEM/research/physical-bridge/native_handoff_source_screen/source/v16.53-four-child-boundary/producer.py"
  }
]
```
