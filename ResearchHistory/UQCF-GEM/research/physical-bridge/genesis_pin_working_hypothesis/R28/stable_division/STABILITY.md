# A neighborhood proved without a fitted tolerance

## Starting points

Take the [two twelve-ray families](../intrinsic_division/EXAMPLES.md) of §4.19.15. Use their displayed coordinates to check the answer only. In both, M = I ⊗ diag(3/8,1/8), g = 1/4, pᵢ = 3/4. The common witness in [the rule](RULE.md) gives √3/2. The actual distances on the M side are 1 for equal partners and √3/2 for orthogonal partners.

The four first-coordinate qubit projectors form a tetrahedron. Subtract I/2 to get traceless vectors of squared length 1/2 with off-diagonal inner product −1/6. Their mean outer product is I₃/6 by the Gram spectrum. In the two blocks they appear with weights 3/4 and ±1/4 respectively. Thus K is I₃/32 or −I₃/32. Either sign yields O* = I₃, recovering the unique division previously inferred from exact symmetries. Neither input has a preferred coordinate frame in the rule.

## General continuity and finite bounds

Match two families of the same size, using any pairing with maximum pure-state trace distance δ. The result is independent of how the states were listed. One can minimize δ over permutations. The comparison identifies both sets in the same four-space, or first aligns them by a common unitary. Denote changed quantities by primes.

1. **Mixture.** Put μ = √(2δ). Then ‖M′−M‖_F ≤ μ. Indeed, a minimizing combination in either hull has a counterpart with the same weights in the other. Their difference has trace norm at most 2δ and trace zero. Against M its expectation is bounded in magnitude by δ times the spectral range of M, hence by δ. First variation gives Tr M(M′−M) ≥ −δ and the reverse inequality with roles exchanged gives Tr M′(M−M′) ≥ −δ. Add them. This does not require continuity of minimizing weights.

2. **Spectral subspaces.** Each eigenvalue moves by at most μ. If g > 2μ, the middle gap remains positive. Set α = μ/(g−μ). For a new high eigenvector j and an old low eigenvector k, (λ′ⱼ−λₖ)⟨k|j⟩ = ⟨k|(M′−M)|j⟩. Sum the squared moduli to get ‖G F′‖_F ≤ α. Thus ‖F′−F‖op ≤ α by the principal angles of equal-dimensional spaces. Rotating each principal plane aligns both pairs of subspaces by a unitary at operator distance at most √2 α from identity, since 2 sin(θ/2) ≤ √2 sin θ for 0 ≤ θ ≤ π/2. In particular |p′ᵢ−pᵢ| ≤ δ+α.

3. **Correlation.** After this alignment every ray moves by trace distance at most Δ = δ+√2 α, using the norm displacement of a unit vector as an upper bound for its ray distance. Each traceless block changes by at most √2 Δ in Hilbert–Schmidt norm by orthogonal projection. Moreover ‖Aᵢ‖_F + ‖Bᵢ‖_F = 1/√2 from the rank-one blocks, also for the new pair. Expand the difference of outer products as the change in one vector times the midpoint of the other plus the reverse term. This gives ‖K′−K‖_F ≤ Δ in aligned coordinates.

4. **Completion.** If Δ < σ, the segment from K to K′ remains invertible and the signs agree. For their orthogonal polar factors U,U′ one has

       ‖O*′−O*‖_F = ‖U′−U‖_F ≤ 2Δ/(2σ−Δ).

   Indeed Tr((U−U′)ᵀ(K−K′)) is at least (σ+σ′)‖U−U′‖²_F/2 by the positive polar factors and orthogonality. Use Cauchy–Schwarz and σ′ ≥ σ−Δ. Consequently the matched projective unitary and both algebras vary continuously. Concretely a relative rotation angle θ lifts, up to phase, to a qubit unitary at operator distance 2 sin(θ/4) from identity. Apply it to one block after alignment. These changes of frame are for comparing solutions, with no transformation of a physical state assumed.

## A common guarantee for arbitrary perturbations

For either twelve-ray family, take δ ≤ 10⁻⁶. This is one convenient sufficient radius proved from the margins, with no claim of optimality. The selector never receives δ. The preceding estimates give μ < 0.0015, g′ > 0.247, |p′ᵢ−3/4| < 0.007 and Δ < 0.009 < 1/32. The aligned rotation moves by less than 0.34 in Frobenius norm.

Each original doublet was degenerate, so each new block has spectral width at most 2μ and variance at most μ². All twelve states still cross, with z′ = p′(1−p′) > 0.183. Using the variance decomposition, every closest completion satisfies

    D_C′(X′ᵢ)² ≥ 4z′ / (1 + μ²/(z′ g′²)) > 0.85².

These are the alternatives **recomputed from the perturbed family**. The result covers arbitrary simultaneous perturbations within the radius, including those with no nontrivial exact symmetry. It does not assert the same distance for all possible tensor divisions. The lower bound holds for all closest ones before using the correlation criterion.
