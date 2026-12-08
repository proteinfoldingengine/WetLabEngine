# An exact guard can restore triple information lost by pair counts

**Result.** Fix a complete three-group cyclic core on a fixed set of k distinct labels with nonzero group sizes a,b,c. If the sizes are not all equal, its exact indexed pair co-incidence counts, **together with the lower bound that at least k−3 labels are needed to hit every triple**, uniquely determine the triple table among arbitrary simple 3-uniform tables. We need not assume another candidate is cyclic. If all three sizes are equal and at least two, the reversed core gives the same pair counts and hitting number and has different triples. Pair-only ambiguity established earlier therefore does not imply ambiguity at an exact guard boundary.

The hitting-number lower bound means that every set of four labels contains at least one triple. It is satisfied by a complete cyclic core. Candidate tables only use distinct triples, excluding full-palette padding; pair co-incidence counts pairs of **labels**, not intersections of rows. We do not assert the stock algorithm can observe the guard independently of the rows.

## Proof

Name the cycle A→B→C→A. Allowed triples are the three internal types and AAB, BBC, CCA. All remaining possibilities are the three reverse mixed types AAC, BBA, CCB and ABC. Compare the full cyclic core with any matching simple table.

Let I be the number of lost internal triples, P the number of lost directed mixed triples, Q the number of gained reverse mixed triples, and Z the number of gained ABC triples. An existing type can only lose edges because the cyclic core was complete. Pair data fix total triple count, so Q+Z=I+P. Summing the pair counts over within-group pairs gives Q=3I+P: an internal triple has three within-group pairs, a mixed one has one, and an ABC triple none. Therefore I=Z=0 and Q=P. In particular neither internal edges nor all-distinct group triples can change.

Within each individual group, the same within-pair sum now says that its number of deleted forward triples, as the doubled group, equals its number of added reverse triples as the doubled group. Write those counts d_A,d_B,d_C. Across the A,B pair cut, a lost AAB removes two A–B pair incidences and an added BBA adds two; equality gives d_A=d_B. Cycling yields one common d. If the candidate differs at all, d>0. If any group is a singleton it cannot be a doubled group, so d is zero and even the pair-only table is already unique.

Every lost AAB and every choice of a C label defines a distinct four-set of type (2,1,1). Its only old edge was that AAB. No ABC edge can have been added, and its sole other possible replacement edge is AAC on the doubled pair and C label. Each added AAC covers at most b of these threatened four-sets. Hence **at least d(c−b) of them are independent if c>b**. Cycling gives at least d(a−c) if a>c at the doubled B, and d(b−a) if b>a at the doubled C. These three families are disjoint. Their positive differences sum to max(a,b,c)−min(a,b,c). Any distinct pair-compatible simple table therefore has at least

`d · (max(a,b,c) − min(a,b,c))`

independent four-sets. Unequal sizes contradict the exact lower guard. Conversely, if a=b=c≥2, reversing every cross direction keeps within-group pair weights and cross-pair weights fixed (the cross weight is a−1 in either direction), but changes the mixed triples and retains the cyclic four-set property. When a=b=c=1 the empty cyclic core is already unique.

The uniqueness statement under exact pair counts, 0≤x_T≤1 and four-set weight ≥1 also holds for fractional candidates at unequal widths. Replace all four counts by total weight lost/gained. In the doubled-A family, summing the four-set inequalities requires c d units of newly supplied AAC weight across the family, while the added AAC weight can contribute at most b d. The other two inequalities cycle, again forcing equal sizes unless d=0. The discrete lower-bound count of independent sets is specifically for simple binary tables.

## Replay on the existing M5 stop boundary

Start with the original registered seven-label cyclic balance cases (4,2,1) and its rotations, no supplied move list. After the second actual relocation, before canonical renaming, the sizes are (3,2,2) up to rotation, and the exact core rank is four. The original generator and full verifier are unchanged. A generic exhaustive inverse from pair counts only, with no supplied groups in the inverse, enumerates all matching simple tables at these checkpoints. Pair data alone give four candidates per rotation. The three alternatives each have exactly two independent four-sets, making the counting bound sharp on these frames. Adding the exact lower guard leaves only the stock table in every rotation. The equal-size (2,2,2) reversal is an adverse control: even the exact guard does not break that ambiguity.

The stock code already verifies the intended exact rank at its event endpoints and actually reads full rows, but this theorem does **not** supply it a new pair reader or claim it implements the inverse. No autonomous launch, physical record, entropy change, or source-token provenance follows. It identifies one exact mathematical condition under which a separately supplied triple table is redundant, and one exact symmetry under which it is not.
