# Equal carrier states can coexist with exact logical recovery

F16 / Q02-R28-CARRIER-ASSOCIATIONS · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/2f27b67ced5f35b91c69c8cb6d8d0eeb8e2642a3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CARRIER_ASSOCIATIONS_SCOPE.md) · [Source](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L38-L53) · [Baseline §5.6.26](https://github.com/proteinfoldingengine/WetLabEngine/blob/fe2e5e586186a72ebfc45bd1bc4e7c84c754796d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSELECTED_OCCUPANCY.md) · [Exact checks](carrier_associations.py) · [Replay](CARRIER_ASSOCIATIONS_REPLAY.txt)

## What is distinct?

Distinguish global logical states, pointer labels, and the conditional carrier density associated with each occupied label. The last means the normalized diagonal block of a joint state in the existing pointer basis. This is a mathematical comparison, with no actual readout assumed. Without a specified carrier or such a correspondence, global identity alone supplies no preferred local representation. Even an arbitrary family of logical states tensored with the same pure state preserves all logical distinctions and has a constant marginal. The harder question is whether the original pointer relationships exclude that freedom.

## Full pointer data for all inputs

Before the pointer cut, the [archived code](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L38-L53) uses a three-by-two isometry U onto n⊥, n=(√3,√2,√6)/√11. In orthonormal coordinates z,x,u the attached unit vectors are t₁=(z+x)/√2, t₂=(z+x+u)/√3 and t₃=z. Put B=UσU† for a logical input σ, Gᵢⱼ=⟨tᵢ|tⱼ⟩. The raw joint blocks are Bᵢⱼ |tᵢ⟩⟨tⱼ|. The complete pointer output is

    Λ(σ)ᵢⱼ = Bᵢⱼ Gⱼᵢ.

G is real, positive definite, with determinant 1/6. The settled example in §5.6.26 matches the diagonal but generally changes coherences. The next construction matches all of Λ.

## Counterexample on the same output spaces

Set τ=([z]+[x])/2 on the original three-dimensional carrier, with [t]=|t⟩⟨t|. For any of the three real unit vectors t, let V(t) act as t_z Z+t_x X+t_u Y on span(z,x), using the three Pauli matrices, and as identity on u. These are unitary. Their normalized trace products on that plane equal the Gram entries. Define the block diagonal C with blocks V(tᵢ) and the channel

    E(σ)=C (B ⊗ τ) C†.

Tracing the carrier yields exactly Λ(σ) on every input, including correlations with untouched references by linearity. Every diagonal block is Bᵢᵢ τ. Thus all occupied labels have **the same conditional carrier density τ**. The whole carrier marginal is constant across logical inputs. Yet undoing C, discarding the fixed factor and decoding U recovers σ exactly. A positive trace-preserving decoder on arbitrary pointer states D is U†DU + Tr([n]D)I₂/2. The logical distinctions remain in the pointer together with its correlations. The pointer alone need not preserve them.

This construction uses mixed ancillary randomness of rank two in the existing carrier. It does not require a larger output dimension. It changes joint purity and spectrum relative to the raw isometry. It is a comparison channel, not a claim of an archived action. Its designated second loss is zero, while J=1/2 and the other two losses remain positive.

## A sharp boundary for pure outputs

If a joint output is pure, write it as Σ |i⟩⊗vᵢ. For occupied labels i,j and pointer density D,

    |⟨vᵢ/‖vᵢ‖ | vⱼ/‖vⱼ‖⟩|² = |Dᵢⱼ|²/(Dᵢᵢ Dⱼⱼ).

For pure logical inputs with the given pointer channel this equals |Gᵢⱼ|², which is strictly below one for every pair. Even the sign of the corresponding two-by-two principal determinant suffices to certify distinction in a pure joint state. Thus a rank-one joint output cannot reproduce the equal-tag example on such an input. Rank two suffices, as E demonstrates. This compares output ranks for pure inputs, not implementation costs. Purity is an added premise.

## Occupancy without specifying the raw encoding

Surprisingly, complete silence still fails under weaker conditions than the original raw isometry. Keep the archived pointer channel Λ, its logical input space, and a fixed carrier with **one-dimensional** common silent space span(z). Allow any common quantum channel to the pointer and carrier that realizes Λ and sends every orthogonal pure input pair to perfectly distinguishable joint outputs. Perfect recovery suffices. We do not require the specific raw encoding, its pure tags or its spectra.

For label i the input effect is U†[i]U of rank one. In any Kraus representation the label-i rows Lᵢₖ to the carrier satisfy Σₖ Lᵢₖ†Lᵢₖ=U†[i]U. Each row annihilates that effect's kernel by positivity. Therefore Lᵢₖ=|vᵢₖ⟩⟨i|U, and the i-th diagonal output block is Bᵢᵢ τᵢ with τᵢ=Σₖ[vᵢₖ] independent of σ and trace one (here the outer products use unnormalized vectors).

Suppose a pure logical input is completely silent. Its joint output must be D⊗[z], D=Λ(σ), because the carrier marginal is pure. On its occupied label set S, D is a diagonal rescaling of the positive definite Gram matrix, so its support is the **entire** coordinate subspace on S. Every occupied τᵢ must equal [z]. An orthogonal logical partner occupies at least one common label since every nonzero vector in n⊥ has at least two nonzero coordinates among three. That shared label gives the partner strictly positive weight inside the first joint support. This contradicts perfect distinguishability. A silent mixed input would have a silent pure component by positivity. Hence **every input has J>0**, even when the conditional tags all coincide.

Only the support pattern of D, the rank-one label effects and the shared-label property entered the proof. Without joint distinguishability, Λ(σ)⊗[z] is silent. Without pointer coherences the settled encoding suffices. With a second silent direction, locate the rank-two τ and its Pauli actions wholly in the silent space, preserving Λ and recovery while making all three losses vanish. None of these conditions is derived from distinctness alone. No physical event follows.

## Context

The Pauli realization is an instance of representing real correlation matrices by tracial unitary products, see [Dykema and Juschenko](https://arxiv.org/abs/0901.0288). The mixed auxiliary state and reversible encoding use a standard channel construction, see [Nayak and Sen](https://arxiv.org/abs/quant-ph/0605041). This is not a universal masking claim: the pointer output varies with the input. The application to this particular pointer channel and its shared-label support obstruction is the result under study. No priority claim or empirical validation is made.