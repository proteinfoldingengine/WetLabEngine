# Can every pair disappear together?

F16/Q02-R28-COLLECTIVE-IDLE · closing corollary to the [mixed auxiliary result](MIXED.md). This is a quantitative application of existing quantum information results. No priority claim is made.

## A weaker premise suffices for some consequence

Use the four tetrahedral preparations Pᵢ and a common unitary on A and a fixed, possibly mixed B. Write Φ and Ψ for the retained and auxiliary channels. Suppose a single density matrix q has overlap at most c < 1/2 with all four retained outputs. Let h₂ be binary entropy in bits and D half the trace norm of the difference. Then

    max_{i<j} D(ΨPᵢ, ΨPⱼ) ≥ (1−h₂(c))/√6 > 0.

Each input edge has distance √(2/3). Thus the largest surviving fraction is at least (1−h₂(c))/2. This estimate is not claimed sharp. It matters particularly for √2−1 ≤ c < 1/2, where a selected edge can have zero distance. No pair needs to be chosen in advance.

Equivalently, for the qualitative conclusion it suffices to exclude I/2 from the convex hull of the retained outputs. The [separation argument](PROOF.md) then supplies some c < 1/2. No numerical ceiling or preferred direction has to be specified. Any proper nonempty subset already satisfies this at idle. The complete input family includes the center in its hull and cannot satisfy it at idle. If the center is permitted, identity with a fixed auxiliary makes all six output distances zero. The premise that the center must be excluded is still supplied.

## Connection with earlier work

The qualitative result is also a consequence of [Lie and Jeong, Physical Review Research 3, 013218 (2021), Theorem 3](https://doi.org/10.1103/PhysRevResearch.3.013218). Equality of all four B outputs implies a constant auxiliary channel on qubit states because the tetrahedron spans the affine space. A dimension-preserving channel implemented with an input-independent auxiliary output must be unital, whereas here the retained output on I/2 has a test probability below 1/2. The argument below gives a quantitative statement directly on the six tested pairs.

## Quantitative proof

For bookkeeping purify the maximally mixed qubit with R in a normalized Bell state and the fixed auxiliary with C. R and C are proof systems only. Their joint marginal stays a product because the unitary acts on AB. The four-system output is pure, with S(AB) = S(RC) = 1+S(C) and S(RB) = S(AC). Using mutual information in bits gives

    I(R:B) = 2(1−S(A)) + I(A:B) + I(A:C) ≥ 2(1−h₂(c)).

Indeed A = Φ(I/2) has smaller eigenvalue at most Tr(q A) ≤ c by averaging the four tests. Write ω for the output on RB and τ for the product of its marginals. Pauli averaging on R gives τ = ω/4 + 3ν/4, where ν is the equal mixture of the other three Pauli conjugates. Apply the upper trace distance bound on normalized quantum skew divergence from [Audenaert, Quantum Skew Divergence, Theorem 9](https://arxiv.org/abs/1304.5935) at α = 1/4. With D_rel in bits this says

    I(R:B) = D_rel(ω || τ) ≤ 2 D(ω,ν) = (8/3) D(ω,τ).

For the normalized Bell projector Ω the tetrahedral identity ∑ Pᵢᵀ ⊗ Pᵢ = (2/3)(I₄+2Ω) follows by direct expansion. The transpose uses the Bell basis convention on the input qubit. Expand the six differences and apply id ⊗ Ψ to obtain

    ω − τ = (3/16) ∑_{i<j} (Pᵢ−Pⱼ)ᵀ ⊗ (ΨPᵢ−ΨPⱼ).

The triangle inequality and multiplicativity of the trace norm on tensor products give D(ω,τ) ≤ (3√6/4) max D(ΨPᵢ,ΨPⱼ). Combining the three bounds proves the claim. The [exact checks](edges.py) verify the coefficients and the nontrivial transpose in the reconstruction, as well as the Pauli identity. [Output](EDGES.txt).

## What is still missing

The result concerns alternatives in a specified encoding. Distinguishability is present in B without conditioning on a readout. It does not show that a measurement is performed or that a unitary has to occur. The static family can persist unless something requires the retained hull to exclude its center. In particular, if the retained channel commutes with all tetrahedral rotations, Φ(I/2) must be fixed by rotations about two different axes and hence equal I/2. Such a channel cannot meet the strict condition. Symmetry of the input family alone supplies no preferred direction for a deterministic output.
