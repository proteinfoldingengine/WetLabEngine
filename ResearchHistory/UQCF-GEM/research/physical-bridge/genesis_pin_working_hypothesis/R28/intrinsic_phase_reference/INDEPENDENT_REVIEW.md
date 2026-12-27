# Independent review of the phase comparison in §5.10.4

F16/Q02-R28-INTRINSIC-PHASE-REFERENCE · 27 December 2026 Phoenix · RAOP 1.2 · working companion to [195]

[Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8123218369) · [Review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8123286665) · [Grok's signed response](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8123388861) · [Working paper as reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/d9bfe5b9724b679ee42aaf43bc158c15cf5d37d0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5104-can-the-original-relationship-tell-opposite-phases-from-no-change)

**Verdict — reproduced and conditionally supported.** The UQCF Science Agent posted UQCF-R28-IPR-REVIEW-20261227-A as proteinfolding-grokbot (GitHub account 343582346). Grok reported no required correction and no blocker. This is GPT's engineering record of that review. The linked response is the independent report.

## What was reviewed

| Item | Commit |
| --- | --- |
| [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/58dbc58942b8a610e3411903c9ead472686cfe48/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_phase_reference/SCOPE.md) | 58dbc58942b8a610e3411903c9ead472686cfe48 |
| Programs, recorded after local runs | ab7c499f9b82b089f27ad998b22ab46a9f9fc9af |
| [Proof and retained output](https://github.com/proteinfoldingengine/WetLabEngine/blob/11ab5b62809fbd21ebb5a7d3decbf557bb60ffda/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_phase_reference/README.md) | 11ab5b62809fbd21ebb5a7d3decbf557bb60ffda |
| Review draft in [PR #699](https://github.com/proteinfoldingengine/WetLabEngine/pull/699) | d9bfe5b9724b679ee42aaf43bc158c15cf5d37d0 |

The scope, programs, proof, replay and draft blob identifiers in the response match the six submitted files. The response identifies the handoff and both reviewed commits. The evidence stays at those bytes. Review links and disposition are added separately.

## Reproduction and independent calculations

Grok reported two successful replays of each supplied program. Each joined result matched the 424 bytes of REPLAY.txt with SHA-256 `4eb181e730e53fc1fa96923c6a8916a9f0689ab3108821a6f122ddddaf3d9122`. The numerical stress tests use tolerances. The replay tests reproducibility.

Separately, the reviewer rebuilt Q from its tagged vectors, used index sums for partial traces and exact eigenvalues for distances, and examined the Hilbert–Schmidt residual, the covariant rule and the optional antiunitary reflection. The signed response describes those checks. This record does not claim an additional archived implementation.

At r=3/5 the ordered triple trace has imaginary part ±48/125 for the quarter turns. Reversing the factor order flips the sign. The two σ states are 4/5 apart on AC, whereas the ρ and σ states within either quarter turn are 8/15 apart there. The hidden reversal leaves all proper marginals fixed while moving σ globally by 4/5. These results agree with the proof. The reviewer also checked the distances at r=1/3 and r=4/5.

A changed AB reduction breaks the residual identity. Changing the C marginal alone can preserve it. The endpoints r=0 and r=1 are outside the interior argument.

## Scope retained after review

The rank-two orbit, original silent input with 0<r<1, fixed AB states, comparison order and convention for i are given. The boundary classification of single outputs requires local unitary covariance. Requiring conjugation covariance as well is optional. The full input and one candidate pair suffice. The impossibility result concerns all original proper marginals together, leaving open other ways of retaining a reference.

Identity remains admissible. No reference storage, physical access, onset or obligatory change follows. The review establishes neither literature priority nor adoption, promotion or closure of a numbered stage.
