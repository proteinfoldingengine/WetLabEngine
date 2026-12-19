# Any two opposite pairings require the whole occupied ray span

F16 · proposed Q01-R27-SIMULTANEOUS-PLANES · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**One pairing admits a two-dimensional invariant block. Any two pairings together have no nonzero proper common invariant subspace inside the four rays' span.** This holds for all complex phases realizing the six archived distances. The whole span remains invariant. No exterior population, action or time ordering follows.

## Which confinement?

Use the [six pure-ray data and previous proof](INTRINSIC_PLANES.md). Let K be the span of the four rays q₀,…,q₃. Its dimension is three or four. Both occur. Let Pᵢⱼ be the orthogonal projector onto the plane spanned by qᵢ and qⱼ. The three pairings are 1 = 01|23, 2 = 02|13 and 3 = 03|12. These projections describe geometry. They need never be applied as measurements.

Confinement in T means Pᵢⱼ T ⊆ T for each projector at issue. Since these matrices are Hermitian this also preserves the orthogonal complement. A common invariant plane would contain a complete two-dimensional description closed under the chosen projectors. Merely selecting a two-dimensional block from each pairing and forgetting the projectors is a different problem.

## Proof without prescribed dimension

Pick any two pairings. Their four edges form a cycle through the four vertices. The six distances remain premises, including the two edges outside that cycle.

**Rank three.** Each pairing has two different planes meeting in a line. Its only common invariant line is that intersection. Indeed on the perpendicular plane the previous proof gives an irreducible two-dimensional block with squared principal cosine strictly between zero and one. Equivalently the commutator has exactly the intersection as its kernel, and an invariant line for both projectors must be in that kernel.

Suppose the two pairings had the same intersection line L. In K/L the endpoint vectors on every edge of the cycle would be linearly dependent, since its plane contained L. At most one vertex can map to zero because the four rays are distinct. Deleting at most one vertex leaves the others connected, so all nonzero images are collinear. This contradicts dim(K/L) = 2. A common invariant plane would also have a common invariant orthogonal line. This rules out both.

**Rank four.** At each vertex the two incident planes meet in exactly that vertex ray by linear independence. A projection commuting with the four plane projectors must preserve each intersection. Each qᵢ would then have eigenvalue zero or one. All mutual overlaps are nonzero, so all four eigenvalues coincide. The rays span K, leaving only the zero and identity projections. This also proves irreducibility.

Thus every nonzero vector generates K under mathematical linear combinations of products of the four projectors, including the empty product. This describes closure of a linear space. There is no assertion that a product occurs physically.

## Can a common plane be arbitrarily close to invariant?

For a rank-two projector T let ε be the maximum of ‖(I−T)PᵢⱼT‖ in operator norm over the four cycle edges. There is a strictly positive uniform lower bound across all allowed phases and all planes inside K. Embed every ray configuration in complex dimension four. Minimize over all rank-two planes there, even those outside K. The constraints are compact and all pair projectors are continuous since no pair is collinear. A zero would give an invariant plane whose projection onto K is invariant, of dimension at most two. It must project to zero by irreducibility. Yet the complement of K has dimension at most one. This proves strict positivity without evaluating the minimum. For a larger ambient space this argument applies to T inside K, not to unrelated exterior planes.

### Explicit conservative bound for rank three using all three pairings

Now take the maximum over all six edges, with T inside K. Put N = 5184, h = (1−3490/N)·5/N. The [previous bound](INTRINSIC_PLANES.md) for the plane on edge 03 supplies a third ray with squared distance at least 5/N outside it. The three-ray Gram determinant is therefore at least h. For the unit normal n to T, set s = ‖Pᵢⱼ n‖² on each edge of this triangle. Its squared leakage is s(1−s), so either s ≤ 2ε² or 1−s ≤ 2ε².

At each triangle vertex either one incident plane has the first property, implying |⟨n,qᵢ⟩| ≤ √2 ε, or both have the second property. In the latter case n has distance at most √(8/h) ε from the vertex line. Indeed the squared sine between the incident planes equals the triangle Gram determinant divided by the product of the two incident squared pair distances (each at most one). The sum of the two normal projectors on the vertex complement has least eigenvalue at least h/2, and its expectation on n is at most 4ε².

If all vertices have the first property, the triangle frame has least eigenvalue at least 4h/9 by its determinant and trace three, giving 6ε² ≥ 4h/9. If two vertices have the second property, their ray distance is at most 2√(8/h) ε by the projector triangle inequality. In the remaining mixed case their cross overlap magnitude is at most (√2 + √(8/h)) ε. Using the smallest squared distance 1−4770/N and smallest squared overlap 3490/N gives in every case

    ε² ≥ h (1−4770/N)/32 = 97405/123834728448.

This bound is deliberately loose. It concerns deviation from invariance, not a transition probability.

## Exact archived checks

For the archived rank-three Gram let Tᵢ project onto the two-dimensional complement of pairing i's intersection. Entries are squared operator norms of (I−Tᵢ)P Tᵢ. Both projectors P of the indicated testing pairing give the same result here.

| Plane | Pairing 1 | Pairing 2 | Pairing 3 |
|---|---:|---:|---:|
| T₁ | 0 | 320/4761 | 125760/717409 |
| T₂ | 192/4489 | 0 | 132480/717409 |
| T₃ | 1648320/77035729 | 5375360/81703521 | 0 |

For this specific Gram even the two commutators alone have scalar common commutant for each of the three choices. The verifier checks rank eight on nine unknowns. This stronger check does not assert phase independence for the commutators alone. For the real rank-four Gram the four-projector systems have rank fifteen on sixteen unknowns, certified by reduction modulo 101 with square roots 15 and 37 for 4770 and 3490. The identity always commutes, so these lower bounds are exact.

## What remains confined

Every Pᵢⱼ has range in K. All their products and commutators preserve K. In the [single-token-direction realization](FACTORIZATION.md), they lift to Pᵢⱼ ⊗ I on the occupied space. All seven exterior terms can still vanish. No mapping from the new internal irreducibility to a forced physical response has been assumed. The conclusion requires all six ray distances. The previous one-edge deletions permit rank two and are not covered.

Run [simultaneous_planes.py](simultaneous_planes.py) alongside intrinsic_planes.py with Python and SymPy, assertions enabled. Compare the [exact replay](SIMULTANEOUS_PLANES_REPLAY.txt). The universal result is analytic. The two sample ranks check the proof on representative realizations.
