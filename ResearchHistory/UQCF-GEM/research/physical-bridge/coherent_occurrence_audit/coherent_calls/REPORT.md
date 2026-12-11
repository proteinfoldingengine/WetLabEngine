# Coherent producer source audit

## Outcome

The inspected original source contains coherent-amplitude and dilation constructors, but the declared production corpus contains no direct caller that activates those constructors from an accepted occurrence and then supplies their joint output to an inherited receiver consumer. This is a bounded source finding. It does not prove that no such route exists elsewhere in the repository or that physical coherent binding is impossible.

The occurrence is accepted throughout. The missing information is its association with the operator, retained alternatives, physical factors and consumer call. Requiring the source to produce the occurrence itself would change the question and is not part of this audit.

## Frozen source and verification

Source commit: `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`.

Directory: `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`.

All 27 non-test/non-verifier Python modules in the previously frozen directory census match their published Git blob hashes. Seven additional original tests/verifiers were retrieved from the same commit and matched their Git blob hashes. The four retrieved test files contain 24 test functions; all 24 passed when called unchanged. They have no test-framework fixtures or parameters. These are floating-point original tests at their original tolerances, not 24 exact symbolic proofs or independent external review.

`audit.py` records direct AST calls with explicit top-level import/name resolution. It does not claim to resolve arbitrary runtime aliases, dynamic dispatch, or callers outside the declared corpus. Its test/verifier census covers the seven fetched files, not every test in the repository.

## Existing routes and where each stops

| Original route | Inherited work performed | Inputs supplied by its caller | Observed adoption/consumption |
|---|---|---|---|
| `process_phase.loop_amplitude(p,q,r)` | Forms `p @ r @ q @ p`, preserving a phase-bearing amplitude for the stated history | Three actual projectors and their order | Returns a matrix; no production caller in this 27-module corpus |
| `process_phase.coherent_port(first,second,relative_phase)` | Computes the coherent sum of two amplitudes | Both amplitudes, their pairing, equal weighting, and relative phase | Only the inspected test/verifier calls it; they choose phases `+pi/2` and `-pi/2` and compute dark norm or bright probability |
| `record_dilation.isometry_from_kraus(kraus)` | Vertically stacks supplied Kraus operators into a record-first isometry | A complete Kraus tuple, its order and domain | Test/verifier checks shape and isometry identity. No production invocation or subsequent joint-state handoff in this corpus |
| `record_dilation.pointer_state(kraus,rho)` | Computes the reduced coherent record state | The instrument and source state | The example caller passes it to `pointer_probabilities`; this is a real local call edge but returns probabilities, not a selected outcome or carrier update |
| `record_dilation.pointer_probabilities(pointer,basis)` | Computes the diagonal in the provided basis | Record state, readout basis | Returns an array. It does not select an accepted outcome, adopt a branch, activate a carrier correction, or return the correlated record–carrier state |
| `history_algebra.branch_amplitude(projectors,word,weight)` | Reuses and updates the same local amplitude while iterating the specified word | Projector family, outcome word and weight | Its sole production caller is `branch_unnormalized_state`; the returned conditional state is computed from that supplied history |
| `history_algebra.branch_state(...)` | Normalizes the state for the supplied history | Same history, projectors and weight | No production caller in the declared corpus; examples compare specified forward and reverse histories |
| `predictive_consumer.event_readings(lifted)` | Computes the three existing projector expectations | Lifted carrier state | One production caller: `predictive_consumer.result_packet`, line 175. That function builds its own local example; no call edge from the coherent constructors above |

The direct production call counts for `coherent_port`, `loop_amplitude`, `isometry_from_kraus`, `pointer_state`, `pointer_probabilities` and `branch_state` are zero. `branch_amplitude` has one call at `history_algebra.py:62`; `event_readings` has one at `predictive_consumer.py:175`.

The original tests already distinguish retention from binding. `test_process_phase.py` shows two distinct history amplitudes inducing the same actualized CP map, while an explicitly supplied coherent recombination distinguishes them. `test_writer_gauge.py` shows that phase-gauged Kraus representatives leave every individual branch map and classical record probability unchanged while changing fixed Fourier readout probabilities. Replaying those original controls does not create a native source of the required relative phase or readout basis.

`branch_amplitude` also needs a narrower description than a coherent history producer: it computes the amplitude for one supplied word. `history_distribution` enumerates words and their probabilities. Neither function creates an unresolved superposition of alternative words with a physically retained common phase reference. That additional operation cannot be inferred merely from the complex data type of an amplitude matrix.

## Exact missing edges

1. Accepted occurrence plus native state to the relevant operator family, domain, and retained coherent alternatives. The current functions accept these objects as arguments.
2. That retained joint object to the appropriate original consumer input. `pointer_state` keeps only a reduced record; its probability array cannot be silently treated as a complete correlated state or a branch-adoption command.
3. Occurrence to invocation of the consumer, including any required branch-conditioned correction. The inspected examples invoke their chosen functions from tests or verifier code.

No new dispatcher, joint decoder, outcome sampler, POVM or correction has been introduced by this audit. The declared coherent quiet family has not been changed. No positive quiet-family-preserving producer result is claimed.

## Comparison with the authoritative Track Q branch

Commit `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8` is valid and has title `UQCF Track Q v148: blank-bit repair and ratio bound are classical-shadow; no witness`. Its `physical-bridge` directory has 653 listed entries, but no `genesis_covariant_actualization` entry. A direct lookup of that child directory returns 404. Thus the source audit cannot be described as an unchanged-tree comparison against Track Q v148. The newer branch has separate research directories; examining their callers is a distinct source task. `CURRENT_COMPARISON.json` preserves this observation.

## Source hashes most relevant to review

- `process_phase.py`: `7d5ec2f3a12d03fe5aeb62230a20fb1a2d6bcdcd`
- `record_dilation.py`: `2b722dc944b0c36361265fcdc6e37bc2d841067b`
- `history_algebra.py`: `44dfe458bfb620ca219c2351f4d4c5fc1d133613`
- `writer_gauge.py`: `1c1e00c499c292e7aff38e2e41c748c9d9daeb7f`
- `predictive_consumer.py`: `9ecbd92ccde7c8e60b245d5939551ed02e384ae0`

Verdict: **native event-to-consumer binding remains NOT_DERIVED in this audited source class.** The useful next source search is outside these constructor-only paths, at actual callers that select and adopt a relation from native occurrence data.
