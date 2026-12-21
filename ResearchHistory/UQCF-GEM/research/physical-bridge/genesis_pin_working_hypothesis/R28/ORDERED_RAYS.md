# When three ordered ray scores exclude their sharp ratio

F16 / Q02-R28-ORDERED-RAYS · 20 December 2026 MST · Conditional theorem and controls · [Prior frontier criterion](PARTICIPATION_FRONTIER.md)

## Question and scope

For three distinct rank-one projectors consider **all** density operators satisfying the order A≥B≥C of their three probabilities. Fix the labels for this sector. There are no further state constraints. Define α=min A and β=min B in this sector, X=B−β, Y=A−α. Suppose X can be positive. Minima and suprema describe the allowed set. No state has to seek or attain an optimum. The ratio is directed, from the middle excess to the largest score's excess. Other scores, changing labels across sectors and the original §4.35 constraints are different problems.

**Theorem.** If Λ=sup Y/X over X>0 is finite, then it is unattained at positive X exactly when

    0 < β < 1/2.

In that case the actual maximum ratio at fixed X decreases strictly by §4.35.1. The numerical thresholds are conclusions. No overlap value, equality of minima, phase, symmetry or dimension is specified. There is a real restriction in taking a fixed order sector of three ray probabilities. Quantum positivity by itself does not select one. The result is a classification, not a universal exclusion.

## Reduction without assuming the dimension

Only the compression of the state to the span of the three rays matters. If any orthogonal exterior is available, its probability can be represented by one extra scalar. Thus the score set is compact and convex even if the ambient space is infinite. The order is preserved by dilution with an exterior state. Finite Λ forces Y=0 whenever X=0, since mixing a violating point with any positive-X point makes the ratio unbounded. Thus all B minimizers also minimize A.

If the three rays are independent there is a unit vector r in their span orthogonal to the last two rays with A(r)>0, B(r)=C(r)=0. Hence β=0. With exterior space α=0. Even without exterior space A(r) is not minimal. Inside the plane perpendicular to the last ray choose a unit e perpendicular to r. Rotate r slightly toward e with phase making the interference in A nonpositive. A strictly decreases for small angles (choose a strictly negative cross term if possible, otherwise the A amplitude on e is zero). B becomes positive of second order, C stays zero and order persists. This contradicts finite Λ.

The rays must therefore span a plane. If an exterior exists, α=β=0. On the normalized plane sector B is bounded away from zero since B=C=0 there would annihilate two spanning rays. The plane sector is nonempty, containing the maximally mixed plane state. A/B attains its maximum there, and dilution leaves the ratio unchanged. This settles the β=0 case. The only remaining case is that the plane itself is the entire available space. Then 0<β≤1/2.

## Plane analysis

Use the [standard qubit Bloch representation](https://www.preskill.caltech.edu/ph219/Ph-CS-219A-Slides-2020/Ph-CS-219A-Lecture-3-Measurements.pdf). Let a,b,c be the unit Bloch vectors and v the state vector in the closed unit ball. A=(1+a·v)/2 and likewise for B,C. Write T=A−B and S=B−C. The two difference vectors are independent because a line cannot meet the unit sphere at three distinct points.

If β=1/2 the origin minimizes B and hence A. Express b=λ(a−b)+μ(b−c). This expression exists because both directions perpendicular to the differences are feasible and cannot lower B. Both coefficients are nonnegative because T,S can vary independently in a small positive quadrant. Then X=λT+μS and Y=X+T. Finiteness requires λ>0, and S=0,T>0 attains 1+1/λ.

Now take β<1/2 and a joint minimizer v₀. It has unit norm since radial expansion would otherwise reduce B. We must have S=0. If both inequalities were strict, local minimization of B in the ball would force v₀=−b and B=0. If T=0 and S>0, rotate v₀ toward a−b, which is perpendicular to v₀ and has negative inner product with b. B decreases with T positive and S still positive. This leaves two cases.

### Case 1. All scores tie at the minimum

Write b=−h v₀+λ(a−b)+μ(b−c), h=1−2β>0. Then α=β and

    X = h(1−v₀·v)/2 + λT + μS,       Y = X+T.

Both λ and μ are nonnegative. To see this, choose any tangent vector d at v₀ giving either (T,S)=(1,0) or (0,1) under the linear difference map. Normalize v₀+t d for small t>0. The first term is quadratic, the chosen gap linear, so a negative coefficient contradicts minimality. The first choice also rules out λ=0 by finiteness. Thus Λ=1+1/λ, approached along S=0. At every positive X the first term is strictly positive, proving nonattainment. The same identity bounds the deficit ΛX−Y below by h T²/(λ‖a−b‖²), since ‖v−v₀‖²≤2(1−v₀·v).

### Case 2. Only the two lower scores tie

Let m=(b+c)/2, d=b−c, and T(v₀)>0. Then m≠0 since β<1/2. In the disk d·v=0, B is locally minimal at v₀, so v₀=−m/‖m‖. A is also locally minimal there. Its projection onto that disk's plane must therefore be k m with k≥0, including zero. Thus a=k m+w d. The strict gap gives k<1. A small rotation toward d preserves order, forcing w≥0 by minimality of A. Since a and b=m+d/2 have equal norm and m is nonzero, w>1/2.

    D = (‖m‖+m·v)/2,       X = D+S/2,       Y = kD+wS.

Consequently Λ=2w. Rotation toward d gives linear S and quadratic D, approaching that ratio. But 2wX−Y=(2w−k)D>0 whenever X>0, proving exclusion. The two floors differ in this case. This completes the proof.

## Exact witnesses and boundary controls

Take the planar unit vectors (1,0,0), (3/5,4/5,0), (0,−1,0). Multiply each by √(1−h²) and add (0,0,h). These are asymmetric, nonorthogonal, noncommuting projectors for both tested heights. The coefficients are λ=1/2 and μ=2/3.

| Height | Common minimum | Ratio along the tested positive T, zero S family | Contact |
|---|---:|---|---|
| 0 | 1/2 | 3 | Yes |
| 4/5 | 1/10 | (40t+9)/(40t+3), t>0 | No |

The example parameter t labels states, with no time interpretation. For the second case choose Bloch vectors (5/13,12/13,0), (3/5,4/5,0), (3/5,−4/5,0). These give α=4/13, β=1/5 and unattained Λ=15/13. Padding the plane restores attainment for the recomputed floors. Three independent orthogonal rays give divergent ratios.

Run [ordered_rays.py](ordered_rays.py) with Python 3 and SymPy, assertions on. [Exact output](ORDERED_RAYS_REPLAY.txt). The symbolic controls illustrate the analytic proof. They do not establish priority, physical realization or initiation. The next falsifier is a positive-contact triple with finite bound and 0<β<1/2.

## Removing the fixed labels changes the answer

Now sort the same three probabilities separately at every state, calling the largest A and the median B. Recompute α,β on the union. In this problem **no finite sharp ratio is excluded**. Sorting need not produce a convex score set, so we give a direct proof.

* For three independent rays use r and the nearby rotation in the reduction above. The largest score decreases, the median tends to zero through positive values, and A(r)>α. Hence the ratio diverges.
* For a plane with exterior, the median is positive on all normalized plane states because any two rays span it. The maxima of A/B on those states exist by continuity. Both scores scale equally under dilution and both minima are zero.
* For the plane alone, the median is the minimum of the three pairwise maxima. A pair b,c minimizes its maximum at the negative unit bisector v₀=−m/‖m‖, m=(b+c)/2, when m≠0. Indeed the maximum dominates the mean, which is minimized there with equality. Choose a closest pair, maximizing b·c among all pairs, so m≠0. This gives the smallest such pair minimum and hence β. The remaining ray a satisfies a·m≤b·c<‖m‖². Thus A is uniquely the score of a near v₀ and B is the maximum of the other two. The largest score cannot be minimal there. Moving slightly toward −a strictly lowers it (v₀≠−a), with the ordering of the top score unchanged. Along this segment the median strictly exceeds β by uniqueness of the minimizing pair state for b,c, and tends to β. The ratio therefore diverges.

This removes the label ordering premise for the negative conclusion. The three rank-one probabilities, the choice of largest versus median excess and the full quantum state domain remain specified. The fixed-sector positive theorem need not extend to other notions of participation.
