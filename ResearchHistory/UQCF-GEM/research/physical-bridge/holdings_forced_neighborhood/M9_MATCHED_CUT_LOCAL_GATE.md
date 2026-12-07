# M9: the same derived cut either triggers repair or does not

This finite construction uses original v16.54 M9, its stored M6 guard/clip path, and the already-bound, immutable v16.53 clearance. It is a constructed off-universe witness verified by the archived checker, not an original archived case. It addresses a new distinction: **at the same parent deletion, with the full surrounding state equal after source reset, the receiver itself decides whether to repair from which labels its leaves actually hold. No ordered tie is present at this decision.** The earlier M6 shadow still uses the stock numerical order, and the case launch, width floors and target remain supplied.

## Fixed case

Use k=9, h=2, q=3, N=4, width floors 2, shift4, no reversal. Root rows are numbered from zero and encoded as bit masks. Start `[43,39,Z,24,40,192,192,194]` with Z=21 (has 4) vs Z=5 (lacks 4) at source row 2 only. Identical target `[9,53,33,25,258,200,192,192]`. All initial leaf records agree. Receiver is parent row 4 (nested node 13) with leaf slots 14 and 15, initially singletons {3} and {5}. Guard ordering is identity. Both raw receiver trajectories run through {3,5}, {1,3,5}, {1,3,5,8}, {1,5,8}, {1,8}; label 0 never occurs in the raw receiver row.

In missing-4 arm, at the first post-3-cut raw frame, receiver {1,5,8}, source {0,2}, reference row 3={3,4}, and dummy pair {6,7} are disjoint, forcing rank four; {0,1,3,6} attains it. In the with-4 arm {1,4,6} covers that frame. Exact checked rank-four raw intervals are 7–13 (with 4) versus 3–12 (without 4), zero based. Every maximum-layer frame in either interval has least minimum cover {0,1,3,6}. The original shadow therefore puts 0 wherever 1 occurs, and its union joins insert 0 before the early receiver cut of 3 in only the missing-4 arm. The same selector puts 0 into the with-4 receiver **later**, after both original active holdings have cleared. This difference in arrival relative to the early cut establishes the different receiver active sets.

## The decision after source reset

With 4, the inherited active clearances so far were 3→1 then 5→8. Without 4 they were 3→0 and 5→1. Later M6 clip trajectories reach the exact same entire parent table with source {0,5}, before the last native parent deletion:

`[{0,3},{0,2,4,5},{0,5},{0,3,4},{0,1,8},{3,6,7},{6,7},{6,7}]`.

The entire nested table also agrees outside leaf slots 14 and 15. Both actual last parent edges delete 0 from {0,1,8}. This specific cut is not in either raw receiver command sequence or its initial or target support: the original clipping path now removes the temporary shadow membership. M9 computes the active set from its own descendant holdings. A has {1,8}: the guard `x in active` is false, so no clearance. B has {0,1}: it is true and the spare set is exactly {8}, so M9 invokes the original clearance to add 8 at leaf 14, discard old 0 there, and only then remove 0 from the parent. Those are actual nested path frames. At that matched edge no choice among labels or leaves is needed: one currently active holder triggers, and there is exactly one spare. This does not make the earlier clip or the generation of that edge priority-free.

## Anonymous distinction and endpoint

Before the matched cut, the sorted histogram of nonzero singleton leaf multiplicities is (1,1,1,1,1,2,3,3,3) vs (1,1,1,1,2,3,3,4); in particular 9 vs 8 distinct labels occur on the leaves. The full nested states cannot be related by a simultaneous label permutation and arbitrary tree automorphism. This histogram is a diagnostic; the existing consumer does **not** read it. It reads the actual deletion/active-incidence relation. Isolated receiver tables without the designated incoming cut or exterior holdings can be exchanged by local renaming; the physical interpretation of the common cut/reference is not derived here.

The complete terminal states differ only by the same two sibling leaves swapping labels 1 and 8. Thus the anonymous difference is actually consumed by the matched conditional repair, not a permanent anonymous record. The original exact verifier checks all produced paths and rejects deleting the actual clearance from its certificate. No quantitative grade or original source role 4 is delivered. No autonomous physical invocation, fundamental clock, or quantum coherence is established. The case was found in exploratory variation and permutation of an earlier fixture, then frozen for exact verification rather than described as a preregistered discovery.
