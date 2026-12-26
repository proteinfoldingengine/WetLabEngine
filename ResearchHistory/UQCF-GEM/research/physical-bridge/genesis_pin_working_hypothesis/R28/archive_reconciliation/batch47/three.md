# Can a third record recover a distinction lost to phase drift?

**New deduction during recovery.** For two occupied records in the archived model, a phase slip of 120° can make settlement and continuation indistinguishable to a reader who lacks the common frame. With three occupied records, a fixed joint test beats guessing for every phase slip **if the same increment repeats within a history**. No single error-free test has a positive guaranteed settlement rate over every increment.

| Drift allowed in the comparison | Optimal worst-case balanced accuracy |
| --- | ---: |
| One repeated increment within each history, possibly different between alternatives | ½ + √3 / [8(1 + 4√3)] ≈ 52.7308% |
| One repeated increment shared by both alternatives | 515/976 ≈ 52.7664% |
| Arbitrarily varying increments between successive writes | ½ |

The first two values differ because a common drift is a stronger assumption. The uncertainty sets are mathematical tests. They give no distribution of physical drift.

## Records and test

Use the tag order (1, 3, 4) with A = (1, −1, 0)/√2, B = (1, 0, 1)/√2 and D = diag(1, exp(iψ), exp(iφ)). Take three copies of the archived stopped writer on quiet x, with relative record rotations I, D, D² and no intervening mixer. Each occupied write maps x to the sum of B paired with x and A paired with z, each divided by √2, before that write's phase rotation. A subsequent occupied write annihilates z. Projecting onto occupancy on all three writes leaves the conditional record alternatives

    settlement    B ⊗ DB ⊗ D²A
    continuation  B ⊗ DB ⊗ D²B.

Each alternative has weight 1/8 per initial input. The calculation conditions on occupancy and asks for the final carrier alternative from the three records alone. An arbitrary unknown common U(3) rotates all three factors together. Their ordered tensor positions and joint access are supplied.

For a binary effect F, output “settlement” on acceptance. With equal conditional priors the balanced accuracy is ½ plus half the difference between acceptance on settlement and continuation. We maximize its minimum over the allowed phases and common frame. Within a history, ψ can take any value. It drops out of the comparisons below.

## Six overlap tests

Let Sᵢⱼ exchange two record positions. Write P₊ and P₋ for the fully symmetric and antisymmetric projectors, and Pₘ = I − P₊ − P₋. Their ranks are 10, 1 and 16. Set t = cos²(φ/2) and q = (2t − 1)².

A swap expectation on a product equals the squared overlap of the corresponding rays. The expectations of the two three-cycles are the triple overlap and its conjugate. They have the same real part. Direct substitution gives

| Expectation | Settlement | Continuation |
| --- | ---: | ---: |
| S₁₂ | t | t |
| S₂₃ | 1/4 | t |
| S₁₃ | 1/4 | q |
| Real part of either cycle | t/4 | t(2t − 1) |
| P₊ | (1 + t)/4 | (1 − 2t + 4t²)/3 |
| P₋ | (1 − t)/12 | 0 |

The last two rows follow by averaging the six permutations with all positive signs or with the permutation signs. In the upper bounds, average each chosen phase and its negative equally so that the imaginary part vanishes.

## Separate increments across alternatives

Let L = (S₁₂ − S₂₃)/√3. It vanishes on both fully symmetric and antisymmetric spaces, and L² = Pₘ by multiplying permutations. Its two nonzero eigenvalues are ±1, each with multiplicity eight, since its trace vanishes. Define

    b = 1/(1 + 4√3)
    F = P₋ + b(I − P₋ + L).

The eigenvalues of F are 1, b, 0 and 2b, all in [0,1]. Continuation has acceptance b for every t. Settlement has acceptance

    b + (1 − b)(1 − t)/12 + b(t − 1/4)/√3 = b + (1 − b)/16.

Thus even if the two alternatives have different drifts, the acceptance difference is always δ = (1 − b)/16. This gives the first accuracy in the table.

### Why no test improves the guarantee

For an upper bound, the worst case cannot be better than the average over any legal choice of cases. Use the following distribution solely as a proof device. Set

    u = (1 + √3)/(1 + 4√3),    δ = (1 − u)/12.

Take settlement at t = u. For continuation use t = 0, 1/2, 1 with probabilities 11(1 − u)/24, (8 + u)/12, (3u − 1)/8 respectively. They are nonnegative and sum to one. Average opposite phases and apply the same uniformly random common frame to all three positions. The same frame may be used in both alternatives.

Let Δ be the difference of the two averaged density operators and T = (L² − L)/2, the rank-eight projector onto the eigenvalue −1 of L. Then

    Δ = δ(P₋ − T/8).

Here is a direct way to verify the identity. By Schur–Weyl duality, operators invariant under every common U(3) rotation on three copies are in the linear span of the six permutations. Both sides are invariant. Their traces against the permutations therefore determine them uniquely. In order I, S₁₂, S₂₃, S₁₃ and the two three-cycles, the overlap table with the above weights gives

    δ × (0, −1 + √3/2, −1 − √3/2, −1, 3/2, 3/2).

The right side gives the same traces by expanding T and using Tr(permutation) = 3 raised to the number of cycles, counting fixed points. For every 0 ≤ F ≤ I, Tr(FΔ) ≤ δ, since T is positive and P₋ has rank one. This matches the achievable difference.

## If the drift must be the same in both alternatives

The preceding adversarial mixture uses different drifts on the two arms. It cannot bound the more restrictive comparison. The following effect and matching common distribution close this case too.

    K = −Pₘ(65 S₂₃ + 56 S₁₃)/61
    Fsame = P₋ + (54/61) P₊ + (Pₘ + K)/2.

The sum of the two three-cycles equals −I on the mixed space, as follows by expanding P₊ + P₋. Thus K² = Pₘ since 65² − 65·56 + 56² = 61². Its trace vanishes, so its nonzero eigenvalues ±1 each occur eight times. In particular, Fsame is a valid effect.

Write x = t − 1/4, y = q − 1/4, h = (1 − t)/12 and a = h − (x + y)/3. Here h and a are the differences on P₋ and P₊. For Fsame the acceptance difference is

    h + (54/61)a − (h + a)/2 + [65x + 56y + 121(a − h)]/122
      = (54/61)h + (9/122)x
      = 27/488.

For the upper bound choose the **same** t on both arms, with t = 0, 1/2, 1 having probabilities 475/1464, 986/1464, 3/1464. Average opposite phases and common frames as above. Then the means of x, y, h, a are 65/732, 56/732, 121/2196, 0. Put H = 121/2196. The same six-trace check gives

    Δsame = H P₋ + (−H Pₘ + K/18)/16.

For clarity, the six traces in the previous order are 0, 0, −65/732, −56/732, 3H/2 and 3H/2. The positive eigenvalues occur on P₋ and the +1 space of K, since 1/18 > H. Their sum is H + (1/18 − H)/2 = 27/488. This bounds the acceptance difference of every effect and gives optimal accuracy 515/976. The two optimal values are strictly different, so a common distribution cannot give the first, smaller upper bound.

## Which conclusions fail without the hypotheses?

**No guaranteed error-free signal.** At t = 1/2 the continuation ensemble averaged over the common frame has full support on the symmetric and mixed spaces. In fact it equals P₊/30 + (2Pₘ/3 − PₘS₁₃/3)/16, verifiable by the six traces. A positive effect giving no false settlement for all drifts and frames must therefore live entirely on P₋. At t = 1 the settled state has zero antisymmetric weight. Hence every such error-free effect has worst-case success zero on settlement. At the two-record blind angle of 120°, P₋ alone does certify settlement at rate 1/16 on settled occupied histories.

**Arbitrary changes between writes.** Allow the first two records to be identical B and apply a 120° relative phase on the final B. The resulting continuation triple and the settled triple have the same Gram matrix after adjusting the final ray's overall phase. A common-frame average makes the two record states identical. This defeats any guaranteed advantage, even if the phase schedule is common to the two alternatives.

The repeated increment is a new calibration assumption. The calculation derives neither the delivery of three coherent records to one comparator nor the occurrence or order of the writes.
