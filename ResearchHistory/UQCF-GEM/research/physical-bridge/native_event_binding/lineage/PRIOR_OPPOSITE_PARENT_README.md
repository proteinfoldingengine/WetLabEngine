# Genesis Pin — opposite parent destinations under one inherited loss worker

## Scope

December 8, 2026 MST. Local source-excerpt replay, mathematical bound and prepared-state control. Native bridge NOT_DERIVED. No physical or quantum realization, source-produced provenance register, initial-launch law, or independent review claimed.

Source: WetLabEngine `57f1af8cd95c878d4102c103eddef7e4411045cd`, `ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair/{study.py,unbounded.py}`. `pinned_excerpt.py` contains the original `advance`, `menus`, `compare` bodies and the original per-depth `main` inner loop, extracted into a function with the test fixture passed in and depth=3 (the depth-two diagnostic comparison is not needed by the original worker and is inactive). No new selection logic. The original full fixture generation, other depths, `direct_start`, and output writer are not executed. The report-only universal comparison is checked separately. The independent inclusion-preservation check uses a different predicate to check every raw candidate toggle.

Registration: https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7539750836
Analytical addendum: https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7539762129

## Witness

The 26 indexed rows and one common bounded tree are defined in `replay.py`. Both preparations differ only at leaves T and T2, which hold xb in A, xc in B. The source S initially holds ax in both; candidate receiving parents P and Q hold axb and axc respectively. P and Q are sibling internal nodes under V. S is below V2 and the varied leaves are below Z; both V2 and Z are also children of V. The entire initial internal-node holding table is identical. The compatible tree is supplied only to check that all rows and both executions share at least one bounded geometry, and is not an input to the worker. No claim that this is a uniquely derived tree or a native producer of the prepared T/T2 contrast.

The original raw universal menu, including gains, has sizes 1,1,0 in both arms. The worker executes S-x then Q-x in A, and S-x then P-x in B. Both edits are selected without a designated destination or second call. All 120 label permutations crossed with forward/reversed insertion order passed: 240 matched presentations, 480 worker calls, 960 committed edits and 1,440 state frames with independent raw-menu and common-tree verification. This is finite exact verification, not independent statistical trials. Enumerating all 49 assignments of the two variable rows to nonempty subsets of Z=xbc gives exactly one assignment for each opposite terminal path (xb,xb and xc,xc); 37 lack the unique common first move; 10 have the common first move but other continuations. The proof below, rather than this bounded panel, establishes the four-bit minimum for the stated class.

## Four-bit lower bound

At a matched decision frame let fixed rows P,Q each hold x and at least two labels, and suppose the only legal loss in A is Q-x and in B is P-x. Sites, fixed palette, unique full root, and candidate receiver rows are the same; the guard is the pinned universal signed rule. P,Q are incomparable: otherwise one receiver would block the other in the arm where the latter must be legal. In A, P has at least two other nonroot x-holding subset blockers. It must have a blocker since it is not legal. If it had just one, that blocker could not be singleton {x}, which would also block Q. It cannot be Q, by incomparability. Any different x-holding subset blocking the blocker would also block P, contradicting uniqueness of the blocker. The blocker could thus itself legally lose x, contrary to sole-loss selection. Similarly Q has at least two blockers in B.

Every A blocker of P must stop blocking P in B; every B blocker of Q must stop blocking Q in A. Each changed row in one blocker set needs at least one incidence flip. Each row in both needs at least two: it contains x in both, ceases to be a subset of P and becomes a subset of Q; a single addition cannot create a new subset relation and a single deletion cannot destroy an existing subset relation to fixed receivers. Summing these requirements gives at least four incidence flips and at least two changed rows. The witness attains four. This is not a lower bound on number of sites or arbitrary selectors. The common first loss on identical source holdings does not alter the Hamming difference between arms.

## Reproduce

Run `python replay.py > reproduced.json`, compare against `results.json`. Python standard library only. Read the scope in `pinned_excerpt.py`. The numerical panel is local; no GitHub Actions or independent Gemini verdict for this new result.
