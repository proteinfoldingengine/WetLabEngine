# How many complete divisions do the relationships identify?

All examples use the full four-dimensional span. Their coordinates are for construction and verification. The input to the test is just the unordered ray set. The proof considers every division on that span.

## A spectral test in dimension four

Any complete division here has two qubit factors. A symmetry of order three, even up to phase, cannot exchange two factors. If it preserves the pair it is a product in those coordinates. In fact its action on the first matrix algebra is inner (map its matrix units by a unitary). Removing that local unitary leaves an operator in the commutant.

Write ω = (−1+i√3)/2. Each factor's eigenvalue ratio is a power of ω because the product cubes to a scalar. Up to a common phase the product spectrum has exponents 0, a, b, a+b modulo three. If both a and b are nonzero there are three distinct eigenvalues. Exactly two eigenvalues therefore require just one nonscalar factor and multiplicities 2+2. This argument allows arbitrary changes of tensor coordinates.

## Two families with one invariant division each

Write |0⟩, |1⟩ for coordinate vectors. Let

    R = diag(1,ω),     T = [[1,√2],[√2,−1]] / √3,     S = T R T†.
    Vⱼ runs through I, T, RT, R²T.    aⱼ = Vⱼ |0⟩.

Take bⱼ = aⱼ for the equal partners, bⱼ = Vⱼ |1⟩ for the orthogonal partners. In either case take the twelve rays

    uⱼₖ = c aⱼ ⊗ |0⟩ + d ωᵏ bⱼ ⊗ |1⟩,
    c = √3/2,   d = 1/2,   k = 0,1,2.

Summing over k removes the cross terms. Both frame sums ∑ |aⱼ⟩⟨aⱼ| and ∑ |bⱼ⟩⟨bⱼ| are 2I. The uniform mixture M = I ⊗ diag(3/8,1/8) has full rank. Every ray has expectation 5/16 = Tr M², certifying minimality by first variation. All vᵢ and V equal 3/256.

**Existence.** Every ray symmetry fixes M, so it has two blocks W₀,W₁ on the eigenspaces with second coordinate 0 and 1. Projection onto these eigenspaces shows that W₀ permutes the four a rays and W₁ permutes the four b rays with exactly the same permutation. In the orthogonal case W₁ must also permute their orthogonal complements, the a rays. In either case W₁†W₀ fixes the spanning, mutually nonorthogonal a rays, hence is scalar. Every symmetry is a product in this displayed division.

**Uniqueness.** The four a rays have pairwise squared overlap 1/3. R cycles the last three, and T exchanges the first two and exchanges the last two, up to phases. For W a product of these symmetries inducing π, the matrix V_{π(j)}† W Vⱼ fixes the first ray and permutes the other three. Such a diagonal unitary is a phase times a power of R, by their three relative phases. Consequently W ⊗ I permutes the twelve rays even for orthogonal partners, absorbing the relative phase by a shift of k. The verifier checks R ⊗ I and S ⊗ I directly in both families.

These two order-three symmetries each have just two eigenvalues. In **any** invariant division each must lie on a single side by the spectral test. They fail to commute, hence belong to the same side. The four matrices I, R, S, RS are linearly independent, so the two symmetries generate the entire first qubit algebra. Its commutant fixes the second. Equivalently one can seek noncommuting order-three symmetries with two eigenvalues in the unordered input and verify the resulting pair against the full group. No prior choice of qubits is needed.

**Which distinction survives?** For every i = (j,k) the perpendicular direction is

    tⱼₖ = d aⱼ ⊗ |0⟩ − c ωᵏ bⱼ ⊗ |1⟩.

Write A for the generated factor and B for the side containing M. The first marginal of Xᵢ is 2cd times the difference of the a and b projectors. The second marginal has diagonal entries ±2cd and off-diagonal magnitude |c²−d²| |⟨aⱼ|bⱼ⟩|. Their half trace norms and the distinct marginals of the original twelve projectors are as follows.

| Partners | D_A(Xᵢ) | D_B(Xᵢ) | Distinct A marginals | Distinct B marginals |
| --- | ---: | ---: | ---: | ---: |
| Equal | 0 | 1 | 4 | 3 |
| Orthogonal | √3/2 | √3/2 | 4 | 1 |

Here r = 1/4, giving the common lower bound 2√vᵢ/r = √3/2 on B. For orthogonal partners every original B marginal equals diag(3/4,1/4). Thus even exact saturation can coexist with zero information on B about which original state was supplied. Distinct marginals count different density matrices, without implying perfect discrimination.

**Change of coordinates control.** The alternative division obtained by conjugating the displayed algebras by diag(1,1,1,−1) is mathematically available. In those coordinates the same input Gram matrix holds, but S ⊗ I acquires a nonzero component traceless on both factors. The spectral test excludes this division from the invariant ones. The symmetry criterion is essential.

## No invariant division despite incompatibility

Take (e₀+ωᵏe₁)/√2 for k = 0,1,2 together with (e₀+e₂)/√2 and (e₀+e₃)/√2. All ten pairwise squared overlaps are 1/4. The uniform mixture minimizes purity with p = 2/5 and V = 3/100. Individual vᵢ are 1/50 for the first three and 9/200 for the last two. Yet diag(1,ω,1,1) permutes the set. Its 3+1 multiplicities violate the spectral test in every division. This is an obstruction even though the dimension factors. Separately, on the earlier three-dimensional occupied support of the triple H, dimension alone precludes an exhaustive nontrivial pair.

## A continuum of invariant divisions

Use a real symmetric Gram matrix with unit diagonal and entries 1/20 through 6/20 in lexicographic order above the diagonal. It is positive definite by strict diagonal dominance. Distinct edge magnitudes force the identity permutation. Nonzero overlaps and spanning force every fixing unitary to be scalar. Hence every division is invariant. For example conjugating a standard pair by diag(1,1,1,exp(it)) gives a continuum. A first-factor off-diagonal matrix unit acquires unequal phases on the two second-coordinate blocks, so a nonzero small relative angle cannot preserve that factor. Continuity excludes exchange near zero. This example concerns failure of uniqueness under the stated criterion.
