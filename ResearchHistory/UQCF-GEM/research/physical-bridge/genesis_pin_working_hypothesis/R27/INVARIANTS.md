# Is an additional collective invariant necessary?

Revision 27 · 18 December 2026 · Conditional mathematics pending independent review

**No independent invariant is forced beyond the complete complex Gram data of the vectors.** Pairwise transition probabilities are a weaker input. In that setting a collective phase can carry additional information. The [third distinction](THIRD.md) has exactly this interpretation.

## 1. Result without specifying a dimension

Let two indexed configurations have the same inner products ⟨vᵢ,vⱼ⟩ = ⟨wᵢ,wⱼ⟩ for every pair. For every finite list of complex coefficients, the squared norm of the combination is the same on both sides, since it is the same quadratic form in the Gram data. Hence every linear dependence is shared. Sending Σ cᵢvᵢ to Σ cᵢwᵢ is well-defined and isometric. It extends by continuity onto the closed span of the second family.

If roles are identified by the relations, their correspondence supplies the indexing. Thus any quantity intrinsic to the occupied vector configuration and invariant under isometric identification of its span is a function of the Gram data. No time, Hamiltonian, optimization or dimension specification enters. This is the standard Gram-equivalence argument, not a new UQCF-GEM theorem.

A fixed external embedding, tensor factors required to remain stationary, restricted operations or unused ambient directions can support further questions. The proof does not assume a unitary extension across unequal complementary dimensions. Nor does it identify arbitrary mixed states from their pairwise Hilbert–Schmidt products. When only rays matter, Gram data are understood up to independent vector phases.

## 2. What becomes visible when only probabilities are known?

For three normalized rays the cyclic product

    B(x,y,z) = ⟨x,y⟩⟨y,z⟩⟨z,x⟩ = Tr(Px Py Pz)

is unchanged by independent rephasing. Its imaginary part changes sign under complex conjugation, which preserves pairwise probabilities. Conjugation compares different candidate configurations. It is not an allowed complex-inner-product-preserving operation in this example.

The [four roles](PROTECTION.md) s,a,b,p form a star in the graph of nonzero overlaps. The three leaves are orthogonal, and their squared overlaps with p are 8/9, 1/24 and 5/72. They identify each leaf. The representative phases can make all three nonzero overlaps positive. There is no independent cycle phase here.

Add the actual preparation q± with coordinates (√u,√v,±i√w), where u,v,w are the three weights above. For the projectors P,A in the existing model,

    Tr(P A ρ±) = (67 ∓ 5i)/1728,
    Tr(Cρ) = −2 Im Tr(P A ρ)/h,   C = i[P,A]/h.

This holds for the sector rays and for the original token–pointer densities with the corresponding lifted projectors. The third contrast is a difference of oriented triangle quantities. Its presence does not identify a physical direction of time.

To remove any reliance on arbitrary names, take the three existing preparations (0,+), (0,−), (π/2,+) with β magnitude π/2. Their three transition probabilities, in pair order 12,13,23, are 961/1296, 265/288 and 1745/2592. All differ. Each vertex is identifiable by its two incident weights. The oriented product in that order is

    2635/3888 + (155/31104)i.

The conjugate triple has all the same probabilities and the opposite imaginary part. A convention fixed by the three distinct edge weights suffices to compare the same ordering in both configurations. The magnitude of the phase is already constrained by the edge weights and positivity. Its sign is not determined by those probabilities. For the lifted mixed states the triple trace is one ninth of the displayed product. This is a compatibility example, not a claimed trajectory between the triples.

## 3. Does mandatory sensitivity change the answer?

The preceding rotation example preserved a bilinear form J = I−2A. Take U = I+(i−1)P. It preserves every complex Gram entry while the fixed-form score |aᵀJa|² changes from 1 to 17953/20736. The form is therefore additional structure. If J is transported too, the comparison changes meaning.

Even the [single-state response test](SINGLE.md) does not by itself force a new invariant without an extra rule on composition. Let σ = (P+S)/2 on the sector. Take the collection of all unitaries that change σ, plus identity. Every nonidentity member changes the tested sum of probabilities by the squared-distance identity. Yet a quantity invariant on every configuration under every member is invariant under the entire unitary group. Indeed any W fixing σ is the product (WV†)V for any V moving σ. Both factors move σ. Invariance under each implies invariance under the product, regardless of whether the product is an allowed physical action. This collection is deliberately not closed under composition. It tests what the response condition alone entails. Requiring physical closure would be a new premise. The example does not settle which closure principle nature uses.

## 4. Verification and precedent

[Exact sector checks](invariants.py) · [Full token–pointer replay](invariants_numeric.py). Run with Python, SymPy and NumPy in the working hypothesis folder.

    python -B R27/invariants.py
    OPENBLAS_NUM_THREADS=1 python -B R27/invariants_numeric.py

The numerical replay checked 256 common unitaries in 27 dimensions, with maximum absolute residual below 3.1 × 10⁻¹⁵. It tests the implementation. The dimension-independent result is analytic.

- T. Chien and S. Waldron, [A characterisation of projective unitary equivalence of finite frames](https://arxiv.org/abs/1312.5393), for Gram data, phase freedom and cyclic products.
- M. Oszmaniec, D. J. Brod and E. F. Galvão, [Measuring relational information between quantum states, and applications](https://doi.org/10.1088/1367-2630/ad1a27), for more general relational invariants and mixed-state distinctions.

The concrete values and connection to the Genesis Pin are model calculations. The collective-phase concept is established literature. The next discriminating question is which existing operational restriction lets a participant use the sign of a cycle phase without importing a separate orientation convention.
