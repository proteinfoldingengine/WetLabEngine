# What protects topology when overlaps may vanish?

Genesis Pin research note • Follow-up to PR 379 • Candidate proof for independent review

## Verdict

The inherited single full-support dependence does not protect the prior loop windings. Allowing zero overlaps fills their holes. There is a different conditional classification on the same four rays. If the collection must remain impossible to represent simultaneously by real vectors, the space modulo global conjugation has exactly two homotopy classes of based loops. Individual overlaps can vanish. This extra condition is not entailed by the original dependence. The two classes describe families of configurations, not two disconnected states or a physical evolution.

## Model and the unconditional obstruction

Use normalized pure rays with one linear dependence Σ vᵢ ψᵢ = 0 in which every coefficient is nonzero. Normalize Σ |vᵢ|² = 1. Let qᵢ = vᵢ ψᵢ and Kᵢⱼ = ⟨qᵢ,qⱼ⟩. Then K has diagonal pᵢ = |vᵢ|², zero row sums and is positive definite on the complement of the all-ones vector. The converse follows by Gram factorization and dividing each vector by its length. The rank is a consequence of unique dependence. Rephasing any ψᵢ is canceled by the corresponding coefficient and the common phase of v cancels. K thus classifies the ordered rays up to a common unitary on the occupied span. At the inherited point the four shares differ, so they can identify the rays without supplied labels.

Allow individual entries to vanish. The resulting K domain is convex both for fixed p and for arbitrary positive p of sum one. For any admissible K, its conjugate is admissible, hence so is Re K. Every configuration contracts to a single real reference matrix by linear interpolation. This contraction commutes with conjugation and descends to the conjugation quotient. In particular every loop contracts and no nonconstant discrete continuous invariant of points is possible. Any overlap that is forced to remain nonzero has zero winding on all loops, since its map into the punctured complex plane extends across every contraction disk.

There is a stronger control at the PR 377 starting point. Each weighted entry has both real and imaginary parts nonzero by exact algebraic tests. The segment Re K + i s Im K for 0 ≤ s ≤ 1 therefore reaches the real locus without any zero overlap. It preserves all dependence coefficients in the aligned gauge and keeps every triple independent. The parameter is mathematical, with no time variable assumed.

## A different conditional invariant

A set of rays admits a common basis and individual phases making all representatives real precisely when K is real. One direction uses the unique real dependence of real representatives. The other follows from real Gram factorization. This is a collective property, independent of individual phase conventions. Its negation is an additional restriction on the family, even though it prescribes no particular phase or magnitude.

Write K = R + iY. The imaginary part Y is a real skew-symmetric matrix of zero row sums. For n rays its dimension is m = (n−1)(n−2)/2, since the antisymmetric edges obey n−1 independent divergence equations. Thus for four rays there are three coordinates. Exclude only Y = 0 in addition to the model above.

Pick a real admissible center R₀. A sufficiently small sphere R₀ + iεY/‖Y‖ lies in the domain by strict positivity on the occupied support. Interpolate each K to the corresponding point on that sphere. Convexity ensures admissibility, and the imaginary part is always a strictly positive multiple of Y. This is a deformation retraction that commutes with conjugation. The sphere is a proof device, not a supplied spatial geometry or interaction. The same proof applies to variable shares with fixed ray identities, or strictly ordered shares used for identification.

For four rays, before identifying conjugates the space retracts to S². Every loop then contracts. Identifying global conjugates acts by antipodes, giving the real projective plane RP² up to homotopy. Its fundamental group is Z/2. A loop lifted to the sphere ends either at its starting point or at the antipode. This endpoint test distinguishes the two classes because the sphere is simply connected and the antipodal projection is a double cover. Traversing an odd loop twice is contractible. These are not two static configurations. No family is selected or physically executed by the proof.

The earlier integer windings of ordinary closed curves do not become this parity. A closed lift is even. The new odd class needs the global conjugation identification and the exclusion of simultaneous reality. If either is removed this particular loop parity disappears. When simultaneous reality is allowed the quotient contraction given above applies even with the same exact p.

## Explicit witnesses with zero overlap

For edge ij and complementary pair kl let s = pᵢ+pⱼ and Δ = 4pₖpₗ − (2s−1)². If Δ > 0 choose orthogonal real qᵢ,qⱼ of squared lengths pᵢ,pⱼ and a perpendicular real unit vector u. Put

    qₖ = ((pₗ−pₖ−s)/(2s))(qᵢ+qⱼ) + √(Δ/(4s)) u
    qₗ = −qᵢ−qⱼ−qₖ.

Their real Gram matrix R₀ has the prescribed diagonal and zero ij entry. Let U and V be Hermitian matrices with i on oriented triangles ikl and jkl respectively, −i on reverse edges and zeros elsewhere. They have zero row sums, independent imaginary parts and zero ij entries. The family

    R₀ + 0.0001 (U cos θ + V sin θ),   0 ≤ θ ≤ π

keeps ij zero throughout. It never becomes real. Its endpoints are conjugates, so it gives an odd loop after identification. This construction demonstrates a class already established for the entire space. It imposes no path on any physical system.

For each of 12, 13, 14 and 23 separately the inherited shares satisfy Δ > 0. The leading block on i,j,k has determinant pᵢpⱼΔ/(4s) > 0.001 and trace below one, giving least eigenvalue above 0.001. Even the full small sphere obtained by including a third independent triangle ijk has operator norm perturbation at most 0.0006 by row sums. This keeps rank three exactly by the zero row sums. The four zero-edge examples are separate, not simultaneous.

## Reproduction

Run python collective_parity.py with Python 3 and SymPy, assertions enabled. It reconstructs the PR 377 start from the Hermitian zero-diagonal matrix H with upper entries i times (502,505,508,511,−514,517). If d is the largest root of x⁴−1557699x²+606361230864, then G = I+H/d. Its null projector is P = (dI−H)(H²−(1557699−d²)I)/(2d(2d²−1557699)). Thus Kᵢⱼ=PⱼᵢGᵢⱼ. Exact polynomial gcd tests and rational intervals check the nonvanishing and positivity claims. The retraction and classification are analytic proofs. No independent review or originality claim.

Background includes [Fernandes et al. on unitary-invariant imaginarity](https://arxiv.org/abs/2403.15066), [the antipodal double cover of the projective plane](https://www.math.unl.edu/~mbrittenham2/classwk/971s05/days/0210r.pdf), [PR 377](https://github.com/proteinfoldingengine/WetLabEngine/pull/377) and [PR 379](https://github.com/proteinfoldingengine/WetLabEngine/pull/379).
