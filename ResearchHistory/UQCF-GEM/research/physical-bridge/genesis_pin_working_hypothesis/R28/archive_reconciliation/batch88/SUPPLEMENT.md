# How much overlap, and what can another record learn?

Coordinator supplement outside the frozen Batch 88 review. These are standard distinguishability and nondisturbance controls. See [Koashi and Imoto](https://doi.org/10.1103/PhysRevA.66.022318) and the [R27 connected-overlap argument](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/MOMENT_RIGIDITY.md).

## A measurement-independent bound on hypothetical outputs

Let D be half the trace norm of ρ−σ. Across all common complete finite measurements the smallest possible shared probability mass, the sum of the smaller probability at each label, is 1−D. Indeed, one minus the shared mass equals the probability difference on the labels favoring ρ. Their effects sum to an operator between zero and identity. Its pairing with ρ−σ is at most the trace of the positive part, namely D, achieved by projecting onto the positive eigenspace and its complement. For |0⟩ and |+⟩ the difference squares to I/2, so the minimum is 1−1/√2, approximately 29.29%. This is neither the squared input overlap nor the probability that a physical event occurs.

## Keeping the input exactly unchanged

Assume a common isometry with no side information about which input was prepared. If the original subsystem stays in its original pure state, purity makes the joint output a product |ψᵢ⟩⊗|eᵢ⟩. Inner-product preservation gives ⟨ψᵢ|ψⱼ⟩ = ⟨ψᵢ|ψⱼ⟩⟨eᵢ|eⱼ⟩. Along every nonorthogonal pair the auxiliary vectors agree. Thus a connected family of such unchanged pure states leaves no information about the input label anywhere in the auxiliary system.

Mixed inputs require care. Take |0⟩⟨0| and I/2. Both the idle embedding |j⟩→|j,0⟩ and the basis-copy embedding |j⟩→|j,j⟩ preserve these two system marginals. The first leaves a constant auxiliary state. The second gives auxiliary states at trace distance 1/2. It disturbs the pure control |+⟩, whose system marginal becomes I/2. No universal cloning is implied. Both embeddings are mathematical alternatives, not derived interactions.

Run python3 controls.py for exact two-dimensional checks. The key distinctions are unchanged input states, unchanged classical labels and an unchanged auxiliary record. They are different conditions.
