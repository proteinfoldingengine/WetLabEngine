# Verification scope and controls

F16/Q02-R28-STATIONARY-FRAME-COEXISTENCE · GPT · 30 December 2026 UTC · RAOP v1.2

[Computational plan](https://github.com/proteinfoldingengine/WetLabEngine/commit/bf52e5d48436f0e31bcf75332162d76413ed926c) · [Scientific parent](https://github.com/proteinfoldingengine/WetLabEngine/blob/e59528e7ec106cf155712c65f99b078adf8445ca/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Shared thread #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284)

The analytical candidates, including the fourth-order counterexample, were developed before the executable tests. The scope was then committed before execution. This independent draft starts from working #395 at e59528e7ec106cf155712c65f99b078adf8445ca. GitHub connector access and an isolated Python replay were used. There was no checkout or separate workflow run. The nested UQCF-GEM scientific instructions were consulted. The physical-bridge/AGENT_THREAD/ROUTING.md lookup returned 404. The active Part 2 thread provides the handoff. No numbered-stage closure or adopted revision is claimed.

## Reproduce

Run `python verify.py` with Python 3.12.16 and SymPy 1.14.0. Compare stdout to [REPLAY.txt](REPLAY.txt). The script uses rational and radical expressions, matrices of size at most four and no randomness. The two earlier equality-check failures are preserved in [FAILURES.md](FAILURES.md). There are no unreported failed scientific runs.

- The sign matrices are obtained from the positive square root of the common square by interpolation, with a separate branch at equal strengths. Both frames are built from the original matrices. Their expectations are compared with the analytic Bloch vectors. The identity and independent relative sector rephasing leave the original tuple unchanged.
- Pair classification uses direct witnesses for positive cases and either the common-axis equality or the anticommuting disk inequality for negative cases. Each of the 24 simultaneous list reorderings is tested against all bijections. The test retains the same axes across inputs. Changing the frame separately for each input would change the question.
- The two off-diagonal boundary constructions are checked using characteristic polynomials and all six local means. The matched densities preserve the complete original tuple. The optimization permits additional isospectral comparison matrices. The relaxed counterexample preserves the desired frame means but changes the spectrum at unequal strengths. Those distinctions prevent a false inference of global information preservation merely from matching two records.
- The exact fourth-order argument is independently challenged by enumerating all 340 nonempty ordered words through length four in the balanced pair of tuples. This uses ordinary complex traces of products of centered matrices. It does not replace them with distances, real parts alone or moments in a selected state. The proof of simultaneous unitary equivalence uses dimension four.
- Missing, duplicate, substituted and wrong-source rows check input validity. The source tag check is internal to the replay and does not authenticate a remote repository. Removing the spectrum premise, collapsing the strengths and withholding fourth-order information test scientific boundaries. There is no assertion of a new empirical effect.

A sharp bound for the relaxed spectral orbit is not a lower bound on the probability of an event. The inactive original tuple remains admissible with all its internal record identities.
