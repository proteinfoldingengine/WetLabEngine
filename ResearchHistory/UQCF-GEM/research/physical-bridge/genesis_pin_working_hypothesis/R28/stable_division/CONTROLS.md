# Breaking every nontrivial unitary symmetry

## An exact one-state change in each family

In the coordinates of the [earlier examples](../intrinsic_division/EXAMPLES.md), replace only the first vector u₀₀ by the normalized direction

    u₀₀ + t h,    h = (1, 2+i, 3−i, −2+i)ᵀ.

Here t describes a family of mathematical inputs. At t = 10⁻⁷ the pure-state trace distance is bounded above by t‖h‖/(1−t‖h‖) < 10⁻⁶ since ‖h‖² = 21. This is inside the [proved neighborhood](STABILITY.md).

Let R be the uniform mean of the changed projectors, different in definition from the minimum-purity M. Put cᵢ = Tr(RPᵢ). Any unitary symmetry preserves these scores. The [exact verifier](verify.py) checks that all twelve scores are distinct, all 66 overlaps are nonzero and the eleven unchanged rays already span four dimensions. So a symmetry must fix each ray. Its phases must agree by nonorthogonality, making the unitary scalar. The old test now admits *every* complete division, while the new criterion selects one.

Here is how to verify distinctness without comparing rounded numbers. At the starting point every score is 5/16. Let v be the new unnormalized direction and N = ‖v‖². For each untouched uⱼ form

    dⱼ = |⟨uⱼ,v⟩|² − N |⟨uⱼ,u₀₀⟩|².

The twelve changes multiplied by 12N are the eleven dⱼ and their sum, the latter for the moved ray. For v = u₀₀ + t h these are polynomials of degree at most two. Their quadratic coefficients are computed by taking v = h, and are pairwise distinct in both families. Thus no difference vanishes identically. Finitely many roots can be avoided for every sufficiently small nonzero t. Nonzero overlaps persist and the other eleven rays still span. The breakdown of symmetry uniqueness occurs arbitrarily close to both starting families.

## Why stability alone cannot require a particular completion

Time, an external direction and a numerical tolerance play no role in the following comparison of rules. Begin with the stable completion [defined above](RULE.md) and let F be its top spectral projector. For each integer m from 0 to 11 form

    Hₘ = (1/12) ∑ cᵢᵐ F Pᵢ F.

A second assignment conjugates the output division by exp(iHₘ), leaving the input unchanged. These are mathematical counterexamples to uniqueness of a rule. Each is continuous, invariant under relabeling, covariant under unitary changes of basis, and preserves F and hence optimality of the first fit. At both starting families the scores coincide and F R F is scalar on F. All these rules agree there, since a uniform phase on one block preserves the factor algebras.

At either asymmetric example at least one Hₘ is nonscalar on F. Otherwise the invertible Vandermonde matrix of the distinct scores would make every F Pᵢ F scalar on F, impossible for a nonzero rank-one restriction in dimension two. Eigenvalues of Hₘ are in [0,1], so exponentiation cannot identify distinct ones. The resulting block unitary is nonscalar on F and identity on G. It changes the identification L by more than a phase. It cannot exchange the sides since F remains on exactly one side. Thus at least two continuous assignments give different closest divisions arbitrarily near the original cases. All such closest divisions share the same contrast witness.

The counter-rules need not maximize the second correlation score. Its full-rank optimum is unique. This distinction is essential when describing what the relationships require.

## Boundary checks

A tie at the middle eigenvalue makes the leading two-dimensional subspace ambiguous. The centered mixture I/4 is the simplest failure. At the matching step, the script tests abstract rank-two and rank-one correlation matrices with competing best rotations. These are algebraic controls on the optimizer, without a claim that every test matrix comes from the twelve inputs.
