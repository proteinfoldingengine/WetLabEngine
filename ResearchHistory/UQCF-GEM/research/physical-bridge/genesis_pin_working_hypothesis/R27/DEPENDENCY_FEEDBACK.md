# What the redistribution constrains next

F16 · proposed Q01-R27-DEPENDENCY-FEEDBACK · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**Global dependencies can stay exactly intact. The complementary description acquires new dependencies when the number of strictly reduced distances is near its minimum.** At 14 reductions the four original inputs must appear there as two identical pairs. At 16 reductions all four can be distinct, yet they still lie on a line. Every common channel on those four outputs then rescales all six trace distances by a single factor. That factor can be one.

## What is held fixed

Use the [archived seven-ray comparison](OVERLAP_COST.md). The original four rays determine three intersection rays without increasing their occupied span. No independent preparation of those three is inferred. For any common isometry with complementary marginals N and E, let m count the strictly reduced half trace distances in N among all 21 input pairs. Assume E distinguishes at least two of the original four. Count only the four original outputs σᵢ = E(Pᵢ) in the last two columns below. Distinct means unequal density matrices, not perfect single-shot identification.

| Reductions m | Maximum distinct outputs | Maximum affine dimension |
|---|---:|---:|
| Below 14 | No original signal | No original signal |
| 14 | 2, in equal pairs | 1 |
| 15 | 3 | 1 |
| 16 | 4 | 1 |
| 17 | 4 | 2 |
| 19 | 4 | 3 |

The upper bound at 17 also holds at 18. The table lists the first count at which each capacity is attainable. The calculation establishes minimum costs for the indicated capacities. It does not require minimizing anything physically. All counts use the exact archived complex geometry and exact equality of trace distances.

## Three different senses of dependence

1. A common isometry preserves every vector dependence, its converse and all global overlaps. There is no global rearrangement of these dependencies.
2. A marginal generally gives mixed states. Their density matrices have a different linear structure from the input vectors. Every input density-matrix relation survives any linear channel. New relations appear precisely when the channel has a nonzero kernel on their span. For example, the seven input projectors have rank six as a family and satisfy 36(P₀+P₁+P₂+P₃) = 10P₄+3P₅+131P₆. The original four projectors are linearly independent.
3. The witnesses below keep N injective on the entire input operator space even at the minimum 14 losses. Thus losing distinguishability does not require any new linear dependence in N. In E the same 14 losses force two pair equalities among the four original outputs. The original vector circuits cannot simply be reused as mixed-state circuits.

Without a bound on m even both marginals can be injective. Take the isometry ψ ↦ (ψ ⊗ b + b ⊗ ψ)/√2 with b a blank orthogonal to the input space in each copy. Each marginal maps X to X/2 ⊕ tr(X)/2. Every nonzero distance halves on both sides, while both preserve all linear dependencies in both directions. This is a counterexample to unconditional necessity, not a proposed mechanism.

## Why the new constraint matters

If the four σᵢ lie on a line and are not all equal, write σᵢ = σ₀ + tᵢ Z for a fixed nonzero traceless Hermitian Z and real tᵢ. For any one common quantum channel L on this description,

    D(Lσᵢ,Lσⱼ) = κ D(σᵢ,σⱼ),     κ = ‖L(Z)‖₁ / ‖Z‖₁ ∈ [0,1].

The equality follows by linearity and trace-distance contraction. A strict decrease of one nonzero distance forces the same fractional decrease of every other nonzero distance. At 14 losses equivalence classes have sizes two and two. At 16 with four different states, all six distances are tied to one scale. Neither a channel nor a strict decrease is compulsory. The statement concerns a common channel on E alone. Access to N or correlations with it changes the hypotheses.

## Exact finite certificate

The [previous proof](OVERLAP_COST.md) gives two real homogeneous constraints per preserved pair on Y = D H D, where D = diag(8,√3,√5) and H = E*(B) for arbitrary Hermitian B. For each set S of preserved edges let U be their common real nullspace. Use the four-column evaluation matrix whose rows, one per basis element Y of U, are

    (Vᵢ† Y Vᵢ / 72) for i = 0,…,3,

where V is the seven-column array in the preceding proof. Equal columns force corresponding σᵢ to be identical, since all Hermitian tests agree. The rank bounds the operator rank of the output family by duality. The constant row is present and all states have trace one, so subtract one for affine dimension. At 14 losses any nonconstant solution has precisely the two equal pairs indicated by the allowed column partition.

The [verifier](dependency_feedback.py) imports the preceding modular closure enumeration. A nonconstant complementary output requires constraint rank below eight. Thus it suffices to examine subsets of the 2017 proper modular closures. For seven preserved pairs only 226 candidates survive this filter. Exact integer nullspaces leave 210 forcing all four outputs equal and 16 permitting two pairs. For six, five, four, three and two preserved edges the corresponding candidate counts are 681, 1894, 3449, 1330 and 210. Each calculation is over the rationals after clearing denominators. These are candidate sets, not necessarily exact achievable preservation patterns.

## Attainment without a physical selection premise

For each exhibited preserved set, take a rational basis of U. Turn its real coordinates into Hermitian Y by halving the two off-diagonal coordinates of each entry as in the verifier. For each basis element α choose a positive scale cα with D² ± Yα/cα positive definite. For k basis elements the 2k effects

    (I ± D⁻¹YαD⁻¹/cα)/(2k)

sum to identity. Use the square root of each effect on the input, with matching orthogonal labels in the two factors. N keeps the branch and residual state. E is diagonal with the branch probabilities. Their sums and differences implement the constant row and all evaluation rows. Each N branch is invertible before normalization, so N is injective. Each pair is preserved exactly when all its residuals vanish, by the [contrast criterion](DIRECTION_RECOVERY.md). The script checks the exact preservation set and output rank for each witness at 14, 15, 16, 17 and 19 reductions.

The diagonal complementary examples can even be embedded by copying each basis label coherently to two outputs. Each marginal then retains the original diagonal states and all their distances. This rules out a compulsory further decrease solely from another part carrying the same signal.

Run dependency_feedback.py with overlap_cost.py in the same directory using Python and SymPy, assertions enabled. Compare the [exact replay](DEPENDENCY_FEEDBACK_REPLAY.txt). This is a static calculation conditional on comparing complementary descriptions. No physical split, preparation, occurrence or autonomous feedback is derived.
