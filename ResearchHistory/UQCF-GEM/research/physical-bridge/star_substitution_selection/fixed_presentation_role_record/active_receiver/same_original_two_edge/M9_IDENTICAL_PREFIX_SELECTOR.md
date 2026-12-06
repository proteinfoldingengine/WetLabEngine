# Identical full M9 histories cannot select the next parent event

## Exact stock contrast

For each of the four original M9 (h,q) configurations, run two unchanged stock calls using reversal 1 and target shifts 1 and 2. Shift 1 is the original-generator case. Shift 2 is a prepared target, not part of the generator, but the complete unmodified original verifier accepts both calls. Only the supplied shift and the target permutation it determines differ. The entire initial indexed nested membership, topology, parent cover targets, and all observed edits and clearance records up to the fork match. In each case, the fork occurs at the same parent index and nested index in its two arms.

| h,q | Common parent steps | Common nested steps | Shift 1 next parent edit | Shift 2 next parent edit |
|---|---:|---:|---|---|
| 2,3 | 12 | 26 | row 1 withdraw 2 | row 1 add 3 |
| 2,4 | 29 | 69 | row 1 withdraw 2 | row 1 add 3 |
| 3,3 | 19 | 45 | row 1 withdraw 3 | row 1 add 4 |
| 3,4 | 55 | 143 | row 1 withdraw 3 | row 1 add 4 |

At each fork row 1 has support {0,…,h}; its leaf values are {0,…,h−2,h}, each in its own singleton leaf. Shift 1 orders withdrawal of h, so the inherited guard writes the sole spare h−1 into the leaf holding h and then clears h. That is three nested primitive edits including the parent withdrawal. Shift 2 orders addition of h+1, so the parent support changes without any leaf write. Entire parent targets differ at the end. The divergence isn't inferred by comparing endpoints: both actual full original executables give it immediately after identical observed prefixes.

## Exact information and causation boundary

Any deterministic map from the complete indexed membership history, geometry determined by those memberships, cover targets, recorded clearances, and both progress indices to the next parent edit fails on one arm of each pair: its argument is exactly equal and the outputs differ. Even adding the full history rather than just the current state cannot repair the ambiguity. One bit can distinguish this pair of *specified counterfactual outputs*, but the stock state observable supplies none. This says nothing about a distribution over possible outcomes or a history that already includes the supplied target.

Source inspection identifies the missing input rather than just fitting a hidden variable. In stock `native`, `guards(parentcase)` receives supplied parameters, root rows, and challenge data before any nested leaf state is built. The loop enumerates adjacent vertices of the completed `rootpath` and takes the (row,label,sign) edit from their difference before reading the active leaf union. Only the withdrawal response reads the leaves. The masks-length cap may stop execution; no live leaf value or previous clearance chooses a different scheduled parent edit. This is one-directional information flow for successfully executed parent edits in this exact implementation. It is not proven for other versions, all allowable interactions, native P1 custody, or the physics of time. The one-bit lower bound concerns differentiating this matched binary test, not the storage needed for a general schedule.
