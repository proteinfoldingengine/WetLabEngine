# Why at least one other member must distinguish the alternatives

## First fix the common comparison

For a finite family of pure states Pᵢ = |i⟩⟨i|, let M = ∑ wᵢPᵢ minimize purity p = Tr M² over the convex hull. The matrix is unique by strict convexity, though its weights can be nonunique. Fix any minimizing weights and call a label active if wᵢ > 0. No physical minimization or preparation is assumed. First variation towards each member and averaging give

    aᵢ = Tr(PᵢM) ≥ p, with equality on the active set.
    vᵢ = Tr(PᵢM²) − aᵢ² = ‖[Pᵢ,M]‖²_F / 2.
    ∑ wᵢ vᵢ = V = Tr M³ − p².

The last two identities use purity of the members. By [the center test](../intrinsic_center/PROOF.md), V > 0 exactly when the maximally mixed state on their joint support is outside the hull. The new question is whether a positive vᵢ can be confined to i.

## A comparison using only existing relationships

In the decomposition into the ray Pᵢ and its orthogonal complement the off-diagonal part of M is

    Bᵢ = [Pᵢ,[Pᵢ,M]] = PᵢM + MPᵢ − 2aᵢ Pᵢ.
    Sᵢⱼ = Tr(PⱼBᵢ) = ⟨[Pᵢ,M],[Pᵢ,Pⱼ]⟩_F
        = 2 ∑ₖ wₖ (Re Tr(PₖPᵢPⱼ) − Tr(PᵢPₖ) Tr(PᵢPⱼ)).

The Frobenius inner product is Tr(X†Y). Bᵢ is the unique off-diagonal part for this decomposition. The last line evaluates the score without introducing a new physical state or executing an operation. Neither this choice of diagnostic nor its sign convention is a law of nature. Cyclicity gives

    Sᵢᵢ = 0,       ∑ⱼ wⱼ Sᵢⱼ = Tr(MBᵢ) = ‖[Pᵢ,M]‖²_F = 2vᵢ.

For EVERY i with vᵢ > 0, wᵢ < 1. Averaging over the remaining weight guarantees an active j ≠ i with

    Sᵢⱼ ≥ 2vᵢ/(1−wᵢ) > 0.

The commutator inner product rules out identical or orthogonal rays. In fact ‖[Pᵢ,Pⱼ]‖_F ≥ ‖[Pᵢ,M]‖_F/(1−wᵢ) for this j by Cauchy–Schwarz. To reverse the roles, cyclicity and conjugation make the real triple trace symmetric, giving

    Sⱼᵢ − Sᵢⱼ = 2(aᵢ−aⱼ) Tr(PᵢPⱼ) ≥ 0.

Here aⱼ = p. This also covers an incompatible zero-weight i. If both are active their raw scores agree. These are statements about every minimizing representation, although which partner satisfies a weight-dependent bound can vary. M and all scores are independent of the representation.

## Translate the score into two overlaps

Put δᵢ = (M−aᵢI)|i⟩. This vector is orthogonal to |i⟩ with squared norm vᵢ, and Bᵢ = |i⟩⟨δᵢ| + |δᵢ⟩⟨i|. For vᵢ > 0 its nonzero eigenvalues are ±√vᵢ with eigenrays

    (|i⟩ ± δᵢ/√vᵢ)/√2.

A ray phase changes neither projector. Define Fᵢ = sign Bᵢ by spectral calculus, sign(0) = 0. The excess overlap of j on the positive ray over the negative ray is

    Δᵢⱼ = Tr(PⱼFᵢ) = Sᵢⱼ/√vᵢ.

For vᵢ = 0 put the whole row equal to zero. At positive vᵢ the reference itself has equal overlaps 1/2. The guaranteed partner has Δᵢⱼ ≥ 2√vᵢ/(1−wᵢ) and Δⱼᵢ > 0. The reverse comparison uses j's own eigenrays. The subscripts identify roles in a calculation, with no order in time. The spectrum is intrinsic to this diagnostic and need never be measured.

## Two sharp bounds

Assume V > 0 and m active labels. Then m ≥ 2. Summing over active unequal pairs with weights wᵢwⱼ gives 2V. Their total weight is 1−∑ wᵢ², hence

    max Sᵢⱼ ≥ 2V/(1−∑ wᵢ²) ≥ 2mV/(m−1).

For active pairs of positive score define D = max √(Δᵢⱼ Δⱼᵢ). By symmetry Sᵢⱼ ≤ D(vᵢvⱼ)^(1/4), also true for zero or negative entries. With xᵢ = wᵢ vᵢ^(1/4),

    2V ≤ D[(∑ xᵢ)² − ∑ xᵢ²] ≤ D(1−1/m)(∑ xᵢ)² ≤ D(1−1/m)√V.

The last two steps use Cauchy–Schwarz and concavity of the fourth root. Thus

    D ≥ 2m√V/(m−1).

This bounds the geometric mean on some pair. It does not give this same floor for both entries separately. For real unit vectors with inner products G₁₂ = G₁₃ = 1/2 and G₂₃ = 3/4, the Gram determinant is 5/16. Weights (17,12,12)/41 give aᵢ = p = 23/41, V = 4140/68921 and all off-diagonal S = 15/82. Every pair has smaller squared gap 15/29 < 9V. The larger squared gap on pairs 12 and 13 is 5/8.

For equality at every m ≥ 2 take |i⟩ = √r e₀ + √(1−r) eᵢ in an orthonormal basis, 0 < r < 1. The pair trace matrix is (1−r²)I + r²11ᵀ so the minimizing weights are uniform. The nonzero spectrum of M is λ = (1+(m−1)r)/m once and (1−r)/m repeated m−1 times, from the vector Gram matrix divided by m. Hence V = r²λ(1−λ). Permutation symmetry makes all vᵢ = V and all off-diagonal S equal. Both bounds attain equality. H has this Gram matrix for m = 3, r = 1/2.
