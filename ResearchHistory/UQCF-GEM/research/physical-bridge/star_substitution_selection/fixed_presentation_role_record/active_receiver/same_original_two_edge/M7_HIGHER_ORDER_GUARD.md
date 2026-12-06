# Higher-order incidence changes admissibility with the same pairwise geometry

## Why the earlier one-membership contrast is a priority control

If just one row changes by replacing x with y, the change of its overlap with any other row j is `1[y in j]−1[x in j]`. Equal overlaps force x and y to occur in the same other rows. Global x↔y then maps the complete first input to the second, fixing all rows. This applies exactly to the earlier transposition 0↔6. That [scope correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7452438513) does not invalidate the prior cover necessity or verified priority sensitivity, but that experiment cannot establish a difference in unlabeled membership structure.

## Nonisomorphic matched pair

Here both weighted pairwise matrices (including their diagonals), active labels, initial cover number 3, and the whole labeled receiver component {R,S} agree. In the remote component only row P changes, via two replacements. Palette k=13; width floors (2,2,2,2,3,2); cover band [3,4].

| Row | A | B |
|---|---|---|
| R | {1,6} | {1,6} |
| S | {1,7} | {1,7} |
| P | {0,2} | {3,4} |
| Q | {2,3} | {2,3} |
| T | {2,4,5} | {2,4,5} |
| W | {0,3} | {0,3} |

The only three-row label support is {P,Q,T} in A and {P,Q,W} in B. T is the sole width-three row, so no simultaneous permutation of rows and label names can identify the incidence structures. The script independently checks all 720 candidate row permutations of support multiplicities. It also checks exact covers independently of the stock cover routine.

## Same offered edit, same pairwise effect, opposite admissibility

Offer the same primitive addition of label 1 to row T. This changes the weighted pairwise matrix identically in both arms because the former support of label 1, {R,S}, is the same. The added incidence, candidate receiving row's prior, whole palette, widths, band and both pre/post matrices match. Yet cover remains 3 in A and falls from 3 to 2 in B. The original v16.54 `_primitive` (called by the full M7 verifier) therefore accepts A's offered move and rejects B's with **lower hitting guard**. Conversely offer +1 at W: the matrices again match before and after, but A falls to 2 and is rejected while B remains at 3 and is allowed.

Any two-label cover needs label 1 to hit both R and S, since otherwise both 6 and 7 are required and cannot cover any remote row. After the common +1 at T, the remaining P,Q,W have one common label (3) in B and none in A. After +1 at W, the remaining P,Q,T have one common label (2) in A and none in B. In either contrast the unmatched case retains rank 3 because adding cannot increase rank and a two-cover is impossible. Thus this experiment does not rely on numeric label ranking. As a general observation an addition can reduce the minimum cover by at most one (an old label can repair a lost hit), and it reduces it exactly when a one-smaller cover of the other rows contains the newly added label. The offered additions are explicit **candidate** interventions, not purported exact next edits generated in either full stock run.

## What unchanged stock actually does

The same nonisomorphic fixtures also run as full original M7 `split_path` with empty choice, and the exact historical verifier accepts each. Under reference priority the actual returned first two edits write spare 8 to P and remove 0 (A, R unchanged), versus write spare 8 to R and remove 1 (B). Across all 120 simultaneous rerankings of labels 0–4, with the other labels fixed, the stock verifier accepted all 240 complete executions. The paired first-write-to-R counts were neither 84, both 24, A-only 6, B-only 6. The admissibility contrast for the separately offered T or W edits survived all 120 relabelings when the entire experiment, including the offered label, was relabeled consistently. The priority dependence concerns **which action stock selects**, not the determining cover verdict for the matched candidate. No invariant claim is made about the eventual endpoint or bridge choice of these exact stock trajectories.

The scientific result is a precise obstruction: neither the complete weighted pairwise graph plus its proposed change nor the starting cover number determines admissibility. Genuine higher-order membership information matters to the enforcing rule. The rule still examines the entire table, the cover band is given, and the offered edit was supplied in the priority-independent control. No physical propagation, original source unit, or native selection of those offered edits has been established.
