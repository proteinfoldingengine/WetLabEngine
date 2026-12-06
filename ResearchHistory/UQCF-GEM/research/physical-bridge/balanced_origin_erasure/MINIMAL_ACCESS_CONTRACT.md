# Preregistered access-minimality and primitive-order admissibility challenge

Date: 2026-12-05, America/Phoenix. Part of draft [PR #229](https://github.com/proteinfoldingengine/WetLabEngine/pull/229), continuing the receiver-redundancy positive theorem and Grok Track A v43 endpoint-equal delete-before-add objection ([agent source](https://github.com/proteinfoldingengine/WetLabEngine/blob/7a232cddf3892804166e8a0fabb952059f85ed50/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/2026-12-05_1748_trackA_v43_RESULT.md)). The exact h=3, (4,6) original-stock result has already been accepted by the pinned historical verifier in run 47590718602.

## A: What is the minimum unmarked receiving information sufficient to identify the incoming mover?

Use the declared model: h-uniform *complete* receiving module C_h(S), |S|=h+1, external mover v, and a first new h-edge E={v} union P with P subset S of cardinality h−1. The receiver is allowed an **uncolored unordered subfamily** of its original h-edges and exactly this single newly generated edge; it is **not** given which edge is old/new, a source name, or the rest of the donor table. The source must be uniquely definable under automorphisms of the visible hypergraph on the support of the supplied rows (and without a pre-named vertex universe).

Prospective results to test:
- For h>=3, two existing old h-edges plus one new E suffice, and one old edge plus E cannot suffice. A canonical construction: choose distinct a,b in P and retain S\{a} and S\{b}; then v is the sole degree-one vertex in these three edges. All h>=3 should follow from the same proof.
- For h=2, three old edges plus E (a triangle with a pendant) suffice, while any subset of <=2 old edges plus E fails to isolate v. Thus the minimum *total currently visible h-edges* is 3 for h>=3 and 4 for h=2 in this model.
- At h=3,m=4 with S={0,1,2,3}, v=4 and E={0,1,4}, the three-edge witness is {{1,2,3},{0,2,3},{0,1,4}}. Exhaust its S5 automorphisms and compare against the full five-edge first-receipt projection.
- At h=2,m=3 with S={0,1,2}, v=3,E={0,3}, the four-edge triangle+pendant is sufficient but all two-old-edge projections fail.
- Across h=2..5 and m=h+1, independently enumerate all subfamilies of old complete edges (max 6 for h=5), all relabelings in S_(h+2) where tractable; report exact min and any counterexamples. Explicitly distinguish the number of edges visible from the amount of initially owned memory; this is a *sufficient observable* and **not** a native installed reader.
- In the original M5 (4,6),h=3 stock at frame 4, confirm the actual storage slot locations of the three witness rows: two old receiving-core rows in old receiver slots and the newly written triple in an old donor slot. Thus the minimum NEW cross-module-row availability in this observation model is exactly one; the original worker still has no receiver-owned local read.

## B: Can an endpoint-equivalent delete-before-add alternative avoid the source witness while satisfying the actual primitive width guard?

The pinned original historical model is `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py` blob `a4a6407990c36084ab3b6e8e7da9022a4f9d63a8`, `Path.replace`; historical independent verifier is `verifier.py` blob `e19999dfd46cd134d8191a59da7b8bf2cdb74b43`, whose `_primitive` requires every row cardinality >= its floor h and each primitive frame have exactly one incidence edit.

Frozen hypotheses:
- Every old source-row starts at **exactly h**. Therefore its first primitive **cannot be a deletion** without violating the inherited row-width floor. The h=3 triple-level delete-before-add route in A43 is endpoint-equivalent, but cannot be lifted into a legal primitive path beginning with loss of a row label before any gain to that same tight row.
- The stock's *particular* all-additions-before-deletions and row-by-row schedule remains a program choice. A legal add/delete interleaving within one row can preserve the floor while still producing the first completed new edge when old source rows remain, hence the overlap source locator after first completed rewrite. A legal path that edits multiple rows in another order may be a different question and is NOT excluded by the preceding theorem.
- Build a supplied single-row delete-first counterfactual for the original (3,5),h=3, with the very first edit reducing a three-label exact row to two labels. It should be rejected by the original `verifier._primitive` with 'width floor'. Keep it as an adverse/invalid control.
- Build a supplied within-row interleaving [add, delete, add, delete] of the same old and target exact triple with all intermediate widths >=h, using original `model.Path.toggle`, and confirm it is *locally* primitive/floor-admissible. Do **not** claim the complete original schedule or global cover constraints accept the alternative without checking them. Check the first completed-rewrite h-edge collection retains the globally unique source.
- Report model-specificity: no physical chronology, source actor, next native reader, or geometry follows.

## Verification / publication

First freeze this protocol, then implement independent combinatorial permutation checks and pinned original verifier fault controls, capture all failed tests, exact JSON readback, and source hash checks. Prefer augmenting the existing scoped PR #229 GitHub workflow; keep the PR draft and ask independent science-agent/Gemini challenge. Do not promote any status beyond author-side finite theorem and bounded code checks.

**Status:** preregistration only; neither new test executed nor any physical bridge derived.
