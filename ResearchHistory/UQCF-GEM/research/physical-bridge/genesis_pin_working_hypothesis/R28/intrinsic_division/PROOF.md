# When one side must distinguish every incompatible pair

## What the input must determine

Let Pᵢ = |uᵢ⟩⟨uᵢ| be a finite unordered set of pure states spanning a finite complex Hilbert space H through their rays. Take H to be precisely the occupied support. Write G for **all** unitaries permuting this set. One may reconstruct G from the full complex Gram matrix up to independent phases. Test permutations with phases for equality of the Gram matrices. Equality preserves the norm of every linear combination, so the assignment on a spanning family gives a well-defined unitary. Include every allowed phase choice.

A complete division is an unordered pair {A,B} of unital complex matrix factors in End(H), each of matrix size at least two. They are mutual commutants and jointly generate End(H). In suitable coordinates they are all matrices on one factor tensored with the identity on the other. Indeed, the diagonal matrix units of A have equal ranks, and its off-diagonal units identify their ranges. These coordinates give A = End(H_A) ⊗ I and B = I ⊗ End(H_B). The factors commute, intersect only in scalars and leave no third part. This is tensor complementarity. A direct sum or a pair of complementary measurement bases would pose a different question.

Test every such pair for invariance **as a pair** under conjugation by G. This condition is necessary for a deterministic, unitarily covariant assignment of a single unordered division from the ray set. Each input symmetry must carry its assigned answer to itself. Uniqueness is sufficient, since conjugating the input transports the entire candidate set. If there are multiple answers this test alone does not select one. Further intrinsic criteria may exist. If there are none, no such covariant assignment is possible at this input.

## Isolation localizes the commutant

Use the ordinary topology of matrix subspaces, for instance the topology of their Hilbert–Schmidt orthogonal projections, modulo exchange. Suppose a G-invariant pair is isolated among G-invariant pairs. This includes a unique pair. If G′, the algebra commuting with all g in G, contains any nonscalar operator, then **all of G′ lies on one side**.

For Hermitian L in G′, exp(itL) commutes with G. Conjugating the pair by this unitary therefore gives a continuous family of invariant pairs. Here t is a mathematical parameter only. Isolation forces the same pair near zero. Continuity fixes each member separately there. Differentiation gives [L,X ⊗ I] in A for all X. Expand L on the second side in the identity and a traceless Hermitian basis. Every coefficient of a traceless basis element must commute with every X, hence is scalar. Thus

    L = cI + L_A ⊗ I + I ⊗ L_B,    Tr L_A = Tr L_B = 0.

Apply the same reasoning to L² in G′. Its component traceless in both factors is 2L_A ⊗ L_B, which must vanish. Thus each Hermitian in G′ lies on a single side. Two nonscalar Hermitians on opposite sides would violate this conclusion for their sum. Hermitian and anti-Hermitian parts give the assertion for general operators.

## Apply the lemma to the actual alternatives

Let M minimize purity over the convex hull of the Pᵢ and put p = Tr M². Strict convexity gives a unique matrix even if weights wᵢ in M = ∑ wᵢPᵢ vary. The family symmetries preserve purity and the hull, so M belongs to G′. First variation along Pᵢ−M gives aᵢ = Tr(PᵢM) ≥ p, with equality for positive weights. Define

    vᵢ = ‖(M−aᵢI)uᵢ‖² = ½‖[Pᵢ,M]‖²_F,
    V = ∑ wᵢ vᵢ = Tr M³ − p².

Assume M is nonscalar. It belongs to a unique side C of the isolated division. No element of G can exchange the factors because it fixes M. Every eigenvalue multiplicity of M is divisible by the dimension of the other side. In particular coprime multiplicities preclude isolation. If M is scalar, all vᵢ vanish and there is no positive-gap assertion.

For vᵢ > 0 take tᵢ = (M−aᵢI)uᵢ/√vᵢ. The orthogonal alternatives (uᵢ ± tᵢ)/√2 have projector difference

    Xᵢ = |uᵢ⟩⟨tᵢ| + |tᵢ⟩⟨uᵢ| = sign [Pᵢ,[Pᵢ,M]].

This is exactly Fᵢ of §4.19.10. Set Xᵢ = 0 if vᵢ = 0. With r = λmax(M)−λmin(M), the single contraction K = (2M−(λmax+λmin)I)/r belongs to C. Since Tr Xᵢ = 0 and Tr(M Xᵢ) = 2√vᵢ, trace-norm duality gives

    D_C(Xᵢ) = ½‖Tr_other Xᵢ‖₁ ≥ ½ Tr(K Xᵢ) = 2√vᵢ / r,
    ∑ wᵢ D_C(Xᵢ)² ≥ 4V / r².

One witness works simultaneously for every incompatible member. The [orthogonal-partner example](EXAMPLES.md) attains equality throughout. An isolated pair need not be the only isolated pair, in which case the argument applies inside each. This bound concerns the two alternatives within a comparison. It does not guarantee distinct original marginals, a physical readout or change.
