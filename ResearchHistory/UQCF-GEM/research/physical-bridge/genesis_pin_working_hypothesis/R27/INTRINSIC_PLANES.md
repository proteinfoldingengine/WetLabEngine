# Six distances force incompatible pair spans. Do they force a second token direction?

F16 · proposed Q01-R27-INTRINSIC-PLANES · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**All three opposite pairings require an irreducible two-dimensional block for their span projectors. Each of the six distances is essential for this guarantee when no rank is supplied. Yet the same data allow one token direction per writer sector.** The two notions of sector have different definitions.

## Inputs and definitions

Keep four pure rays with the [archived](WRITER_STRENGTH.md) six squared overlap magnitudes. In edge order 01,02,03,12,13,23 their numerators over N = 5184 are 3844,4770,3490,3490,4770,3844. These are all six reference edges, stronger than the five-edge problem. No dimension, phase, sector weights or tensor product is fixed. This is a statement for ray realizations. Trace distances of arbitrary mixed states do not give this premise.

For each partition into two pairs let P and Q be the orthogonal projectors onto their spans. Q here denotes the second plane, not the exterior projector. They are intrinsic functions of the rays, with no physical measurement assumed. An irreducible block is a common invariant subspace with no smaller nonzero common invariant subspace. It is defined for this pair of projections. No identification with a writer sector is assumed.

## Why the planes must differ

Set Mᵢⱼ = N |⟨qᵢ,qⱼ⟩|² including diagonal N. Set B = 2M − N 11ᵀ. Its eigenvalues are 120, 1536, 5240 and 13840. For rays in a complex plane the four matrices √2 (|qᵢ⟩⟨qᵢ| − I₂/2) are traceless Hermitian, a real space of dimension three. Their Gram would be B/N. Positive definiteness rules this out. Thus the span has dimension at least three and every opposite pair of planes differs.

This argument does not assume rank three. The real Gram with entries √Mᵢⱼ /72 is positive definite, as checked by bounding its four signed eigenvalue sums. It gives rank four. The original complex Gram gives rank three. Hence a line of intersection is not forced by these distances.

## Why the different planes cannot commute

Let a be the common within-pair numerator and b,c the two remaining numerators. The cross Gram of the two pairs has two determinant terms of magnitudes b/N and c/N. Reverse triangle inequality gives a nonzero determinant. Orthonormalizing both pairs divides its magnitude by 1−a/N. The two squared singular values λ₁ ≥ λ₂ of the orthonormal cross Gram therefore satisfy

    λ₁ λ₂ ≥ δ²,      δ = |b−c|/(N−a),      δ² ≤ λ₂ < 1.

The strict upper bound follows from distinctness of the planes. On ran P choose a unit eigenvector u of PQP for λ₂. Put v = (Qu−λ₂u)/√(λ₂(1−λ₂)). The vectors u,v are orthonormal. On their span P is diag(1,0), and Q has diagonal λ₂,1−λ₂ with off-diagonal √(λ₂(1−λ₂)). This proves irreducibility directly. It is the standard two-projection construction, see [Allan and Zemánek](https://academic.oup.com/jlms/article-abstract/57/2/449/852717). The specific result here is that these distances require a nontrivial block for every pairing.

| Pairing | δ | λ₂ for the archived complex realization |
|---|---:|---:|
| 01 and 23 | 64/67 | 4105/4489 |
| 02 and 13 | 59/69 | 3481/4761 |
| 03 and 12 | 463/847 | 214369/717409 |

In rank three the block is uniquely the complement of the shared line within the total span. In rank four the construction establishes existence without needing a preferred eigenbasis. The blocks for different pairings need not be mutually independent.

## Quantitative separation from commuting planes

Project all four rays into ran P and normalize. Let t be the maximum squared norm outside P. Then t ≤ 1−λ₂, and none projects to zero. Each original overlap differs from the projected one by at most 2t. The parallel normalization costs at most t and the two perpendicular parts contribute at most t. Each squared modulus changes by at most 4t, hence each normalized Bloch Gram entry by at most 8t. This gives an operator norm change of at most 24t by row sums, since the diagonal is fixed. The projected Gram is singular. Therefore

    1−λ₂ ≥ t ≥ 120/(24N) = 5/5184,
    ‖PQ−QP‖²_op ≥ δ² · 5/5184.

The bound is conservative. It concerns static incompatibility, without an operation, exchange rate or population in an exterior space.

## Remove any one relationship

Delete edge ij. The two remaining vertices determine a common pair of real unit Bloch vectors. The triples with i and with j each have a positive definite Gram from the corresponding principal submatrices of B/N. Realize both triples in the same real three-space along their shared pair. Either sign for the relative normal components works. The resulting four unit Bloch vectors give pure qubit rays through (I + n·σ)/2. Every remaining overlap is exact. The verifier checks both signs for all six deletions using Schur complements. In these realizations all distinct pairs span the entire complex plane, so P = Q for every pairing. The incompatibility guarantee disappears. This does not release any independently supplied rank or writer constraints in other investigations.

## Why this does not force token multiplicity

For any realization take its occupied ray span K and any logical space L. The maps Wᵢ ψ = qᵢ ⊗ ψ preserve the full operator Gram. Every intrinsic span projector lifts as P ⊗ I. In the archived rank-three realization each coefficient basis vector bₛ defines a stack Jₛ ψ = bₛ ⊗ ψ with only one token direction. Even the full pair-span algebra acts on the coefficients in this realization. If the inherited larger sector spaces are kept, embed bₛ in each respective sector as in [the explicit refactorization](FACTORIZATION.md). The occupied range still factors and all seven exterior diagnostics can vanish.

Thus two independent directions within a common invariant block of pair spans are compulsory. Two token directions inside one encoding sector are not. The new block can lie across the existing sectors. A further relation tying those two definitions of sector would be needed to infer the exterior result.

Run [intrinsic_planes.py](intrinsic_planes.py) with Python and SymPy, assertions enabled. See [exact replay](INTRINSIC_PLANES_REPLAY.txt). The universal statements are analytic. The script checks the numerical constants, rank controls, sample logical lifts and every one-edge deletion.
