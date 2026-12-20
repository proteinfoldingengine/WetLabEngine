# Study 104 · Direct checks of 18 unclassified cases

The original [three-chart validation](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/03_multichart_search/lemma_mu_validation.py) left 18 settings outside its pair-mixed test. These are erasure settings inside one study. The number of entries in the historical register remains 183.

## Result

The 18 settings all fail the full erasure condition. For each one, the diagonal distributions coincide, but the reduced density matrices differ off the diagonal. A measurement in the incidence basis alone misses that difference. The largest absolute entry difference is 1/12 in ten settings, 1/6 in six and 1/4 in two. This establishes a distinction within the supplied coherent superposition. It gives no physical origin for that superposition or a way for the chart rules themselves to read the distinction.

| Scope | Diagonal failure | Failure visible only beyond the diagonal | Pass | Total |
| --- | ---: | ---: | ---: | ---: |
| First 22 instances in the historical log | 94 | 29 | 31 | 154 |
| Two additional instances | 8 | 3 | 3 | 14 |
| All 24 instances | 102 | 32 | 34 | 168 |

All 136 original definitive predictions agree with the direct computation. The original 11 failures beyond the diagonal and the 18 newly classified settings give the 29 in the first row. The two later instances are a fresh continuation of the seed to the original loop bound. The result does not repair or extend the pair-mixed criterion to arbitrary inputs.

## Method and reproduction

Run `python3 -B partial_trace.py /path/to/03_multichart_search` against the original directory at commit 66a31a3384fd28ba18847aa2260341d010dacd8d with Python 3.12 and assertions enabled. The script checks input blobs, reconstructs seed 1206 and compares counts with all 22 log entries and the final JSON. It uses the original rule only to identify what it predicted. Each direct decision comes from the full uniform superposition on the distinct column permutations of each four-column world.

Group basis strings by their complement on the unobserved charts. For a group with local strings x and y, each ordered pair contributes 1/N to the reduced matrix element at (x,y), where N is the number of distinct full strings in that world. All coefficients have the same positive sign. The cross term is zero precisely when the two sets of complement strings are disjoint. This gives rational comparisons without a tolerance or dense floating-point matrices.

In partial_trace.json, A and B list four column masks with bit i representing chart i. S lists the observed chart indices starting at zero. The first example uses A = (7,5,1,1), B = (6,7,1,1) and S = {2}. Both histories give the same probabilities for the six arrangements of the two occupied positions. Exchanging a 7 and a 5 leaves different complements, while exchanging the 5 and a 1 can preserve the complement in A. The resulting off-diagonal difference reaches 1/12.
