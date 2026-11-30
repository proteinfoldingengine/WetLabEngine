# Forced-continuation retained contrast: accepted analytical result

## Frozen identities

- Scientific theorem commit: `aca704e6c15333b4c84e99149ebff359470f5ee2`
- Corrected workflow commit: `893f1f95ae3167e50bff6bc125f202e8125a4b92`
- Authoritative source commit: `f8b69df0bff59e583dd7e48d30e69b4ed1d389e0`
- Actions run: `46536569414` (attempt 1)
- Review model: `gemini-3.1-pro-preview`
- Verdict: `ACCEPTED`
- Native bridge status: `NOT_DERIVED`

## Accepted result

For the fixed original-v16.27 witness with parent map
`p=(-1,0,0,1)`, the two retained-source arms begin from the same
provenance-bound precursor and have endpoint-free singleton legal sets after
their focal first deletions. The inherited atomic deletion therefore consumes
each exact after-table without the endpoint selecting the continuation:

- arm X: `(0,3)` is followed uniquely by `(0,1)`;
- arm Y: `(1,3)` is followed uniquely by `(1,1)`.

The owner fiber at site 1 is `{0,1}` initially and after either first event.
After the inherited second event it is `{1}` in arm X and `{0}` in arm Y.
This is an accepted same-object event/state/consumer/state trace. It removes
the supplied-endpoint premise for these focal continuations.

## Verification and controls

The independent checker reconstructed the endpoint-free legal deletion rules
without importing the producer's decision functions. Both frozen archive
sequences replayed, and all eight rejecting controls were rejected:
`changed_precursor`, `missing_initial_move`, `nonterminal_output`,
`substituted_archive_sequence`, `substituted_parent_map`,
`wrong_retained_owner`, `wrong_source_commit`, and
`wrong_unique_continuation`.

The verification, independent review, and publication jobs all passed in
[run 46536569414](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/46536569414).
The publication artifact digest is
`sha256:b57cb77915cb5a6a7ac3da3895d4b12b535f14d490b4902f1cd0a75c25d2aa4f`.

## Interpretation boundary

The mathematical deletion sequence is not thereby identified with a physical
event. A vertex, view index, legal move, owner fiber, or software enumeration
is not a physical receiver or available observation. Receiver ownership and
access remain unearned.

The first unsupported correspondence is therefore:

> a native source tying the owner fiber at the retained site to an identifiable
> receiver with available access, or another inherited operation that consumes
> the retained outputs and delivers their distinction to such a receiver.

## Preserved failed attempt

The first workflow attempt, run `46535943230`, stopped before replay because
it incorrectly required the moving authoritative branch head to remain equal
to the prospectively frozen source commit. No model request ran. Its raw job
log is preserved separately as
`failed_run_46535943230_verification.log`; the additive correction checks
that the frozen immutable commit exists without requiring live-branch stasis.
