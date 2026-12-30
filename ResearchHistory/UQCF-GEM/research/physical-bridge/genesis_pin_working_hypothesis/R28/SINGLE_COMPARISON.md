# One quantum comparison and the sharp excess ratio

F16 / Q02-R28-SINGLE-COMPARISON · 20 December 2026 MST · [Predecessor §4.35.2](ORDERED_RAYS.md) · Conditional classification

## Result

Let A,B be the probabilities of two distinct rank-one projectors. Retain exactly one inequality U≥V between the probabilities of any two distinct rank-one projectors, which may reuse either or both of the scored rays. Allow every density operator satisfying it. Define α=min A, β=min B, X=B−β, Y=A−α. The direction of the ratio is Y/X for X>0. Here probabilities are expectations. No measurement process is invoked.

**The supremum is finite and unattained if and only if all three conditions hold:**

1. β>0.
2. Every B minimizer also minimizes A.
3. α>β.

Thus a single comparison can suffice. Equal minima exclude this mechanism. No choice of dimension, numerical strength, symmetry or complete order enters the test. Its hypotheses still select special relationships, and consistency alone does not enforce them. Minima describe the feasible set without supposing a state seeks them. Compactness of the four-ray compression with at most one exterior population ensures the extrema exist for A and B. The half-space contains a relative open set of states in that compression because U−V takes both signs, so B varies.

## Reduction to two dimensions

Write a,b,u,v for unit ket representatives in this paragraph. A finite bound forces condition 2. Otherwise mixing a violating B minimizer with a positive-X state makes the ratio diverge. Only the affine feasible set is used.

In dimension at least three, α=β=0 by taking vectors perpendicular to a,v or b,v respectively. Suppose the ratio is bounded. Every feasible vector orthogonal to b must annihilate a. If v is parallel to b, the entire orthogonal complement is feasible, impossible. Otherwise vectors perpendicular to b,v give a in span(b,v). If u has any component outside that plane, a unit vector in its direction outside the plane has B=V=0 and U>0. Perturb it within the orthogonal complement of b toward the nonzero projection of a onto that complement. Feasibility persists and A becomes positive, impossible. Hence all rays are in that plane.

Normalized plane states satisfying U≥V have B bounded away from zero. Otherwise the plane ray perpendicular to b would be feasible with positive A. Therefore A/B attains its maximum there, and arbitrary exterior population scales both probabilities by the same factor. This settles all larger spaces, including infinite-dimensional ambient spaces.

## Half-ball proof and classification

Now use lower-case letters for unit **Bloch vectors**, and x for a state in the closed unit ball. Write n=(u−v)/‖u−v‖. The only constraint is n·x≥0. A=(1+a·x)/2 and likewise for B. Let q=b·n.

* If q<0, x=−b is a strictly feasible B minimizer. It cannot minimize A because a differs from b. Thus the ratio diverges.
* If q=0, x=−b is on the rim. Unless it minimizes A the same divergence follows. For a common minimum, the restriction of A to the boundary disk implies a=r b+s n with r≥0. A rotation toward n implies s≥0. Distinctness forces s>0. Along x=−b cos θ+n sin θ the denominator vanishes quadratically and the numerator linearly as θ decreases to zero, giving divergence.
* If q=1, the whole boundary disk minimizes B. A cannot be minimized on that disk unless a=n, excluded. Thus the ratio diverges.
* Otherwise 0<q<1. Write p=√(1−q²) and b=p e+q n with e a unit vector perpendicular to n. The unique B minimizer is −e and β=(1−p)/2>0. For −e to minimize A it is necessary and sufficient that a=r e+s n with r,s≥0. Necessity follows by minimizing the tangential component over the boundary disk and testing a rotation toward n. Sufficiency follows directly from the coordinates below. If this fails the ratio diverges.

In the remaining case α=(1−r)/2. Set D=(1+e·x)/2 and S=n·x/2. Then

    X=pD+qS,    Y=rD+sS,    Λ=max(r/p, s/q).

Indeed D,S are nonnegative. The first ratio occurs on the boundary disk away from −e. A small rotation from −e toward n has S of first order and D of second order, giving the second ratio in the limit. Because D=0 forces X=0, positive contact is impossible precisely when s/q>r/p. Unit length and nonnegative coefficients make this equivalent to r<p, hence to α>β. This proves both directions, including r=0 or s=0. By [§4.35.1](PARTICIPATION_FRONTIER.md) exclusion implies strict decrease of the optimal ratio with X.

**Geometric cost.** Exact alignment of the tangential projections has been deduced from finite boundedness when β>0. It is fragile. Tilting a nonzero tangential projection away from e while keeping s fixed separates the minima and destroys boundedness. This is not a generic prediction for arbitrary triples.

## Sharp rate, including the best uniform constant

In the exclusion case define H=sp−rq>0, J=rp+sq and w=2X−p in (−p,1]. Write f(X) for the largest possible Y. Then

    f(X) = (r+Jw+H√(1−w²))/2,
    ΛX−f(X) = 2H X² / [q(1+pw+q√(1−w²))].

Fix b·x=w. Since a=J b+H(−q e+p n), Cauchy–Schwarz gives the first formula with equality at x=w b+√(1−w²)(−q e+p n). This is allowed because its n component qw+p√(1−w²) is nonnegative for w≥−p. The second formula follows from ΛX−Y=H D/q and rationalization. The denominator factor in parentheses is at most 2, attained at w=p. Hence the **best uniform** coefficient in Y≤ΛX−cX² is H/q. The limiting coefficient near the minimum is H/q³.

The underlying ellipse for two qubit observables is standard. Compare [Abbott, Alzieu, Hall and Branciard, equation (12) and Figure 1](https://arxiv.org/pdf/1512.02383). The additional steps here are the single-comparison restriction, the contact classification, feasibility of the maximizing arc and the excess-ratio coefficient. No priority claim is made.

## Removing premises from the previous witness

Keep the slack example of §4.35.2. In Bloch coordinates use a=(5/13,12/13,0), b=(3/5,4/5,0), c=(3/5,−4/5,0). The only comparison is B≥C. Both A>B>C and B>A>C occur. With e and n the first two axes, the floors are 4/13 and 1/5. One obtains

    Λ=15/13,    H/q=4/13,    H/q³=25/52.

For x=((t²−1)e+2t n)/(1+t²), t>0, the ratio is 5(5t+12)/(13(3t+4)). At t=1 the scores satisfy A>B>C, and for x=(4e+3n)/5 one has B>A>C. No complete order survives.

| Change | Outcome with recomputed minima |
|---|---|
| Keep B≥C, reverse the excess ratio | 39/25 attained on the disk away from the floor |
| Keep A≥B only, forward ratio | Unbounded. The B-zero state is strictly feasible and A can fall. This holds for every distinct scored pair by q<0 in the plane, or by restricting to that plane in larger spaces. |
| Keep B≥C, rotate a to (3/13,12/13,4/13) | Same two minimum values, different minimizing states, unbounded ratio |
| Keep B≥C and add an unused exterior ray | Both minima zero, maximum 20/13 attained on −e |
| Remove all comparisons | B can vanish with positive A and both individual minima are zero, hence unbounded |

The last line proves minimality only for this question about the number of retained comparisons among unrestricted rank-one scores. It does not derive why a particular comparison would be retained.

Run [single_comparison.py](single_comparison.py) with Python 3, assertions enabled and SymPy. [Frozen replay](SINGLE_COMPARISON_REPLAY.txt). The exact identities and witnesses supplement the proof. Parameters index alternative states, not a physical evolution. No interaction, temporal order or initiation has been established.
