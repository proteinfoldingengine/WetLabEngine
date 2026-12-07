# Full-table orientation at the first M9-path peak

## Scope and question

[Grok Q93](https://github.com/proteinfoldingengine/WetLabEngine/blob/ad3e68e2f2434e41c123b30c0c698c1f90741acb/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/2026-12-07_1116_trackQ_v93_RESULT.md) correctly showed that the four disjoint rows used to certify rank four cannot support an equivariant ordered packet. Q93 explicitly left open whether this conclusion survives restoring all rows. It does not. This corrects the symmetry rationale, not the earlier demonstration that stock numerical priority controls direction.

Run the original M6 guard producer and verifier on the missing-4 arm of the reviewed M9 fixture. At raw frame 3, immediately after receiver row 4 loses label 3, the complete parent table is
`[{0,1,3,5},{0,1,2,5},{0,2},{3,4},{1,5,8},{6,7},{6,7},{1,6,7}]`.
Rows 4,2,3,5 certify rank at least four by disjointness. A cover {0,1,3,6} attains four. Analyze the full row **multiset**, forgetting presentation but retaining all eight rows, including multiplicity. Label automorphisms preserve this multiset. “Fixed pair” means fixed by every automorphism, not by one.

## Constructive distinction

For each label x write S(x) for the set of rows containing it. Its degree is |S(x)|. Label 1 is the sole degree-4 label. Degree-1 labels 4 and 8 are distinguished by the size (2 or 3) of their unique row. Degree-2 labels 2 and 3 separate because 3 shares the unique row of 4. Within degree 3, labels 0,5 and 6/7 have respectively 2,3,1 shared rows with 1. Only 6 and 7 can be exchanged; that transposition really preserves the table. Thus 0 and 1 are intrinsic, even without row or label priority. In contrast, every label in the four-row reduction can move, and the reduction has 288 distinct label permutations preserving its row multiset. Exact exhaust verifies both group counts and all minimum covers.

Here is a partial constructive selector, defined only on inputs with the stated uniqueness. First take y with uniquely largest |S(y)|. Among x distinct from y that coexist with y in a minimum cover, take the unique minimizer of |S(y) minus S(x)|, the number of actual writes from the proposed packet x←y. Every operand is computed from the anonymous table, and uniqueness gives equivariance under arbitrary label or row renaming. At this frame y=1, and the eligible x=0,2,3,4,6,7 have costs 2,3,3,4,3,3, so x=0. With this pair passed explicitly to the **original** shadow, rows 4 and 7 gain 0. Reverse the output of the same selector (also equivariant and eligible) and **only** row 2 gains 1; receiver 4 does not change. Both shadows reduce full rank to three. The two maps are compatible with exactly the same symmetries and minimum-cover constraint yet disagree about delivery. The natural-language designation “receiver 4” is for comparison only, not an input to either selector.

## Boundary

The complete table has enough information to identify an admissible pair without priority; it does **not** determine which orientation executes. The stock one-argument shadow decides by numerical priority, not by a largest-support/minimum-writes law. The new selector is a conditional existence witness at just this frame, not an inherited dispatch, proposed physical law, whole M9 replay under that selector, or proof of original source-grade transfer. The reverse selector is an adversarial control to prevent promotion of existence to mechanism. The target, raw guard preparation and invocation are unchanged. Q93's symmetry lemma stands, but its reduced-table obstruction cannot diagnose the full event. Seek an inherited rule that actually uses the distinguishing incidence rather than adding a new selector.
