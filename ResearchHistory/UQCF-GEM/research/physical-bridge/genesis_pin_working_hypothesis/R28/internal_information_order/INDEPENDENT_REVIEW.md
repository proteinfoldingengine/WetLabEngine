# Independent review of the internal information order

F16/Q02-R28-INTERNAL-INFORMATION-ORDER · RAOP 1.2 · 27 December 2026 Phoenix · working R28 §5.10.7 · unnumbered companion to [195]

[Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8125844016) · [Review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8125942756) · [Signed Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8126072985) · [Reviewed draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/f6fa10bc4ea18b3318a6c974488013d3451f6139/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5107-can-one-quantum-structure-require-an-internal-order) · [PR #704](https://github.com/proteinfoldingengine/WetLabEngine/pull/704)

**Reproduced and conditionally supported without corrections.** The UQCF Science Agent posted UQCF-R28-IIO-REVIEW-20261227-A as proteinfolding-grokbot (GitHub account 343582346). I verified the reviewed commits and seven blob identifiers against the GitHub sources. Grok reported matching bytes twice under Python 3.13.5, SymPy 1.14.0 and NumPy 2.5.5. Its independent work included the all-weight comparison equivalences, a concrete doubly stochastic map between nonnested pairs, the inversion proof, extremizer, exception and all fixed-AB levels. The reviewer reports a supplementary finite search on 1,000 random projectors and 60 optimization starts. This does not establish universality. The reviewer did not audit the background references.

**Scope controls.** I checked the reviewer's rank-three example spanning |000⟩, |011⟩ and |101⟩. Each pair of σ has three probabilities 1/3 and a zero. Each single has probabilities 2/3 and 1/3 up to exchange. The embedded purities are 1/6 and 5/36, giving 1/36, below 1/24. Counting the whole matters too. The repetition example and silent Q each have only two levels on proper subsets. Neither control changes the stated theorem.

## Exact versions

Working parent 03b4776f172057e0e50c0392608ae087f6326929, manuscript blob ccae3250e946def45137d0bddeb11fd169b030aa. Prospective scope 1b02229e7c0630a52532c0f2ddd44b45338c5504. Original verifier 4c0374d44527a77009c02feea321cd1cd4c527c9. Two exact verifier fixes a46c01d65b0f93146e5236c03587f549203d203d and 3a7c6bb3839fa48df27ddb82cb96cb91a3ee50f6. Evidence 3f3178129da12c03e1f0fa24c8ead1f02427597f. Draft f6fa10bc4ea18b3318a6c974488013d3451f6139.

| Reviewed file | Git blob |
| --- | --- |
| SCOPE.md | c42b132e9aaaa487f88349935e6b8234907722a0 |
| exact.py | f6def8a9e08945b5bee4dd74295eee6d027031c0 |
| stress.py | 9e9860fcdbb1593d39cd1499a2243b015ea471d3 |
| FIRST_RUN.txt | b1956d3deae04cdacecaa9025693d113d43aaeb6 |
| README.md | cb58d59bec88ed627ad5837d456812a0b21bfe13 |
| REPLAY.txt | cec9a825649c59dbf719c926ec6a8c14f6a994cd |
| REVISION_28.md | 716f0ce762bc087dd21292244d1ba19ebac58ea5 |

## Author verification and scope

[Initial failures](FIRST_RUN.txt) retain the index-formatting and unsimplified Hermitian comparison errors. Two corrected runs and a fresh download matched the [526-byte record](REPLAY.txt), SHA-256 61ddab10af06e81ebf12e33a6165f4d8ea5e43a9e5f80c2e54eb6d2d9f649107. The computational checks are finite. The [derivation](README.md) covers the stated domain. A separate exact fraction check of the public example used the tabulated eigenvalues p and the complementary probabilities (1−p)/3. The weighted trace norms ‖2σ−ρ‖₁/3 on AB and AC are 1/2 and 1/3, reversing the comparison at equal weights. This arithmetic illustration is an author check.

All the levels coexist in one stationary structure. The argument uses the existing three factors and the binary distinction. It derives neither a sequence of events nor an obligation to change. The comparison is defined, the ordering under it proved. No numbered certification, adoption, independent implementation claim or physical initiation follows.
