# A scalar test without a supplied support dimension

For a nonempty finite family ρᵢ of density matrices, write Q for the support projector of ∑ρᵢ and d for its rank. Define the center as Q/d. Let M minimize Tr(M²) over their convex hull. Existence follows from compactness and uniqueness of the matrix from strict convexity. Write P = Tr(M²).

## The test

For each i the right derivative of purity along the segment from M to ρᵢ is nonnegative. Consequently

    Tr(Mρᵢ) ≥ P, with equality whenever a minimizing weight wᵢ is positive.

Indeed averaging with any minimizing weights gives P. Conversely these inequalities certify minimality by expanding the squared Hilbert–Schmidt norm. With Hᵢⱼ = Tr(ρᵢρⱼ), minimize wᵀHw on the simplex. Each affinely independent candidate subset J uses the linear system

    H_J w_J = P 1,     1ᵀ w_J = 1.

Extend by zeros, reject negative weights and check Hw ≥ P 1 everywhere. At least one affinely independent subset represents the optimum by removing affine dependencies. The augmented system is nonsingular there because the squared norm is strictly positive on nonzero zero-sum coefficient vectors. Thus the enumeration in the verifier needs neither the matrices nor d at this step.

For real Tᵢⱼₖ = Re Tr(ρᵢρⱼρₖ) we have

    V = ∑ wᵢwⱼwₖ Tᵢⱼₖ − P² = Tr M(M−PI)² ≥ 0.

The real product is invariant under permutations by cyclicity and conjugation. Zero variance means every occupied eigenvalue of M equals P. Write M = PΠ. Even if some states received zero weight, the optimality inequalities imply Tr(Πρᵢ) ≥ 1 for every i. Positivity and unit trace force all supports into Π. Since M itself is a mixture, Π = Q. Hence P = 1/d and M = Q/d. Conversely Q/d, when attainable, uniquely minimizes purity by the eigenvalue sum-of-squares inequality, and gives V = 0.

If V > 0, P > 1/d. Then M−Q/d separates every family member from the center with inner product at least P−1/d. This operator is determined by the family, with no selection of a particular basis in any degenerate eigenspace. Every unitary symmetry permuting the family fixes M. If the only invariant operators on the occupied support are scalar, the center is necessarily attainable.

For the [two triples](README.md) H = (3I + 11ᵀ)/4. The optimum has uniform weights. Directly summing the three projectors gives the listed spectra. For H, with u=(1,1,1)/√3, M = I₃/6 + |u⟩⟨u|/2. Testing the projector onto u gives a probability gap 2/3−1/3 = 1/3 for every mixture against the center. This lower bounds trace distance. The spectrum of M−I₃/3 gives equality.

## A compulsory internal distinction for pure families

For a pure member Pᵢ the identity

    ‖[M,Pᵢ]‖²_F / 2 = Tr(Pᵢ M²) − Tr(Pᵢ M)²

follows by expansion. Average with minimizing weights and use the first variation above. Then

    ∑ wᵢ ‖[M,Pᵢ]‖²_F / 2 = V.

If V > 0 at least one participating state fails to commute with the unique M by Frobenius norm at least √(2V). In H each norm equals 1/3. This is a relation already present in the states. It supplies no dynamics. It need not hold for mixed members. For example the two diagonal states in the verifier commute and V = 2/81.

## What can first emerge collectively?

For a fixed center, any subset containing it puts it in the whole hull. For the occupied center, suppose every singleton and every pair contains its own center. Each state must then be a normalized projector. Two incomparable supports with projectors A and B must admit aA+bB equal to the identity on their span, with a,b positive. Restricting to a nonzero vector in the kernel of B in that span gives aA x=x, hence a=1. Likewise b=1. Thus A and B are orthogonal. The distinct maximal supports are mutually orthogonal, so mixing one representative of each in proportion to rank gives the whole center.

Consequently the triple example establishes failure of decisions based on pair data alone. It does not give first failure of center membership only at three states while every smaller family contains its own center.
