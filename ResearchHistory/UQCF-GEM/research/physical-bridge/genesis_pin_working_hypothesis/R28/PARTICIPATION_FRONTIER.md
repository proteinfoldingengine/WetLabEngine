# When does the sharp participation ratio decrease?

F16 / Q02-R28-PARTICIPATION-FRONTIER · 20 December 2026 MST · Conditional mathematics and counterexamples · [§4.35 baseline](https://github.com/proteinfoldingengine/WetLabEngine/blob/a814c0a7adaf52fa017b8671935f26cfaae26bf9/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Earlier quadratic proof](NOVELTY_AUDIT_02.md)

**Answer.** Quantum consistency alone does not imply even a finite relative bound. When the allowed score pairs form a compact convex set with a simultaneous minimum, the sharp ratio cannot increase with the denominator excess. Strict tightening is equivalent to the absence of any positive-excess maximizer of the global ratio. Even when strict tightening holds there is no universal quadratic correction.

## What is being compared

Use §4.35's two ordered scores in one row. Let X and Y be their nonnegative excesses above the common minimum. Compare Y/X at fixed X>0, without following a path. The upper envelope describes all allowed configurations. It does not assert that any state realizes an optimization physically. The result does not concern an unspecified measure of total participation. A similar argument works for other affine horizontal coordinates vanishing at the simultaneous minimum.

## Three levels of restriction

**1. No extra state constraints.** Take the rank-one projectors onto e₀ and (e₀+e₁)/√2 in three dimensions. Both probabilities vanish on e₂. The diagonal state (t,1−t,0) gives X=t and Y=1/2. Thus arbitrarily large ratios occur with positive denominator. The projectors overlap and do not commute.

More generally, for two bounded finite-dimensional effects on the entire density set subtract each minimum eigenvalue times I to obtain positive A,B. Assume a simultaneous minimizer and A nonzero. A finite Y/X bound exists exactly when ker A is contained in ker B. Otherwise mixing a violating kernel vector with a positive-X state makes the ratio unbounded. With containment, B vanishes on ker A. On the support of A the largest eigenvalue of A^(-1/2) B A^(-1/2) is the best bound by the Rayleigh quotient and is attained by a normalized A^(-1/2) image of a top eigenvector. Mixing this state with the simultaneous minimizer keeps the ratio constant all the way down to arbitrarily small positive excess. Consequently a finite ratio cannot tighten immediately on the entire finite-dimensional state set. No specific dimension is needed for this conclusion.

**2. Exact criterion on constrained sets.** Let K be any compact convex set of nonnegative score pairs containing (0,0), with maximum X=M>0. This includes affine scores on closed convex finite-dimensional quantum families with a simultaneous minimum. Suppose Λ=sup Y/X over X>0 is finite. Convexity then excludes (0,Y) with Y>0 by the same mixing argument. Put

    f(t)=max {Y : (t,Y) in K},     R(t)=f(t)/t,     0<t≤M.

Compactness gives maxima. Convexity gives concavity of f and f(0)=0. Scaling any maximizing pair toward the origin proves R(s)≥R(t) for 0<s<t. If equality holds at s<t, put r=R(t). For 0<u<s express s as a strict convex combination of u and t. Concavity forces f(u)≤ru, while scaling gives f(u)≥ru. Thus R equals Λ=r throughout (0,t]. Conversely any positive point attaining Λ gives an initial constant interval. Hence:

* R is strictly decreasing on (0,M] exactly when the supporting line Y=ΛX meets K only at the origin.
* Otherwise R is constant at Λ through the last positive point of contact and strictly decreases afterwards, if any interval remains.

The [§4.35 correction](NOVELTY_AUDIT_02.md) rules out positive contact in its own family. Thus its **actual optimal ratio** strictly decreases, a stronger statement than displaying a decreasing upper estimate. For arbitrary exterior dimension all scores and constraints there see only the four-dimensional compression and its missing trace. One extra scalar block represents that trace, so the score image is still compact. No physical mixing process is required. If admissible arrangements do not include the convex combinations, the scaling step needs separate justification.

**3. Same six rays, distinct outcomes.** The following witnesses use supplied affine slices solely to refute universality. They are not the original §4.35 constraints. Fix any integer k≥1 and a in [0,1]. Set C=8+2k. Use a real block-diagonal matrix divided by C, with five scalar entries

    1+x, 1+2x−y, 1, x−y, 1−x,

followed by k two-by-two blocks and one scalar padding entry making the unscaled trace C. Put z₀=x, zₖ=y. Block i is

    [[1, bᵢ zᵢ₋₁], [bᵢ zᵢ₋₁, zᵢ]],    bᵢ=1 for i<k, bₖ=a.

Use 0≤zᵢ≤x for intermediate indices 0<i<k. All constraints defining the slice are affine except positivity itself. The last diagonal and scalar entries force 0≤y≤x≤1. Padding is at least one since the five entries total 4+3x−2y≤7 and each block contributes at most two. The determinant conditions imply

    a² x^(2^k) ≤ y ≤ x.

Every point of this interval is feasible by zᵢ=x^(2^i) for intermediate i. For fixed k the dimension 6+2k, normalization, six projectors and unique simultaneous floor state are identical for all a. For k≥2 the floor and a state at x=1/2 do not commute because the first two-by-two block changes its off-diagonal entry.

Take six unit rays (c,d,1)/√2 on the first three scalar coordinates, using (c,d)=(1,0), (12/13,5/13), (4/5,3/5), (3/5,4/5), (5/13,12/13), (0,1). All overlap, and no two projectors commute. Each score is

    1/C + [x+d²(x−y)]/(2C).

They share a strictly positive minimum 1/C. The first and last excesses are X=x/(2C), Y=(2x−y)/(2C). Even the entire six-score minimum and maximum excesses equal X and Y respectively. For x>y all six scores differ. Writing p=2^k gives the exact frontier

    R(X)=2−a²(2CX)^(p−1),    0<X≤1/(2C).

At a=0 the ratio 2 is attained at every positive X. At a>0 it is approached only at the minimum. The optimal deficit 2X−f(X) is exactly a²(2C)^(p−1) X^p. For k=2 this is quartic, defeating every positive uniform quadratic correction even within that one strictly tightening family. Increasing k rules out any fixed finite power proposed across all such slices. Varying a toward zero also removes any uniform positive coefficient at fixed k. This comparison makes no claim of a minimal representation.

## Attribution, tests and scope

Concavity of a value frontier and secant monotonicity are elementary convex analysis. See [Boyd and Vandenberghe, Convex Optimization, §§3.1 and 3.2](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf). The determinant construction uses standard [quadratic cone representations](https://docs.mosek.com/modeling-cookbook/cqo.html). The contribution under review is their application to §4.35 and the matched six-ray controls. Scientific priority is unassessed.

Run [participation_frontier.py](participation_frontier.py) with assertions enabled and SymPy. [Frozen output](PARTICIPATION_FRONTIER_REPLAY.txt). The controls cover both endpoints, three coupling coefficients, four powers, the common floor, projector overlaps, noncommuting states, trace and block positivity, and rejection below the last determinant bound at the witness intermediate values. The proofs for every intermediate choice and all k are analytic.

The strongest next test is to identify which existing constraints in §4.35 remove positive contact. Relax them singly and test the face Y=ΛX after recomputing the optimum. No geometry, population, interaction or passage of time is derived from these static examples.
