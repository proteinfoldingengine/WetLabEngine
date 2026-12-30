# If the whole pure state has two parts, what cannot be hidden?

This is a different quantifier and a wider set of comparisons. Assume an existing, exhaustive bipartition A ⊗ B of a pure realization. For one incompatible reference write u = uᵢ and t = tᵢ as in [SPAN.md](SPAN.md). The following three signed differences are the Pauli axes on their plane, zero outside it.

    X = |u⟩⟨t| + |t⟩⟨u| = Fᵢ
    Y = i(|t⟩⟨u| − |u⟩⟨t|)
    Z = |u⟩⟨u| − |t⟩⟨t|

Only X is the previous reciprocal test. Each operator is the difference of its two eigenray projectors at ±1. Its gap on part A is D_A(T) = ½‖Tr_B T‖₁, similarly on B. These are properties of restricted states. There is no assumption that an axis is selected, a comparison is performed or an outcome is stored.

## A sharp constraint

    D_A(Z) + D_B(X) + D_B(Y) ≥ 1.

Put L = Tr_A |u⟩⟨t|. Since 2L = Tr_A(X+iY), the last two terms sum to at least ‖L‖₁. This norm equals the root fidelity of the two A marginals ρ,σ of u,t. For coefficient matrices U,T with row index A and column index B, the marginals are UU†, TT† and L is the transpose of T†U. Polar decomposition therefore gives ‖L‖₁ = ‖√σ√ρ‖₁. The lower [Fuchs–van de Graaf bound](https://arxiv.org/abs/quant-ph/9712042) gives ‖√σ√ρ‖₁ ≥ 1−D_A(Z). This proves the claim.

Exchanging the two parts and rotating the orthonormal basis of the plane gives all axis permutations, with immaterial signs. At least one of the six gaps is ≥ 1/3. If both X gaps vanish, some Y or Z gap is ≥ 1/2. Neither claim forces X to be visible in a part. The hypothesis must include both complementary parts. Two arbitrary fragments with an unexamined remainder are insufficient.

## Equality and controls

**One third.** On the reference plane use six orthonormal labels |k,r⟩ on each part for k = X,Y,Z and r = ±1. Let fₖᵣ be the unit eigenray vector of the corresponding axis at eigenvalue r. Define

    Jψ = (1/√3) ∑ₖ,ᵣ ⟨fₖᵣ|ψ⟩ |k,r⟩_A |k,r⟩_B.

Each basis resolves the plane identity. Thus J is an isometry and each marginal carries the same diagonal weights |⟨fₖᵣ|ψ⟩|²/3. For an eigenpair of one axis, only the two matching labels differ, giving distance 1/3 on both sides. The plane can be that of two distinct nonorthogonal qubit inputs. No ancillary remainder is needed.

**Zero on the original X.** For H all uᵢ and tᵢ = eᵢ are real. Send a coordinate vector x to

    [(x₁ I + i x₂ σₓ + i x₃ σ_z) ⊗ I] (|00⟩+|11⟩)/√2.

The three images of the basis are orthonormal, hence the extension is complex-linear and isometric. For any real unit x the matrix in parentheses is unitary by Pauli anticommutation. Both marginals are I₂/2 for every original H ray and every real alternative. This is an application of [real-state masking](https://arxiv.org/abs/2010.07843). Each side has gaps (X,Y,Z) = (0,1,0), since the inequality forces Y to have unit gap. Both the label and X distinctions can be entirely in correlations.

**One half when X vanishes.** The two-factor repetition example in [THRESHOLD.md](THRESHOLD.md) gives (0,0,1) on each side for every H reference. Combine the two isometries with amplitudes 1/√2 in mutually orthogonal local blocks on both A and B. Each marginal becomes a direct sum with weights 1/2, so the distances average. Both parts have (0,1/2,1/2) for all three references at once. The coefficient 1/2 cannot be improved even for H.

## Interpretation

A physical division into complementary parts, if present, makes at least one of these three comparisons visible somewhere. The proof neither creates that division nor guarantees that the given preparations carry the extra comparison as an actual classical record. The example can remain completely stationary, preserving all global information. No physical initiation follows.
