# How to check the result

F16/Q02-R28-INDEPENDENT-RECORD-COVARIANCE · RAOP v1.2 · 30 December 2026 UTC

## Provenance and scope

- [Working R28, §4.11](https://github.com/proteinfoldingengine/WetLabEngine/blob/b2c18ae26fa65fc1803489b9404e65f5a5dc4f27/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) is the mathematical source. Its two-qubit states appear here with the tensor coordinates reordered. Section 4.13 studies a silent marginal across the whole family. Our pair theorem needs silence only for the selected pair. No stationarity group or dense phase model from the separate ongoing research is used.
- [Initial plan](https://github.com/proteinfoldingengine/WetLabEngine/commit/9baeffc8acc9a1c3b02a835f9dbf4c18733b769c) preceded the original computation. The basic quartet proof and controlled examples were already exploratory calculations. All six product pairs and the closest face contrast were then tested as an exploratory extension.
- [Follow-up](https://github.com/proteinfoldingengine/WetLabEngine/commit/9d9b1ce57d4e89a6fa9004524349f19a3888af5f) preceded execution of the unequal pair checks. The weaker quadratic bound and disjunction were already derived. A further GPT algebra check suggested the midpoint contraction used here. The linear bound and sharp silent case are additional analytic refinements, outside the initial test plan. The final verifier includes all these tests. External review is pending.
- Coordination is on [#284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284), branch `research/r28-independent-record-covariance-20261230`. The separate routing file lookup under physical-bridge/AGENT_THREAD returned 404. The active thread and current research protocol provided the route. Scientific parent and workflow parent for this API-only branch coincide. There is no separate Actions or local checkout run claimed.

## Exact replay

Use a BigInt-capable JavaScript runtime. From this directory run `node verify.js` and compare standard output to [REPLAY.txt](REPLAY.txt). No packages, network requests, random values or tolerances are involved. The research computations used isolated V8 with a captured console. The reference output contains no machine or clock data.

The 256 labeled words per parameter pair are exactly identity, 30 one-generator words and 225 ordered two-generator words. Coordinates can recur. Counts refer to labeled evaluations. Gaussian-integer matrix products and independent symbolic Pauli multiplication must agree on all 16 coefficients for every input. For a word with squared denominator N, inputs scaled by 7 and strengths scaled by t, both return Pauli numerators with denominator 14tN. The trace calculation divides its integer trace numerator by two after checking divisibility.

The follow-up uses 3 × 256 × 7 × 2 comparisons of a particular side. The seven contrasts are the six original pairs and the h versus w mathematical comparison. The two choices of side share the same states. The 18 extra pair constructions use unit directions along the sum and difference separately. Their squared lengths, orthogonality and block algebra are exact. They are outside the 256-word list. In particular, the zero count of equal K in the list does not exclude such examples. They occur explicitly in the extra constructions.

For the combined estimate, the script uses U/T for the squared ratio to the sharp silent bound. With H=4t² and S the squared sum of the two strength numerators, the required lower ratio is (H+2S−2√(S(H+S)))/H. The sign of (H+2S)T−HU is checked before squaring. All comparisons are integer identities or inequalities. The sharp case is checked whenever a marginal difference vanishes.

## Controls and caveats

- **Identity.** Repeating exactly the same state gives zero difference. No pair inequality demands a nonzero difference at zero input separation. This is compatible with exact preservation of the whole description.
- **Local silence.** In the original sector coordinates the first marginal is always maximally mixed. At balance so is the second. An assertion of compulsory local record formation fails here.
- **Change of one structural feature.** Reverse the minus sign in the second block at balance. This yields a product family with one silent side and K=0 for every input. Each spectrum and each pair distance is preserved. Indeed every real linear combination has the same spectrum as its counterpart, since the second block merely exchanges its two eigenvalues. The two families have different joint operator structure. This is a matched control, never a reidentification of the original data.
- **Choice of coordinates.** Independent coordinate choices for each individual input would remove the common identification used to compare records. The proof quantifies over every single choice used consistently. No physical split or occurrence follows from that quantifier.
- **Integrity.** A missing entry, duplicate, substituted coefficient set, altered denominator, false source tag and invalid generator are deliberately rejected. These are negative tests. No unplanned scientific test failure was observed. The source tag check detects a mismatch against the pinned identifier. It does not authenticate a remote repository.
- **Disposition.** This is a conditional mathematical result and a counterexample to stronger claims of physical necessity. It is an independent draft study. No numbered retained-stage closure, inherited foundation run, certification, merge, adoption, deployment or independent external approval is claimed. The reporting coordinator can reconcile the result after signed review.
