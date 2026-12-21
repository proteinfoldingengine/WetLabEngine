# Silent capacity and the span of existing relationships

F16 / Q02-R28-SILENT-CAPACITY · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/71b7b0753449861edd835cc3a2f0ad2e905e137c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SILENT_CAPACITY_SCOPE.md) · [Base proof and notation](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2d3c506f07c51b31087ceaaf23f440f6fb85dc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CARRIER_ASSOCIATIONS.md) · [Exact checks](silent_capacity.py) · [Replay](SILENT_CAPACITY_REPLAY.txt)

## An intrinsic relative limit

In the archived geometry take unit rays z,a,b with a=(z+x)/√2 and b=(z+x+u)/√3 in orthonormal coordinates. The common active space is V=span(Q_z a,Q_z b), Q_z=I−[z]. Silence means carrier weight J on V is zero. The three-ray Gram determinant 1/6 gives a three-dimensional generated span H₀ and dim V=2. In any ambient realization

    H₀ ∩ V⊥ = span(z),      V⊥ = span(z) ⊕ H₀⊥.

This follows by orthogonal splitting H₀=span(z)⊕V. Consequently a second silent direction requires a component outside the original span. A completely silent density of rank d must have support intersecting H₀⊥ in at least d−1 dimensions. The Gram data do not force every possible carrier density to live in H₀. The definition of silence itself is relative to the given active directions. Distinctness alone does not specify these.

## Exact threshold and no finite upper bound from pointer data

Keep more than the question demands for a counterexample. Require the entire archived pointer channel Λ(σ)=(UσU†)∘G, including coherences, and exact joint recovery. Here G is the real Gram matrix of (a,b,z), U maps the logical qubit isometrically onto n⊥, n=(√3,√2,√6)/√11, and ∘ denotes entrywise product. Change the carrier associations. Keep z,a,b fixed and extend the original active projector by zero. This explicitly allows extra capacity. It does not derive its existence.

Count the dimension of the span of all carrier marginal supports for this realization. Require J=0 on every input. One silent dimension fails by [225], since a silent product output would leave only the pointer and orthogonal logical partners have overlapping pointer supports. Two suffice by placing [225]'s rank-two construction on a silent plane. For pure joint outputs on pure inputs the minimum is three. Some Uψ have all three entries nonzero, so Λ([ψ]) has rank three by invertibility of G. Schmidt rank requires three carrier directions for such a pure output. Copying the three tag vectors isometrically into a silent three-space attains it, even preserving the pure joint Gram data. It changes the tags' overlaps with the fixed reference rays. This is an all-input threshold.

For every integer d≥2 write d as a sum of twos and threes. Choose a silent d-space containing z and d−1 fresh directions. For label i define an isometry Tᵢ from a common seed space into this silent space by orthogonal direct sum of the following blocks for tag tᵢ in (a,b,z).

* Size two uses the unitary t_z Z + t_x X + t_u Y on a two-dimensional seed (Pauli matrices).
* Size three maps a one-dimensional seed to a copy of tᵢ in the block.

Let r be the sum of seed dimensions and C the pointer-controlled isometry with blocks Tᵢ. Put B=UσU†. Set

    Y=C(B⊗Iᵣ/r)C†.

Each block gives its seed dimension times Gⱼᵢ as the trace of Tⱼ†Tᵢ on the block, hence the pointer is Λ. Undo C on its range, trace the seed and decode U. Equivalently let W=C(U⊗Iᵣ). The decoder maps Y to Tr_seed(W†YW) plus Tr((I−WW†)Y) I₂/2, a trace-preserving completion. For pure input the joint rank is r. For any pure input with three positive label probabilities the carrier marginal has support equal to the span of all Tᵢ ranges. Each two-block is filled and the three tags span each three-block, so its rank is d. No silent direction counted here is unused.

## What pays for more occupied space?

Any rank-r joint state with three pointer labels has carrier rank at most 3r. Trace out the pointer in a rank-r decomposition and count at most three carrier vectors per term. For a common channel with these rank-one label effects the conditional carrier densities are fixed by label [225]. Thus a full-label pure input already probes the union of carrier supports. Taking r three-blocks attains 3r exactly. The upper bound concerns occupied support. Ambient unused space has no such bound.

Arbitrarily large cases spend extra mixed rank and carrier dimensions. The block probabilities are independent of the input, so additional dimensions need not give additional logical information. The operational information remains a recoverable qubit. Fixing the original joint spectrum, requiring support in H₀, or counting only irreducible logical information changes the question. No minimality, physical expansion or event is implied. Standard background on reversible mixed-state encodings is [Nayak and Sen](https://arxiv.org/abs/quant-ph/0605041). No priority claim.

The exact script checks isometries, silence, all four logical matrix units and occupied rank for seven examples. It infers joint rank from the isometry and rank-one B. The infinite family follows analytically.
