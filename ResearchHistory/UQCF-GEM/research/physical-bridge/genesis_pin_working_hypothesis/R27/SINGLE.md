# Can one configuration suffice?

Revision 27 · 17 December 2026 · Author calculation pending independent review

**Yes for conditional sensitivity on the existing space. No for compulsory action.** The original single preparation has a nontrivial symmetry. A different single configuration with the same global spectrum can lose that symmetry. No alternative preparation or observer is needed for the state-level implication. There is no proof that a participant registers a record or that any action is initiated.

## Scope

Use the [previous operator class](UNIVERSAL.md). On the occupied writer span the unitaries in the algebra of P and A act as (U₂ ⊕ 1) ⊗ I₃ after removing common phase. U₂ is arbitrary. The first factor consists of the active L,F plane and the unused direction N. The second is the existing three-valued input index in this decomposition of the token and pointer. There is no new system. Taking the partial trace over that index gives the sector density σ. It computes the statistics of P,A,C and the scalar-token projector S because each compresses to its sector matrix tensored with identity. No external reference is used.

"Nontrivial" here means nonscalar on the occupied writer span. We ask about an actual net unitary, not an excursion ending at identity. We do not select its strength, direction, duration or sign. This is a specified class, not every interaction permitted by quantum mechanics.

## Why the original single configuration fails

For the original α = 0, β = +π/2 input, σ = |q⟩⟨q| with the coordinates in [the ratio derivation](RATIO.md). E = 4C² projects onto the active plane. Define

    K = E − |Eq⟩⟨Eq| / ||Eq||².

K is the rank-one projector onto the orthogonal active direction, constructed from this state and the existing plane. Kq = 0. Every unitary I + (exp(iφ)−1)K fixes the complete encoding, including any untouched spectator. K commutes with neither P nor A. The full token–pointer representative has a nonscalar off-diagonal token block and cannot be just a sum of independent one-body terms. This example excludes universal sensitivity for that original input even under a genuine coupling. Its single-state C expectation is d/2, with d = 5/(36√23). That expectation is distinct from a contrast between two signs.

## One-state criterion

Write the sector density in blocks as σ = [[B,b],[b†,s]], with B two by two. A unitary in the class fixes σ exactly when U₂ commutes with B and fixes b. Hence

    det[b, Bb] ≠ 0

is necessary and sufficient for every nonscalar action in the class to change σ. If the two columns span, both must be fixed, so U₂ is identity. If b vanishes, a common active phase suffices to leave σ fixed. If b is an eigenvector, a phase on its orthogonal direction suffices. This condition tests the sector density. Other degrees of freedom could still change when the sector does not. For any rank-one σ, Bb is proportional to b or b vanishes.

## Minimal example with an existing local and joint response

On the sector space set σ = (P+S)/2. This is a normalized rank-two density. The formula specifies one reduced state, without performing a random choice between preparations. Use u = 8/9, v = 1/24, w = 5/72, r = √(1−v), h = 2√v r. Its determinant above is −uwh/(16r⁴), nonzero. Thus rank two suffices and is minimal for this sector criterion. Rank alone is insufficient.

For σ′ = (U₂ ⊕ 1)σ(U₂ ⊕ 1)†, preservation of the squared norm gives

    Tr[(P+S)(σ−σ′)] = ||σ−σ′||²_HS > 0

for every nonscalar action in the class. Consequently at least one of the original P or S probabilities changes. P is joint and S is local to the token. Neither a second prepared state nor a physically performed comparison enters this identity. The sum is a mathematical certificate. It is not itself a probability. Neither individual probability is guaranteed to change in every case. A strictly positive finite difference need not have a nonzero first derivative or an experimentally resolvable lower bound.

## Same third expectation and full rank

For k = 1 use σ = (I+P+S+tC)/5. The choices t = 0 and t = 5d are positive definite since ||tC|| < 1. Here t is a static state parameter. The determinant equals −uw(h−it)/(250r⁴). The weighted response loss for P+S+tC is (5/2)||σ−σ′||²_HS. At t = 5d the expectation of C equals d/2, precisely the original single-input value. That value alone cannot decide sensitivity.

## A single isometric realization

For any of these sector densities diagonalize σ = Σ λᵢ |eᵢ⟩⟨eᵢ|. Define three columns in the existing nine-dimensional span by

    ψⱼ = Σᵢ √λᵢ |eᵢ⟩ ⊗ |(i+j) mod 3⟩.

They are orthonormal, and each has reduced sector state σ. Even one such vector suffices for the stated expectation result. For the original maximally mixed pointer input, use these columns as one isometry through the existing sector frame J. The resulting single density has the same three nonzero eigenvalues 1/3 as the original token–pointer state. Its encoding preserves every input inner product. This changes the encoding and internal correlations, not the participant count or global spectrum. It is a static existence example. Nothing here derives the new encoding from the original source using the allowed algebra. In fact that algebra alone preserves sector rank, so it cannot take the original rank-one sector to this rank-two witness.

## Boundary of the result

If arbitrary global unitaries are allowed, every density admits nontrivial commuting unitaries. Even within the restricted class the unchanged state is consistent. No built-in observer, physical comparator, activation, ordering or use by another participant has been demonstrated. The most consequential missing condition is whether an independently justified preparation gives the nonzero determinant without introducing a new encoding rule.

## Checks

[Exact calculation](single.py) · [Full 27-dimensional replay](single_numeric.py). Run from the hypothesis directory with Python, SymPy and NumPy.

    python -B R27/single.py
    OPENBLAS_NUM_THREADS=1 python -B R27/single_numeric.py

The direct replay checked 33 phases of the original fixed-state family and 768 unitary cases across the three witnesses. Maximum numerical residual was below 2.4 × 10⁻¹⁵. The strict universal implication in the specified class follows from the determinant proof and the squared-norm identity.
