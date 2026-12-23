# Batch 56 · Can every pair fit while the whole fails?

This replaces the initial screening list. The pruning records below were already reviewed in Batch 37 and earn zero additional credit. The original baseline already credits 3499 and 3500 directly and 3502 as coordinator-screened. Only 3502 is eligible for promotion. The two newly screened simulation reports below provide historical context only.

- [3206 · Record dependencies](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.14-record-dependencies/README.md) supplies a read dependency and sixteen outcome scripts. Five schedules remain admissible.
- [3208 · Coherent records](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.15-coherent-records/README.md) compares coherent encoding and declared pinching with equal record probabilities. The simulator supplies the operations and does not select an actual outcome.

## Independent review set

- [3500 · PUBLICATION_CORRECTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/PUBLICATION_CORRECTION.md)
- [3499 · PROOFS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/PROOFS.md)
- [3502 · RESULTS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/RESULTS.md)

For actual root-containing prefix-closed views of one finite tree, signed rational sources agreeing under ancestral aggregation on the intersection glue uniquely on the union. Add both zero extensions and subtract their common overlap once. Equivalently each retained vertex knows its subtree total, so subtract child totals to recover its own mass. This leaves information beyond the union unresolved. Compatible potential classes glue modulo constants, and this compatibility alone does not select a response law.

On a star each view sees the root and one leaf carrying one unit each. Every pair permits root zero and two unit leaves. All three require root −1 because the common total is two. Nonnegative completion fails despite pairwise feasibility. This is an accounting constraint without a physical mechanism or quantum exclusivity. Run check.py with SymPy for fresh exhaustive integer star checks through total six. Historical suite counts are reported only. Row 3500 concerns publication tooling only.

## Previously reviewed baseline and additional control

- [3299 · MILESTONE_PRUNING_RESPONSE_OBSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/MILESTONE_PRUNING_RESPONSE_OBSTRUCTION.md)
- [3303 · PRUNING_CONSISTENCY_AUDIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/PRUNING_CONSISTENCY_AUDIT.md)
- [3298 · MATCHED_COMPLETION_RESPONSE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/MATCHED_COMPLETION_RESPONSE.md)

The milestone's blanket obstruction is superseded. Two depth weights differ by a fiber constant and normalize identically. For unequal fiber sizes the raw constant source has zero fine Green response but its fiber sums are nonconstant. Re-centering after aggregation therefore changes the forcing.

On a finite connected prefix tree retain a root-containing prefix-closed subtree. Sum sources by longest retained prefix (P), restrict potentials (S), center (C), and use the Laplacian pseudoinverse (G). Internal edges cancel in each fiber, leaving P L_f = L_c S, hence C_c S G_f = G_c P C_f. For at least two retained vertices the normalized fiber-local solution is unique even allowing common positive rescaling. Multiplying by L_f leaves A minus scaled S with equal rows, and an off-fiber zero in every column forces that difference to vanish. Normalization fixes scale one. Strict positive averaging fails when vertices are removed. Full interior response can be lost. Two pruning orders agree at the endpoint in each of four fixtures.

Separately, diagonal parity completions with biases ±1/5 agree on every proper marginal. Under the supplied exponential tilt by the last spin, covariance gives response vectors (±1/5,1) for the remaining product and last spin. Determinant 2/5 rules out common rescaling. Any shared prediction of the first coordinate misses at least one by ≥1/5. The global state differs. This classical example supplies neither an intrinsic source selector nor a physical measurement or link to the graph potential.

[Original demo](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/) ran 37 tests successfully with `python -m unittest test_pruning_consistency_audit test_matched_completion_response`. Separately run `python check.py` with SymPy for an additional five-vertex example and a cross-edge control outside the theorem.
