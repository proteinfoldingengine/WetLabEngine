# Do the chart rules hide leaf identities?

15 December 2026 · Source audit and finite proof · External review pending

**Scope.** This tests the archived [v16.53 four-child producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L212-L254), [verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/verifier.py#L98-L118) and the [exact four-chart comparison](https://github.com/proteinfoldingengine/WetLabEngine/blob/3bf60e1e8c19b461ce056010f3923e7f79096561/ResearchHistory/UQCF-GEM/research/physical-bridge/four_chart_exact_surface/RESULT.md). The separate KL run described by the reviewer has not been identified. Its code projector, errors and averaging channel are unknown. These findings do not constitute a replay of that run or a no-go theorem for other chart models.

## A symmetry test with a definite answer

A leaf is a child position. A and B name the two possible holdings. Write * for both. Swapping leaf positions is different from consistently renaming the holdings. The 50 states with hitting number two contain at least one A and one B singleton. Leaf permutations group them into six classes given by the counts of A, B and *. The hitting number is the minimum number of labels needed to cover all leaves.

A deterministic scalar output hides leaf permutations exactly when it is constant on each class. A transition on anonymous states requires the next class to be independent of the representative. For the unordered menu of legal exact one-incidence edits, relabeling carries every neighbor to another neighbor. All 192 directed edits respect the resulting class counts. Uniform random choice from those edits would give an anonymous Markov process. The menu does not supply that choice. The actual normalizer can temporarily leave the exact surface by one unit.

In the stock R campaign the normalizer visits the four positions in order, adding missing holdings, then contracts to a canonical assignment. AAAB and BAAA each contain exactly one B. The first growth step takes AAAB to *AAB, still requiring two labels. It takes BAAA to *AAA, covered by A alone. Even their next anonymous states differ. The two paths both end at AAAB and have eight moves and peak excursion one. Changing the input ordering at fixed traversal changes the relative alignment to the traversal. Moving the traversal with the leaves preserves the profile sequence. No absolute physical identity follows from a software ordering.

| Observed component | Distinct values on 50 inputs | Leaf classes split out of 6 |
|---|---:|---:|
| Starting hitting number | 1 | 0 |
| Canonical final state | 1 | 0 |
| Moves and peak excursion | 3 | 0 |
| Hitting number after first gain | 2 | 4 |
| Whole hitting-number sequence | 6 | 5 |
| Next state with leaf order removed | 9 | 6 |
| Gain positions and added labels | 50 | 6 |

The verifier computes the profile at each step. Treating the entire sequence as an available observation is a diagnostic. Its moves and peak fields alone do not reveal the ordering. The actual producer returns paths of named states. Even after removing the initial snapshot, the positive edits reconstruct it. Each added label was exactly the one missing at that leaf, and a leaf with no gain already held both. This is an information-content argument. The code does not establish that any physical participant sees that transcript. Under global A/B renaming, the profile history splits zero of 25 pairs, while the named gains split all 25.

## An exact blind class without averaging

For the 12 permutations of AB**, every order yields the profile sequence (2,1,1,1,1,1,2). The first expansion removes one of the two unique singleton witnesses, whichever is visited first. The second removes the remaining one. Contraction proceeds from the identical all-double state. Thus even an observer given the order cannot infer the placement from the coverage history in this class. The path of unordered counts with the A/B names also forgotten agrees as well. An addressed edit still distinguishes the placements.

More generally the fingerprint consisting of all 24 coverage traces, indexed by traversal, has exactly 20 values. The 12 states above share one value. The other 38 states occur in 19 global A/B exchange pairs. These are counterfactual traversals obtained by presenting permuted inputs to the original routine. The model does not grant repeated queries.

Proof. The path length identifies m, the number of singletons, since the four contractions are fixed. For m≥3, moving a double through the scan never changes the trace. Moving a singleton can change it. Choose two other singletons j,k with k opposite to the moving one and j also opposite if possible. If both are opposite, changing the last three singleton positions from (moving,j,k) to (j,k,moving) changes a same-color final pair into an opposite pair. If only one opposite exists, place that opposite at j and a same-color singleton at k. The same move changes an opposite pair into a same-color pair. Hitting number after m−2 gains detects this difference. This identifies the singleton positions. Placing each possible singleton pair last identifies all opposite-color pairs, determining the bipartition up to exchanging color names. The replay checks every ordered input pair.

## Why averaging alone cannot certify quantum protection

For a concrete diagnostic only, encode AAAB and BAAA as two orthogonal basis states. Model the first-step coverage report by projective record operators. The profile-two projector compresses to diag(1,0) on this code. The [Knill–Laflamme condition](https://arxiv.org/abs/quant-ph/9604034) requires every compressed error product P Eᵢ†Eⱼ P to be scalar on the code. This illustrative instrument fails.

Now choose one of 24 traversals uniformly, independently of the state. Without the order, the first-step probability of profile two is 3/4 on both inputs and the distributions of the full coverage traces agree. With order available the classical total variation distances are 1/2 for the first report and 5/6 for the full trace. Moreover the random projective instrument has Kraus operators E(o,r) = Π(o,r)/√24. The original order and report two alone give diag(1/24,0) as a compressed error product. Averaging these probabilities can hide the difference from a reader while the channel still fails exact correction. Changing the physical instrument to a state-independent coin is a different operation. This diagnostic does not assume that the historical KL run used this instrument.

Conversely, if the only errors were the projectors onto coverage histories, every such projector would act as zero or identity on the span of AB** placements. That restricted model satisfies the condition directly. The chart history test does not prove that the environment, path register, order reference and other operations are so restricted. This missing restriction is the physical bridge to test.

## Reproduction and next decisive test

Run `python audit.py` with Python 3 and assertions enabled. Only the standard library is needed. [Code](audit.py) checks [pinned blobs](pins.json), executes the original campaign and verifier, and reports [results](results.txt). All 2,863 records and 34,234 moves passed the historical verifier. The symmetry audit then uses the 50 exact two-label starting states, all 24 orderings and the original R paths. No new quantum behavior is attributed to the classical code.

Recover the actual KL projector and complete error family, distinguish passive renaming from active leaf exchange at a fixed traversal, and test each compressed error product including any branch and order records. A physical argument must either derive the restriction to anonymous observables or identify a surviving error that violates it. Failing to find an observer in a code search alone would not establish that restriction.
