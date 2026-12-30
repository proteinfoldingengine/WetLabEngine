# A lower bound on local contrast from closed overlap phases

F16/Q02-R28-CYCLE-CONTRAST-FLOOR. Conditional theorem, exact fixed controls, independent review pending. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/47aebfa9ea23a69e4c3fa0523c0b9cd597844bef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cycle_contrast_floor/SCOPE.md). Builds on §4.19.11.7 [review 8053742696](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8053742696). No claimed empirical occurrence.

## Statement

Supply finite complex QM, normalized pure vectors in C4, positive finite weights p_i summing to one, and the class of every mathematical C2 by C2 factorization. Put M = sum p_i P_i, P_i = |v_i><v_i| and λ = ||M||∞ (an upper bound also suffices). For k ≥ 3 define Xi_k as the mean under k independently drawn labels of (Im Tr(P_i1 ... P_ik))². Each draw is a term in a weighted sum; there is no time or sampling operation in the physical model. Repeated labels are allowed. The trace is the closed product of overlaps. Xi_k is unchanged under ray rephasing, common unitary coordinates, and simultaneous relabeling of rays and weights.

For either factor S in **every** factorization let μ_S be the mean of D(ρ_i,S,ρ_j,S)² for two independently weighted labels, D = ½||ρ−σ||₁, and let b_S be the Bloch vector of the reduced mean. Then

    μ_S ≥ max(0, Xi_k/(k² λ^(k−1)) − ||b_S||²/2)
        ≥ max(0, Xi_k/(k² λ^(k−1)) − min(1,4λ−1)²/2).

The final bound contains no chosen partition. For M=I₄/4 any nonreal closed product has positive Xi for its length and gives the common lower bound 4^(k−1) Xi_k/k². A tight mean suffices; irreducible transitive symmetry is unnecessary. Approximate tightness also suffices with the explicit penalty shown. The bound does not assert the same extremizing labels on both sides, a positive difference for all pairs of labels, sharpness, a selected partition, or an actual comparison.

## Proof

Fix an arbitrary pair of factors for the proof. Let C=(J⊗J)K be the tensor spin-flip conjugation, J=XZ and K coordinate conjugation. The concurrence c_i=|<C v_i,v_i>| satisfies c_i²=4 det ρ_i,S=1−||b_i,S||² by the two Schmidt eigenvalues. For Δ_i=P_i−C P_i C⁻¹, Tr Δ_i²=2(1−c_i²). The identity D²=||b_i,S−b_j,S||²/4 gives 2μ_S=E(1−c_i²)−||b_S||². Thus E Tr Δ_i²=4μ_S+2||b_S||², valid for either factor.

Write T=Tr(P_i1 ... P_ik). Replacing all projectors by their C-conjugates gives the complex conjugate of T. Telescope T−conj(T) by replacing one projector at a time; cyclically put each resulting Δ first. The other k−1 pure projectors have independent labels and each has mean either M or CMC⁻¹, both bounded by λI. For such a term with other unit vectors w₂,...,w_k, its squared modulus is

    |<w_k,Δw₂>|² × ∏_(j=2)^(k−1) |<w_j,w_(j+1)>|².

For k=3 or larger discard the last overlap factor (at most one). When k≥4, integrate w_(k−1), w_(k−2), ..., w₃ successively. Each chain overlap contributes a factor at most λ, uniformly in the retained neighboring vector. The two independent endpoints then satisfy E|<w_k,Δw₂>|² ≤ λ² Tr Δ², by evaluating the two means under their operator upper bounds. Hence every telescoping term has squared L² norm at most λ^(k−1) E Tr Δ². By the L² triangle inequality,

    4 Xi_k = ||T−conj(T)||₂² ≤ k² λ^(k−1) (4 μ_S + 2 ||b_S||²).

Finally M≤λI implies either reduced mean ≤2λI₂. Its largest eigenvalue is (1+||b_S||)/2; positivity and trace one give ||b_S||≤min(1,4λ−1). No premise requires Δ_i to be a physical operation. All inequalities hold for any pair of factors.

## Exact controls and assumption audit

[Verifier](verify.py) and [replay](REPLAY.txt), Python 3.12 / SymPy 1.14 and exact rational/Gaussian-integer arithmetic. Two normal runs matched. A tight orthonormal Bell basis yields zero witness and two silent reductions. The 16-ray complex Pauli stock has 1,920 nonreal ordered triangles and a positive bound. Permuting rays, applying individual phases and a common unitary preserves the weighted witness. A computational basis union the 4-point Fourier basis is tight and has no nonreal 3-cycle, but 128 nonreal ordered 4-cycles. Its Xi₄=1/8192 gives floor 1/2048 per side independent of partition. With weights changed by mixing 1/200 of one computational ray into this uniform ensemble, λ=203/800 and the prescribed universal floor is 149542207/421980160000 > 0. Group transitivity of weighted states and exact tightness are absent. The rank-two nonspanning review example has two fixed nonmaximal marginals despite Xi₃=1/128; dropping the mean penalty would falsely give 1/648. This rejects a stronger statement without the mean correction. Identity preserves every supplied projector, every loop, and both mathematical contrasts, leaving stationarity admissible.

## Source comparison and next test

[PR365](https://github.com/proteinfoldingengine/WetLabEngine/pull/365) and its [frozen source](https://github.com/proteinfoldingengine/WetLabEngine/blob/884d6a3f55db6f1da23a184c42975f1c8e859a99/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/README.md) supply two qutrits, a selected pointer plane, mixed loss preparation and stipulated weak invocation and readouts. Its two-qutrit calibrated contrast does not certify this pure C4 domain or its native occurrence; compressing to C4 without retaining both full local algebras would supply a different model. This audit does not reopen PR365's closed alternatives. The decisive next test is an independently documented phase-sensitive retained ensemble and an independently justified existing algebra to which the bound applies, including a stationary control and verified uncertainty on Xi and the mean. An exact violation in the mathematical domain would falsify the derivation. In a physical case, capacity, actual accessibility and occurrence are distinct gates. No new coupling, C3 or security claim.
