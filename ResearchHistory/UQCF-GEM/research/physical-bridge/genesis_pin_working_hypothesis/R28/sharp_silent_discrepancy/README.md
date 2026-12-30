# The least signed discrepancy that permits silence

**F16/Q02-R28-SHARP-SILENT-DISCREPANCY · working §5.6.80.1.1 · 24 December 2026 UTC.** [Scope](SCOPE.md) · [replay](REPLAY.txt). This solves the optimization left open in [§5.6.80.1](../silence_discrepancy/README.md).

The minimum relative signed error is **1.42807938820939…%**. Its exact value d★ is the algebraic number specified in [ROOT.md](ROOT.md). A configuration with five independent rows attains it. If all six rows must be independent, every silent example costs strictly more, yet examples come arbitrarily close. The distinction concerns attainment. There is no further positive gap.

The result uses the specified comparison and weighting. A smaller discrepancy excludes zero response. An error above the threshold does not by itself force silence. No physical initiation, ordering or difference between two responses follows.

## What has to be held fixed?

Take the complex weighted six-slot model [276–278], its 30 prior comparisons, seven scalar stock tests, both null matrices and exact logical Gram, with the same designated response and norm as [the earlier proof, §1](../silence_discrepancy/README.md). Its weighted 3 by 2 rows are A₀,R,U,A₃,V,S. Put a=9/14, b=5/14, D=diag(a,b), τ=√15/7, F=S/√3 and Z=V/√3. All norms on matrices below are Frobenius unless indicated.

    W = 22 R†R + 66 F†F + 21(R†F+F†R),   G = U†U+3 Z†Z
    W+G+A₀†A₀+A₃†A₃ = 24D
    K = (R+F)†U + Z†(R+3F),    K★ = τ e₂ e₁†,    d_rel = ‖K−K★‖/τ.

The two real priors enforce Δ=K−K★=[[δ,ζ],[−ζ,−δ]] for complex δ,ζ. Silence puts the columns of A₀,R,U in the designated plane, with projector P. Our lower bound uses the norms ‖R‖²=a, ‖F‖²=b/3, Tr G=1 and the zero real cross traces of R†F and U†Z. It also uses that P(3R/2+F) has a kernel. The first full null gives this because A₀ is nonzero in that plane. The second full null is unnecessary for the bound, and our witnesses satisfy it.

[The rank identity](RANK.md) shows that at silence relative rank loss is **equivalent** to the first full null under the actual tests. Partial loss from two directions to one is incompatible with silence even at arbitrary signed error or Gram disturbance. Hence either first requirement gives the same answer, with or without the second null. If neither first requirement is imposed, the [calibrated silent example](../intrinsic_relative_rank/TRIPLET.md) attains zero discrepancy at rank six, with the second null intact. The price therefore depends on which relationships are retained.

## Proof for arbitrary complex orientations

Use the [kernel coordinates of §5.6.80.1, §2](../silence_discrepancy/README.md). There is an orthonormal change of logical basis Q=diag(1,exp(iφ)) O with

    O = [[1,−t],[t,1]] / √N,    N = 1+t²,    0 ≤ t ≤ √(3/13) < 1/2.

In that frame, marked by primes, P F′₂=−3R′₂/2. Indeed the kernel gives the second column, and column phases make the real rotation possible. For v=‖R′₂‖², the cross trace gives Re⟨R′₁,F′₁⟩=3v/2. Thus 24(a+b t²)/N ≥ 22a+41v+66‖F′₁‖², ruling out an infinite slope and giving the stated range. K′=Q†KQ and D′=Q†DQ.

1. **At t=0** use the original coordinates. The [aligned argument](ROOT.md) proves d_rel ≥ d★ and constructs equality. Here the prime basis differs only by phases. The construction does not assume invertibility.
2. **For 4/25 ≤ t ≤ 1/2**, the last rational matrix certificate of [the earlier proof, §§3–4](../silence_discrepancy/README.md) works unchanged with the stronger test radius 14281/10⁶. [far.py](far.py) rechecks the full interval with this substitution, including the two phase signs. Thus d_rel > 0.014281 > d★ there.
3. **For 0 < t ≤ 1/5** the following phase-sensitive certificate proves strict inequality. These closed upper ranges overlap. The only possible equality has already been constructed.

### A quadratic inequality near alignment

Use the root constants from [ROOT.md](ROOT.md) and real parameters

    (A,C,Y,k₀,l₂,m₂,n₂) = (.325,.011,.038,.021,.222,.460,.394).
    p = exp(iφ),    o = p²,    Λ = [[r,Yt],[Yt,k₀ t²]]
    H = conj(p) [[t(A+o C), B o],[1,t(D₀+o E₀)]].

Here D₀,E₀ are determined below. The code [near.py](near.py) calls C, k₀, D₀, E₀ respectively Z, k, D, E. It verifies r k₀>Y², so Λ is positive. The needed inequality, with the real Frobenius pairing, is

    2⟨H,K′⟩ ≤ (L+l₂t²)a + (m+m₂t²)b/3 + α + 24 Tr(Λ D′).

To prove it, before substituting the stocks, subtract the left side from

    (L+l₂t²)‖R′‖² + (m+m₂t²)‖F′‖² + 2(n+n₂t²) Re Tr(R′†F′)
       + α Tr G′ + 2u Re Tr(U′†Z′) + Tr(Λ(W′+G′)).

The positive anchor terms give the final upper estimate. It suffices to show each pointer coordinate in this difference has a nonnegative Hermitian form.

Write U′ and Z′ as new variables multiplied on the right by diag(conj(p),p). In the plane use variables (R₁,F₁,U₂,Z₂,R₂,U₁,Z₁) in that order, suppressing primes and using the new U,Z. Outside it use (F₁,F₂,Z₁,Z₂). The function forms in [near.py](near.py) assembles the two matrices directly. For example the two mixed terms use coefficients

    [[t(A+conj(o) C), B],[1,t(o D₀+E₀)]]       for (R+F)†U,
    [[t(o A+C), B],[1,t(D₀+conj(o) E₀)]]       for Z†(R+3F).

The Gram term on U,Z has upper cross entry Yt o. Consequently both matrices M=M₀+tM₁+t²M₂ are affine in the real and imaginary parts of o. At t=0 their kernels have the respective row bases

    V_in  = [[x,j,c,l,0,0,0],[0,0,0,0,y,h,d]],
    V_out = [[0,w,q,0]].

To ensure VM₁V†=0 only a single complex cross entry requires cancellation. Put

    C₀ = Yy(−19x/2−78j)−(x+j)Ah−(x+3j)Cd
    C₁ = Y(ch+3ld)−(x+j)Ch−(x+3j)Ad
    P₀ = 7yl/2,    P₁ = yc/2.

Choose D₀,E₀ by [[P₀,P₁],[P₁,P₀]] times (D₀,E₀)ᵀ = −(C₀,C₁)ᵀ. The verifier checks invertibility and identifies the cross entry as the first residual plus conj(o) times the second. This cancellation holds exactly.

Let J consist of standard coordinate rows omitting positions 1,5 inside or 2 outside (one-based). Stack J over V/t. This is invertible since x,y,w are nonzero. Congruence gives a quadratic polynomial matrix with blocks

    J M J†,    J(M₁+t M₂)V†,    its adjoint,    V M₂ V†.

Call it S(t). On [0,T] with T=1/5 it is a convex combination of the three matrices S(0), 2S(T/2)−(S(0)+S(T))/2, S(T), with weights (1−t/T)², 2(t/T)(1−t/T), (t/T)². Test these matrices at o=1+i and −1+i. Conjugation gives the other two square corners. Convexity gives the entire unit circle. The affine expressions at the square corners are only test matrices.

For all twelve matrices the verifier encloses every real and imaginary component with rational intervals from the root box. Each lower triangular component rounded down on a 10⁻⁷ grid is within 2×10⁻⁷ per real part and per imaginary part. The Hermitian row-sum error is below 10⁻⁵ in dimensions at most seven. Subtracting 10⁻⁵ times the identity from the rounded matrix still gives strictly positive exact leading minors. This proves the inequality over the whole range.

### Compare the support with its cost

Set M=N Q H Q†, U₀=A−D₀, V₀=C−E₀. Direct multiplication gives

    M₂₁ = 1+t²(U₀+o(V₀−B)),     M₁₂ = B+t²((U₀−1)/o+V₀)
    p(M₁₁−M₂₂) = t[(1−t²)(U₀+o V₀)−2(1+Bo)].

Suppose ‖Δ‖ ≤ √2 k with k from ROOT.md. Then |δ|²+|ζ|² ≤ k². By Cauchy–Schwarz the scaled cost of the error is bounded by

    2 |⟨M,Δ⟩| ≤ 2k √[(1−B+f t²)²+g²t²]
    f=|U₀−V₀|+|V₀−B|+|U₀−1|,    g=|U₀|+|V₀|+2(1+B).

The scaled support gap at the exact target equals 2τ Re M₂₁ minus N times the right side of the quadratic inequality. Write it as g₀+g₂t²+g₄t⁴. With b₀=α+La+mb/3+24ar, the coefficients are

    g₀ = 2τ−b₀ = 2k(1−B)  by aligned equality,
    g₂ = 2τ(U₀+Re(o)(V₀−B))−[b₀−24(a−b)r+l₂a+m₂b/3+24(k₀b−2Y(a−b))],
    g₄ = −(l₂a+m₂b/3+24k₀a).

For Re(o)=±1, and hence throughout, [near.py](near.py) certifies

    g₂ + min(0,g₄) T² − g₀[2(1−B)f+f²T²+g²]/[2(1−B)²] > 1/50.

The tangent bound √(1+s) ≤ 1+s/2 for s≥0 makes the support gap strictly larger than the allowed error for every t>0 in this sector. This contradicts the quadratic inequality.

## Equality, reproducibility and limits

[Equality analysis](RIGIDITY.md) determines every minimizer up to a common plane-preserving unitary and anchor phases. Each has stack rank five. [The limiting family](FULL.md) proves rank-six nonattainment with the same infimum and supplies an explicit invertible witness. There is no premise of invertibility in the unrestricted result.

Run **sh replay.sh** with Python 3, SymPy and NumPy. Exact root, phase, rank, far-sector and interval checks are followed by a floating-point 27-dimensional consistency check. [controls.py](controls.py) includes reversed-phase negative controls. Search suggested coefficients. Only the proofs and exact enclosures certify the minimum. A cheaper silent example in this domain, a rank-six equality case, or a failed certificate would challenge the respective conclusion.

This is a threshold for one signed matrix with Gram fixed. The independent optimization of Gram disturbance at exact K and the joint tradeoff remain separate questions.
