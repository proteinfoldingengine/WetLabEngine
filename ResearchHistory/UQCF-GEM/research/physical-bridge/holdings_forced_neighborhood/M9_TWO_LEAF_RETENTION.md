# Two inherited receiver leaves retain a source-conditioned assignment

This continues the reviewed one-leaf M9 shadow-use result. There the receiver forgets the transient marker. Here the inherited producer retains a **permutation of values on its existing two leaf records**, even after the marker and the original source support have disappeared. No register or downstream reader is added.

Use the untouched v16.54 M9 producer, which calls M6 and consumes its returned path with pinned v16.53 clearance. This is a constructed, stock-verifier-valid fixture **outside** the pinned archive universe (not a replay of an archived case). Use k=9, h=2, width floors 2, q=3, N=4, shift=4 and no reversal. Bit-mask tables, with label i encoded as 2^i:

- Initial `(43,55,24,Z,40,192,192,192)`, Z=21 (labels 0,2,4) or Z=5 (0,2).
- Same target `(11,55,25,33,258,192,192,192)` in both cases.
- All initially held leaf data agree, including the two receiver leaves under parent row 4, which initially contain 3 and 5 respectively. Only source parent row 3 differs. The source and target guard each have rank two; raw guard order is the identity, so no second rewrite or reorder is needed.

## Why the inherited assignments differ

Both raw trajectories move the receiver parent through {3,5}, {1,3,5}, {1,3,5,8}, {1,5,8}, {1,8}; label 0 is absent throughout its raw trajectory. Applying the same clearance rule to either raw path maps the 3-origin leaf to 1 and the 5-origin leaf to 8. The real M9 path differs only because M6 has already executed its stock clipping rule.

Only the missing-4 arm reaches rank four, at raw frames 3,4,5. There the receiver row, row 2={3,4}, source row={0,2}, and a dummy row={6,7} are pairwise disjoint. {0,1,3,6} hits each complete peak table, and no lexicographically earlier first pair than 0,1 exists. With 4 present, {1,4,6} hits each of those frames and rank is three. The resulting peak correction therefore inserts 0 in the receiver before deletion of 3 and keeps it present through deletion of 5. The unchanged v16.53 clearance, as called by M9, takes the least available inactive label for each removed active label. The intermediate 0 occupies the 3-origin leaf when 5 clears, which frees 1 to be assigned to the 5-origin leaf; later the 3-origin leaf gets 8 when 0 is removed.

| Source input | Actual clears at the receiver | Terminal leaf at old 3 | Terminal leaf at old 5 |
|---|---|---|---|
| With 4 | 3→1, 5→8 | 1 | 8 |
| Without 4 | 3→0, 5→1, 0→8 | 8 | 1 |

The independent trajectory reconstruction checks each leaf's two real primitive writes before its corresponding parent deletion. Exactly these two leaf rows differ at the terminal nested state; every parent row, the entire rest of the terminal state, and both receivers' unordered active set {1,8} agree. A deliberately injected terminal label not held by the parent is rejected. The program does not create a scratch history bit to retain the result: the output is the actual holdings of the same inherited leaf slots.

## Boundaries

A simple transposition of the two receiver siblings is an isomorphism between the terminal states; it preserves all adjacency and all support labels under the transposition. Thus an anonymous terminal-only observer cannot read the distinction; the original two leaf identities (identified by their different starting holdings) are required. The code shows actual sensitivity and retention at fixed slots, **not** a stock downstream read, an intrinsic geometric distinction, or uniquely sourced material custody. The trigger only depends causally on presence of 4, not on delivering 4; 0 used to redirect the two writes was chosen by global cover and is not a source-owned tag. The common target, numeric priority, case launch, and physical interpretation of persistent leaf identities stay supplied. No quantum phase, physical transport, or emergence of geometry is established.
