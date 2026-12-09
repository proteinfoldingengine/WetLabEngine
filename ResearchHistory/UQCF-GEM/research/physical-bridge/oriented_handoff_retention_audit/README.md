# Common-transport handoff retention audit

For maximally mixed input, the archived handoff's complete coherent state depends only on T=MM†. It cannot recover the tested earlier-event relationship. This is a scoped audit, not a derived Genesis interaction.

- [Result and proof](RESULT.md)
- [Source audit](source_audit.md)
- [Independent local review](REVIEW.md)
- [Prospective replication contract](PREREGISTRATION.md)
- [Replay code](audit.py) and [numerical results](results.json)
- [Exact verifier](verify_exact.py) and [exact results](exact_results.json)
- [Execution log](execution.log) and [artifact identities](ARTIFACTS.json)

Parent: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, PR #225. Install requirements.txt, then run from this directory:

```bash
python audit.py --output replay_results.json
python verify_exact.py
python reviewer_math/review_handoff.py --source-dir ../genesis_covariant_actualization --output reviewer_math/replayed_review.json
```

The 128 primary cases followed registration. The earlier 250 reviewer cases and extra penultimate-event invariant are exploratory. Local checks pass; full inherited-stack CI, external review and post-merge closure are not claimed. Native bridge NOT_DERIVED; physical result not claimed; scientific_breakthrough=false.
