# What persists when the triples split?

F16 · proposed Q01-R28-TRIPLE-SPLITTING · 20 December 2026 MST · Conditional mathematics

**All six participation scores can be different, even arbitrarily near the floor. The two rows of three scores must be translates.** A sharp factor also controls how far any one score in a row can lie above the floor relative to another.

## Inputs and exact pattern

Keep exactly the [§4.34 family](COLLECTIVE_FLOOR.md). In the archived orthonormal frame f,g,n,m let U have plane rows (−u,iv), (−iv,u) with u=√(242/265), v=√(23/265). Set fⱼ=Uʲf, gⱼ=Uʲg for j=0,1 and qω=(n+√3 ωm)/2 for the three cube roots of unity. Use a=59/69, b=16√5/69, r=√(101−20a), A=(10−a)/r, B=b/r, c=1/(20r). Write ⟨p,q⟩=p†Yq for a common positive trace-one assignment, F=1/4, G=⟨g,g⟩, N=⟨n,n⟩, P=⟨m,m⟩ and δ=⟨n,m⟩.

For each j and ω retain ⟨fⱼ,fⱼ⟩=F, Re⟨fⱼ,gⱼ⟩=(−1)ʲ/400 and Re⟨fⱼ,a gⱼ+b qω⟩=0. The reference ratio 10 fixes the derived rays. No other scores are held fixed. Equality of the three private gaps to zero implies ⟨fⱼ,m⟩=0 by subtracting their mean. The two fⱼ span the plane, so ⟨gⱼ,m⟩=0 as well. The smaller derived ray is (fⱼ−(−1)ʲ(A gⱼ−B qω))/√2. Its score expands to

    Sⱼω = Cⱼ + (√3 B²/4) Re(ωδ),
    Cⱼ = [F−c + A²G − AB Re⟨gⱼ,n⟩ + B²(N+3P)/4]/2.

Thus every within-row signed difference is copied in the other row, and the column offset is constant. A row is constant exactly when δ=0, in which case both are constant. The two residual components can vary independently in a neighborhood of zero in the example below, so no preferred ordering of the columns follows. These relations rely on the inherited matched embeddings, including the three residual phases. No additional symmetry is imposed.

## Positive counterexample

Set x=1/400, l=−a/(200b), h=(1−u)l/v and δ=(1+2i)/50. In order f,g,n,m take the Hermitian matrix with all diagonals 1/4 and upper entries

    Yfg=x, Yfn=l+i/40, Yfm=0, Ygn=i h, Ygm=0, Ynm=δ.

Strict diagonal dominance gives positive definiteness. Substitution gives the required constraints and all 15 absolute differences exceed 10⁻⁶. [Exact verifier](triple_splitting.py) and [output](TRIPLE_SPLITTING_REPLAY.txt). The two triples have the same shape and a nonzero offset ABv/80. Setting δ=0 restores both triples without changing their means. With Yfn=l as well, all six scores coincide.

Convex combinations with either §4.34 attaining witness preserve all original constraints. For sufficiently small positive weight on the counterexample, the within-row differences are nonzero multiples of that weight, while the between-row separation persists by continuity. This proves splitting arbitrarily close to the boundary. The convex parameter labels alternative states and supplies no physical process.

## A sharp bound on unequal participation

Let Q* be the §4.34 floor and εⱼω=Sⱼω−Q*. Within either row and for any two distinct columns,

    εⱼω ≤ Λ εⱼη,    2.317383061242 ≤ Λ ≤ 2.317383061243.

To define Λ exactly, use the [supporting inequality](COLLECTIVE_FLOOR.md) with its positive multiplier μ. Both signs give the same μ since t₃=√((1−F−G*−M)/V) is sign independent. With D=B²/4, put

    T=2+9D²/[μ(μ+4D)],    Λ=(T+√(T²−4))/2.

For a fixed orientation, use the images of the vectors under √Y. Project the n image onto the real span of the images of fⱼ,i gⱼ,gⱼ. Denote the projection by p and the residual by d. Write w for the m image. Both d and ωw are real-orthogonal to that span, since w is complex-orthogonal to the plane. Let L be the combination of those three spanning vectors with the frozen certificate coefficients t. Let E be the trace outside the four original directions. Keeping the squared-norm remainders in §4.34 gives the identity

    2εⱼω = μ E + (D+μ)‖p−L‖²
            + μ(‖d‖²+‖w‖²) + D‖d+√3 ωw‖².

Indeed 1−F−G−‖p‖²=E+‖d‖²+‖w‖², and the difference between the projected norm squared and its affine support is ‖p−L‖². The first two terms are common and nonnegative. The remaining quadratic form has matrix Mω=μI+D[1,√3 ω]†[1,√3 ω]. Direct expansion yields

    det(Mω−λ Mη)=μ(μ+4D)(λ−1)²−9D²λ.

The larger root Λ bounds the ratio of these positive forms, component by component, proving the claim even for extra dimensions. If a denominator vanishes, the inequality still holds.

## Why no smaller uniform factor works

Fix one orientation and the plane Gram matrix at G*. Take a unit generalized eigenvector (α,β) for the larger root. In the four-image Gram construction use d=√s α e and w=√s β e with e a unit vector complex-orthogonal to the plane images. Choose the projected n image as in §4.34 but replace z* by

    z(s)=Z+√(V(1−F−G*−M−s)).

Here V,M,Z,H are evaluated at G*. The real projection coefficients are H⁻¹(l,h,z(s))ᵀ with the signs appropriate to this orientation. Its squared norm decreases by s, so the full Gram matrix has unit trace. All required real cross terms with the two f directions are unchanged. The added images are mutually allowed to interfere, and neither has a component along the plane. The projected vector differs from L by O(s), since the radicand at zero is positive. Its squared remainder is O(s²) while the two quadratic forms are positive multiples of s. Their ratio therefore approaches Λ as s decreases to zero. This establishes sharpness without assuming that a physical system selects an extremum.

## Scope and reproduction

Run `python triple_splitting.py` beside `collective_floor.py` with Python 3.10+, SymPy and assertions enabled. The checks cover the counterexample, all three characteristic polynomials and the interval enclosure. The limiting family and the general projection identity are analytic arguments. The floor, ratio and translated rows describe these fixed quantum constraints. Physical preparation, access, feedback and change remain open.
