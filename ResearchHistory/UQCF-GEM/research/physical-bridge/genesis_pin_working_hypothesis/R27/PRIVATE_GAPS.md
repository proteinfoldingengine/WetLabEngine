# Are private equalities compulsory?

F16 · proposed Q01-R27-PRIVATE-GAPS · GPT · 20 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**No. At every possible nonzero shared gap a state exists with every private pair unequal.** In fact, testing the projectors of the existing original rays as states gives a uniform lower bound on every private gap. Allowing general density matrices removes that particular floor. Positivity then gives sharp thresholds for how many equalities can coexist.

## Variables and exact range

Use the [overlapping copies of Section 4.16](TRIPLE_COMPATIBILITY.md) at archive strength, with a common strongest pair and its common intersection. For S(f,v)=|f⟩⟨v|+|v⟩⟨f| the shared and private projector differences are

    D = K S(f,g),          Bᵢ = aD + K b S(f,nᵢ),
    K = √46/24,            a = 59/69,         b = 16√5/69.

Here f,g are orthonormal in the common plane and the nᵢ are unit vectors perpendicular to it. Their mutual placement is free. Signs follow the inherited local indexing. Swapping the two rays in a pair does not affect a tie or an absolute gap. For any density operator ρ write d=tr(ρD), pᵢ=tr(ρBᵢ), x=d/K. The **entire attainable set** is

    pᵢ/K = a x + b Re⟨nᵢ,w⟩,         x² + ‖w‖² ≤ 1,

where w belongs to the complex orthogonal complement of the shared plane. Equivalently, use its underlying real space with scalar product Re⟨·,·⟩. In particular K is the largest attainable absolute shared gap.

To prove necessity, write ρ in blocks along f and its complement. For q=⟨f|ρ|f⟩ and off-diagonal column z, positivity of each two-coordinate principal minor gives ‖z‖² ≤ q(1−q) ≤ 1/4 after summation. Resolve 2z into its g component and residual w. Only the real part x of the g component enters. Conversely, for v=xg+w of length s≤1, mix (f+v/s)/√2 and (f−v/s)/√2 with weights (1+s)/2 and (1−s)/2. This realizes 2z=v. At s=0 the pure f state suffices. These are algebraic witnesses, with no mixing operation assumed physically available.

Taking w=0 gives pᵢ=ad for every i. Therefore no fixed d≠0 requires even one private equality. This control may use a rank-two state, but for any |x|<1 one may use a small admixture of the normalized identity and a correspondingly larger |x| in the witness to obtain full rank at the same d. At d=0, finitely many private ties can all be avoided by choosing w outside their finite union of proper real hyperplanes.

## Testing only the rays already present

Each original ray projector can itself be evaluated as a candidate density operator. This test adds no new ray. For a shared endpoint the absolute shared and private gaps are 69/864 and 59/864 respectively. For a private original in copy j the absolute shared gap is 59/864. Put u+iv=⟨nⱼ,nᵢ⟩. After multiplying by the sign of d, the private gap on copy i is

    [3481 + 1280(u ± v)] / 59616.

The two signs cover the two private originals. These formulas follow by substitution of the signed intersection columns in the previous proof. Since u²+v²≤1, every original ray gives

    sign(d) pᵢ ≥ (3481−1280√2)/59616 > 0,
    |pᵢ|/|d| ≥ (3481−1280√2)/(69·59) ≈ 0.41041676.

The universal minimum over placements is attained on the unit circle with u ± v=−√2. The three derived intersection rays each have d=0, so none supplies the required nonzero shared difference. Sign agreement uses the inherited ordering and is invariant under simultaneous reversal.

The choice of candidate states matters. In one copy the mixture (59P₁+69P₂)/128 has p=0 and d=−10/864. The half mixture of the same two original projectors has p=5/864 and d=−5/864. Thus even the convex hull of existing rays admits a tie or sign reversal. The original-ray bound is not a general law for density operators.

## A sharp criterion for any chosen set of ties

Let r be the Euclidean distance from zero to the **real affine hull** of the selected nᵢ. For any nonempty subset of private pairs, all selected pᵢ can vanish at a given shared gap exactly when

    |d|/K ≤ b r / √(a²+b²r²).

Indeed the tie equations require Re⟨nᵢ,w⟩=−ax/b throughout their affine hull. Its closest point n* to zero is orthogonal to all its difference directions. If r>0 the shortest possible w is −ax n*/(b r²) by Cauchy–Schwarz. Substitution gives the inequality and an attaining state. If r=0 only x=0 works. This extends the previous zero-versus-nonzero test to every scale. The distance computes feasibility and imposes no physical optimization.

At a nonzero boundary with the selected set and signed shared gap fixed, w is unique and x²+‖w‖²=1. The positivity proof then forces q=1/2 and the complementary block to equal zz†/q, since the positive Schur remainder has trace zero. The unique realizing state is the pure ray (f+xg+w)/√2. This conditional uniqueness does not imply that the boundary is reached.

## Three-copy result and larger families

For m centered regular simplex directions and a subset of k vertices, r²=(m−k)/(k(m−1)). Their mean is the closest point because the Gram matrix has equal row sums. In the equally spaced three-copy example the squared thresholds for two ties and one tie are 320/3801 and 1280/4761. Write s=|d|/K.

| Shared fraction s | Maximum number of simultaneous private ties | Minimum number of private distinctions |
|---|---:|---:|
| 0 | 3 | 0 |
| 0 < s ≤ √(320/3801) | 2 | 1 |
| √(320/3801) < s ≤ √(1280/4761) | 1 | 2 |
| √(1280/4761) < s ≤ 1 | 0 | 3 |

The absolute thresholds are about 0.0819962 and 0.1465290. The fractions 0.2901523 and 0.5185085 refer to the maximum shared score gap K. They are neither population fractions nor event probabilities. The single-pair threshold b applies to any placement. Above it every private gap has the shared sign, since sign(d)pᵢ ≥ K(a|x|−b√(1−x²)) > 0.

These counts bound what is permissible at a specified strength. With strength free there is no need to occupy a particular interval. Neither the geometry nor positivity initiates a transition, selects a state or supplies an interaction. The previous pairwise-compatible triple conflict still requires supplied private ties.

## Verification

Run python private_gaps.py with SymPy and assertions enabled beside the dependencies of intersection_branches.py. The [verifier](private_gaps.py) checks the operator coefficients, original rays, mixture controls, threshold witnesses, continuous no-tie control and simplex distances through m=12. [Frozen output](PRIVATE_GAPS_REPLAY.txt). The general range and boundary arguments are analytic.
