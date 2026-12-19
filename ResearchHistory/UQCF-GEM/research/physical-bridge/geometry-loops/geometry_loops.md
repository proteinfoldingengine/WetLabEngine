# Connected geometries and integer windings of closed paths

Genesis Pin research note • Follow-up to PR 378 • Candidate proof for independent review

## Scope and result

Use normalized pure rays with a complex Hermitian positive semidefinite Gram matrix G. No overlap magnitude, ratio, symmetry, dimension cap, phase, dynamics or time coordinate is imposed. In the absence of additional relations the set of unit-diagonal Gram matrices is convex. Even retaining the exact kernel leaves it convex, since a positive convex combination has the intersection of the two kernels. Thus an affine consistency test of this kind can give one geometry or a continuum, never several isolated alternatives. The conclusion holds after continuous identification of ray phases and conjugation.

Here we strengthen that result for the family in PR 377. Require the pre-existing nonzero overlaps to stay nonzero. This condition is nonlinear and invalidates a simple convexity argument. Nevertheless **all four-state geometries with the same single full-support dependence and no zero overlap are path connected**. In fact the proof works for any finite number n ≥ 4 with exactly one full-support dependence. It does not assume the numerical shares from the example. We do not claim an impossibility result for every possible nonlinear notion of quantum consistency.

## Why the nonzero condition does not separate geometries

Normalize the dependence Σ vᵢ ψᵢ = 0 by Σ |vᵢ|² = 1. Full support means every coefficient is nonzero. Let pᵢ = |vᵢ|², qᵢ = vᵢ ψᵢ and Kᵢⱼ = ⟨qᵢ,qⱼ⟩. Then K has diagonal p, row sums zero and is positive definite on the complement of the all-ones vector. Conversely these conditions give exactly the required dependence and normalized states after dividing out vᵢ. The occupied rank n−1 follows from that dependence being unique. K is unchanged by independently rephasing the rays with compensating coefficient changes, and the common phase of v cancels.

For fixed p this is an open convex set in its affine space. For any edge ij pick two further indices k,l. A real perturbation A adds 1 on ij, kl and −1 on ik, jl, symmetrically. An imaginary Hermitian perturbation B adds i along the oriented triangle ij, jk, ki and −i on reversed edges. Both have zero diagonal and zero row sums. The real and imaginary parts of Kᵢⱼ are therefore independent coordinates. Its zero set, whenever met, has real codimension two. Given two admissible points with no zero edges, choose a waypoint inside the convex set outside the affine span of each endpoint with each forbidden plane. Finitely many proper affine subspaces cannot fill an open set. Neither segment through this waypoint can hit a forbidden plane. This also proves connection if shares may vary freely with all positive, using the same argument in the trace-one row-sum-zero space. The waypoint is another configuration of the same rays.

Every continuous real invariant has interval-valued image on this family. In particular no internal forbidden spectral interval or locally constant nontrivial integer classification of configurations can follow here. The phase cut in the earlier winding calculation can be crossed without a zero overlap. Requiring extra strict inequalities that exclude the cut changes the question.

## Which relationships can vanish?

For four rays let ij and kl be opposite edges, s = pᵢ+pⱼ. Since qᵢ+qⱼ = −qₖ−qₗ,

    Re Kᵢⱼ − Re Kₖₗ = (1−2s)/2.

Every pair is independent, hence |Kₖₗ| < √(pₖpₗ). Therefore

    |Gᵢⱼ| > (|2s−1| − 2√(pₖpₗ)) / (2√(pᵢpⱼ)).

A negative right side is uninformative. A zero of Kᵢⱼ is feasible exactly when

    Δ = 4pₖpₗ − (2s−1)² > 0.

Necessity follows above. For sufficiency take qᵢ and qⱼ orthogonal of the required lengths, and qₖ = α(qᵢ+qⱼ) + βu with u a unit vector orthogonal to the pair, α = (pₗ−pₖ−s)/(2s), β = √(Δ/(4s)). Set qₗ = −qᵢ−qⱼ−qₖ. Direct expansion gives the correct norms and a unique full-support dependence. These coordinates exhibit a feasible Gram matrix. They impose no ambient rank cap.

## Exact test of the inherited PR 377 example

In edge order 12,13,14,23,24,34 take the earlier zero-diagonal Hermitian H with upper entries i times (502,505,508,511,−514,517). These reconstruct the earlier shares only. Its largest eigenvalue d is the root in (891,892) of x⁴ − 1557699 x² + 606361230864. The null projector of I + H/d has diagonal

    pᵢ = ((H²)ᵢᵢ − 1557699 + d²) / [2(2d² − 1557699)].

The resulting shares are approximately (0.03042248, 0.22560250, 0.32319251, 0.42078251). No overlap of the starting configuration is held fixed in the tests.

| Edge | Zero overlap compatible with exact dependence? | Positive lower bound on amplitude, rounded |
|---|---|---:|
| 12 | Yes | — |
| 13 | Yes | — |
| 14 | Yes | — |
| 23 | Yes | — |
| 24 | No | 0.15328131 |
| 34 | No | 0.43693360 |

## What remains discrete

When all overlaps must remain nonzero, a closed curve of configurations gives integer windings of the complex entries Kᵢⱼ about zero. These integers cannot change under a continuous deformation of closed curves inside the nonzero family. They are properties of curves and do not classify individual points. No actual cycle or physical ordering is assumed. Reversing traversal or conjugating the whole curve reverses the signs.

For each of the first four edges choose the center K₀ above. The certificate checks that the leading block on i,j,k has determinant pᵢpⱼΔ/(4s) > 0.001 and every other edge has magnitude above 0.005 in K. This positive block has trace below one, so its least eigenvalue exceeds 0.001. The closed curve

    K(θ) = K₀ + 0.0001 (A cos θ + B sin θ),    0 ≤ θ ≤ 2π

preserves row sums and diagonal. Its perturbation has operator norm at most 0.0004 by the absolute row sum bound. Thus the block stays positive and the whole matrix retains exactly the same kernel. The target entry winds once, all other entries stay in disks excluding zero. The radius and curve are witnesses only. Edges 24 and 34 lie in open half-planes by the real-part identity and have winding zero. Joining each curve to the original configuration and retracing that connecting segment allows arbitrary integer combinations of the four windings. This proves a surjection onto four integer coordinates, not a complete classification of loops.

The oriented triangle products on 123, 134, 142, 243 have windings given by the oriented sums of edge windings. Their integer map has rank three with a unit minor. Thus three independent integer windings can also be witnessed with conventional ray-phase-invariant triangle products. Even if exact dependence is relaxed, these triangle windings still obstruct contracting those curves while every overlap remains nonzero. If zero overlaps are allowed the convex family contracts the loops. These are ordinary winding numbers, with no claim of a new quantization law.

## Reproduction and limits

Run python geometry_loops.py using Python 3 and SymPy with assertions enabled. The script uses exact root isolation and interval bounds for all six tests, the four loop constructions and the triangle map. The path connectivity proof is analytic. The analysis concerns pure-state Gram consistency. It derives neither the inherited dependence nor a physical mechanism preserving nonzero overlaps, selecting curves, or producing interaction or time.

Related work includes [Li and Tam on correlation matrices](https://doi.org/10.1137/S0895479892240683), [Chien and Waldron on projective equivalence](https://www.math.auckland.ac.nz/~waldron/Preprints/Tripleprods/tripleprods.html), [PR 377](https://github.com/proteinfoldingengine/WetLabEngine/pull/377), and [PR 378](https://github.com/proteinfoldingengine/WetLabEngine/pull/378). No independent review or priority claim.
