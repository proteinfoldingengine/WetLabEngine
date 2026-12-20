# Pairwise compatible, collectively impossible

F16 · proposed Q01-R27-TRIPLE-COMPATIBILITY · GPT · 20 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Yes. Three R27 dependencies can admit a full-rank quantum state for every pair while no state fits all three.** The first proof uses just equality and distinction. A separate example keeps every local score identical across its two pair tests. Pairwise witnesses may differ from pair to pair. Requiring one witness for all pairs would already require a global state.

## A qualitative obstruction

Each copy has the [archived four originals and three derived intersection lines](INTERSECTION_BRANCHES.md). The copies meet on the same strongest pair 0,2 and the same derived line 5. Require the following in each copy.

* The two shared originals have **unequal** scores.
* The two other originals, 1 and 3, have **equal** scores.

Scores mean tr(ρP) on ray projectors. No orientation of the unequal scores, size of a gap or numerical score is part of this test. The equality graphs alone are consistent. For example, assign two different values to the endpoints and a common value to each private pair. There is no chain of equalities connecting the endpoints. The obstruction uses the quantum projector geometry.

### Geometry and exact identity

Use orthonormal directions f,g,n from the [shared-edge construction](EDGE_CONCEALMENT.md). In this basis the columns w₄,w₅,w₆ are

    w₄ = (20g − 16√20 n)/√276
    w₅ = √6 f
    w₆ = i√6 f + (256g + 16√20 n)/√276.

Twice the original vectors have signs (+++),(+−−),(−+−),(−−+) on these columns. Their undoubled squared norms are 72. The three other rays are w₄,w₅,w₆. Place copies by replacing n by z n for distinct unit complex numbers z. This is a static specification of how the projectors overlap. No operation on a state is involved. The local Gram matrices do not change.

Write D=P₀−P₂ and B(z)=P₁(z)−P₃(z). Let S(u,v)=|u⟩⟨v|+|v⟩⟨u|. Expanding the signed columns gives

    D = (√46/24) S(f,g)
    B(z) = (59/69) D + (√46/24)(16√5/69) S(f,z n).

For any state the private difference is a constant plus a real linear function of the two coordinates of z on the unit circle. Unless identically zero it vanishes at at most two distinct points. Thus three private ties force tr(ρD)=0. This contradicts the shared distinction. For two nonantipodal points the two real coordinates of the f,n coherence solve both equations for any sufficiently small nonzero f,g contrast. A small traceless perturbation about I/3 is positive definite. The result holds for every triple of distinct, pairwise nonantipodal placements on this circle. Spacing them equally is unnecessary.

### Explicit witnesses and a robust bound

Choose the three cube roots of unity as an exact representative. For a pair omitting the root z, let X₀=|f⟩⟨f|−|n⟩⟨n|+S(f,g). A witness is

    ρ = I/3 + [X₀ + (59/(8√5)) S(f,z n)]/32.

The verifier checks all three full-rank states. In each included list only 1 and 3 are tied. The shared gap is √46/384 in every pair. The witness scale and sign demonstrate existence. Neither is prescribed by the constraints.

The three residual terms sum to zero, so for any common candidate

    maxᵢ |tr(ρ Bᵢ)| ≥ (59/69) |tr(ρD)|.

This bound is sharp. I/3+X₀/32 attains it, with every local list internally all-distinct. At least one private gap must be at least 85.51% of the shared gap. If every private gap is at most ε, the shared gap is at most 69ε/59. There is no absolute size floor for a free shared distinction.

## A stronger consistency check with fixed local data

To test whether changing private scores between pair trials accounts for the conflict, use a **separate example** on the same three copies. For a pair omitting z set

    σ = I/3 + [X₀ − 2 S(g,z n)]/32.

Every ray's g and n coefficients in the displayed frame are real before placement. For the included root w, Re(conjugate(z)w)=−1/2. Thus the added term gives exactly the same contribution in every included list. The seven scores in local order 0 through 6 are approximately

    (0.343466575, 0.360690725, 0.325804258, 0.345588164,
     0.288144435, 0.364583333, 0.347668669).

The formulas, not the rounded values, define the common target. Each pair has rank eight on the eight-dimensional real traceless Hermitian space. Its solution at trace one is unique. The omitted list disagrees with that solution. Stacking all three systems leaves coefficient rank eight and raises augmented rank to nine, ruling out even a trace-one Hermitian solution. All three pair witnesses are full rank by the verified bound tr(X²)<100 for each perturbation numerator X. The score values are fixed for this second test only. All-distinctness on its own is compatible, as the first control demonstrates.

## What precisely forces the contradiction?

In any finite joint span define D as the shared projector difference and Bᵢ as the private differences. For these ties and this single required distinction, impossibility is equivalent to

    D belonging to the real linear span of the Bᵢ.

Necessity follows by subtracting D’s orthogonal projection onto that span in the trace inner product. A nonzero remainder H is traceless and satisfies tr(HBᵢ)=0 and tr(HD)=tr(H²)>0. Then I/d + δH in dimension d works for sufficiently small δ. Sufficiency follows by linearity. The criterion is invariant under independent reversal of any difference. It needs no choice of magnitudes or preferred signs. It is a test of feasibility, not a proposed physical optimization.

For these copies with arbitrary unit residual vectors nᵢ perpendicular to f,g, the criterion reduces to zero belonging to their **real affine hull**. Indeed, a real linear combination must cancel the residual vectors while its coefficients have nonzero sum, which can be rescaled to one. If the three residuals are independent, all three private ties and the shared distinction can hold together. The verifier supplies a five-dimensional control. The same local geometries and shared rays alone do not determine the joint placement.

## Arbitrarily large minimal conflicts and a sharp dimension limit

Fix any m ≥ 3. Choose the nᵢ as unit vectors at the vertices of a regular simplex centered at zero in the real space underlying the orthogonal complement of f,g. This requires real dimension m−1. For example, normalize the vectors obtained by subtracting the mean of the m standard basis vectors from each one and isometrically embed their real span. Then Σnᵢ=0 and Re⟨nᵢ,nⱼ⟩=−1/(m−1) for distinct vertices. No particular imaginary inner products are required.

The sum of all Bᵢ is (59m/69)D. All private ties together therefore erase the required shared distinction. Delete any vertex j. With d the joint complex dimension, set

    Hⱼ = S(f,g) + (m−1) 59/(16√5) S(f,nⱼ).

The states I/d + δHⱼ for sufficiently small nonzero δ satisfy every remaining tie while keeping the shared gap nonzero. Indeed, the ratio of each private gap to (59/69) times the shared gap is given by the factor 1+(m−1)Re⟨nᵢ,nⱼ⟩, zero for i different from j and m for i=j. The witness for a deletion also serves all its subsets. This extension concerns the tie and distinction test, not the separate fixed-table example.

In a joint space of complex dimension d the real residual space has dimension 2(d−2). A minimal family whose real affine hull contains zero must be affinely independent. Otherwise one point could be deleted without changing that hull. Hence **m ≤ 2d−3** for a minimal conflict of this form. The simplex attains equality. Equivalently the minimum allowed ambient dimension for this construction with m indispensable constraints is 2+ceil((m−1)/2). This bound applies to the common-plane copies and tests defined here. It is not a bound for general quantum compatibility problems. The verifier checks the simplex identities and every single-deletion witness through m=12. The proof covers all m.

## Implications and limits

The [earlier two-list census](QUALITATIVE_JOINT.md) used a different placement with two distinct derived intersections. The present example uses three copies with a common derived intersection and does not derive their existence from two. Pairwise feasibility therefore fails as a general test of collective feasibility even inside the R27 family. The premises supply private ties and a shared distinction. The geometry does not require those ties to occur. No particular tie is selected for release, and inconsistent assignments do not define a transition, interaction, time or physical resolution.

[Exact verifier](triple_compatibility.py) · [Frozen output](TRIPLE_COMPATIBILITY_REPLAY.txt). Run python triple_compatibility.py with SymPy, assertions enabled and the sibling dependencies of intersection_branches.py.
