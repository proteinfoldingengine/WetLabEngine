# Two pairwise comparisons can certify tilted anchor planes

F16/Q02-R28-SATURATED-SITE-ALIGNMENT-BOUND · conditional kinematic theorem and exact construction. [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/e26bfd84d2b22eada4bdc7564855e02a2572ae8c). [Prior ten-fidelity ambiguity proof](https://github.com/proteinfoldingengine/WetLabEngine/commit/f235749926afde0362f46c930f92ce5b76a676f9) and [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8088720222) establish a different open domain. Exact site saturation is a boundary of the hinge-constrained fidelity range.

## Statement and supplied data

Let a,h,y and h,b,z be the two ordered BDRH tiles of distinct pure rays in the reviewed incidence. Write F(v,w) for the squared modulus of the inner product of normalized representatives. The inherited six numbers are F(a,h)=F(b,h)=1/9, F(a,y)=F(h,z)=q², F(h,y)=F(b,z)=p², where q=1/4 and p=1/12+2√2/9. These select planes span(h,a) and span(h,b) by the earlier middle-value rule. Use standard complex pure-ray QM. No common coordinate basis, phase convention, temporal evolution or observable implementation is a physical premise.

Set k²=8/9, s²=1−p², t²=1−q², with positive square roots. Then F(y,z)≤M=(pq+st)². Define

    c=p/(3ks), d=q/(3kt), r=q/(ks), R=p/(kt),
    L=(c²+d²−(R−r)²)/(2cd).

1. At F(y,z)=M, the exact set of outer fidelities F(a,b) obtainable with aligned planes is the closed interval [49/81,(65+16L)/81]. The upper endpoint is strictly below 9/10.
2. A distinct occupied-rank-three configuration with both tiles spanning C³ achieves F(y,z)=M and F(a,b)>19/20. Since the aligned bound holds in arbitrary finite dimension, its two numerical comparisons force tilted planes in every fit to the six inherited values.
3. If M−F(y,z)≤1/100000, every aligned fit satisfies F(a,b)<73/81. A reported F(a,b)≥19/20 therefore still forces tilt in that slab. The deficit tolerance is conservative. The statement concerns already-supplied numbers and their feasible geometric completions.

## Reduction and exact interval

Rephase the rays to make hinge overlaps positive and represent the rays in the orthogonal split along h:

    a=(1/3)h+ku, b=(1/3)h+kv, y=ph+sY, z=qh+tZ,

with u,v,Y,Z unit in h-perp. By triangle and Cauchy–Schwarz, |y†z|=|pq+st Y†Z| reaches pq+st exactly when Y†Z=1, so Y=Z=e. The positive constants pq and st matter for the equality case. With α=e†u and β=e†v the inherited site values become

    |α+c|=r, |β+d|=R.

Thus α and β lie on explicit circles. If the two anchor planes coincide then v=w u for a complex unit w. The second circle may be pulled back to α: it has center −d conjugate(w) and radius R, while the first has center −c and radius r. Conversely, any intersection α produces the aligned rank-three realization u=αe+√(1−|α|²)f, v=wu with f a unit vector perpendicular to h,e. The circle bounds c+r<1, d+R<1 make the residual nonzero, so both tiles span all three dimensions. The hinge overlaps are four different classes (h, outers, left site, right site), so only a,b could collide. Their relative phase is nontrivial because the exact bound below has L<1.

The center distance D satisfies D²=c²+d²−2cd Re(w). Exact enclosures imply R>r, |c−d|<R−r<c+d<R+r. Two circles intersect exactly when R−r≤D≤R+r. The upper distance constraint holds for every phase, while the lower one is exactly Re(w)≤L, with −1<L<1. Since F(a,b)=|1/9+(8/9)w|²=(65+16Re(w))/81, the full interval follows. At w=−1 the circles cross. At Re(w)=L they are internally tangent. The latter still has |α|<1, so these are genuine endpoints. For any phase in the interval the intersection construction gives a valid aligned configuration, including when the outer comparison is omitted. No choice of handedness is implied by the fidelity.

## Exact tilted witness and a robust exclusion interval

Choose real α=−c−r and β=−d−R, both strictly inside (−1,0) and unequal. With the same unit f, put

    u=αe+√(1−α²)f, v=βe+√(1−β²)f, Y=Z=e.

These are different lines, since parallel unit vectors with positive real f coefficients and negative real e coefficients would have to be equal. This preserves both circles. Also y,z remain distinct because p≠q. The normalized inner product of u,v is the positive real number g=αβ+√((1−α²)(1−β²)). The outer fidelity is (1+8g)²/81. For example, |α| is between .441 and .444, and |β| between .526 and .528, with every endpoint here treated as a rational. The residual product exceeds .76 exactly by squaring. Therefore g>.441·.526+.76, which proves F(a,b)>19/20 by rational comparison.

For a site pair below saturation, set A=pq, B=st and λ=Y†Z. The deficit is

    M−F(y,z)=2AB(1−Re λ)+B²(1−|λ|²) ≥ AB ||Y−Z||².

Hence if the deficit is at most 1/100000, ||Y−Z||<11/1000, using AB>88/1000. Suppose v=w u still holds. Put α=Y†u and β=Z†v. The first circle is unchanged and |α−conjugate(w)β|=|(Y−Z)†u|<11/1000. The point conjugate(w)β is on the rotated second circle. By triangle inequality R<D+r+11/1000, so D>R−r−11/1000>0. The following verified rational inequalities suffice:

| constant | strict lower bound | strict upper bound |
|---|---:|---:|
| c | .1532 | .1533 |
| d | .0912 | .0913 |
| r | .2889 | .2890 |
| R | .4355 | .4356 |

Using the right bounds for c²+d² and left bounds for the positive denominator 2cd gives Re(w)<1/2 in the deficit slab. The same calculation with zero tolerance gives L<2/5 and the stronger saturated bound below 9/10. A first verifier attempt used wider rational enclosures that did not certify the chosen L<2/5 estimate. Tightening the enclosures fixes the certificate without changing the bound or the test target. A second author replay hit a structural SymPy equality check for the role exchange. Replacing it by a simplified symbolic difference confirmed zero. Neither failed check was an adverse mathematical finding, and neither is counted as a passing replay. The strict inequalities in the robust counterpart do not require an equality case for the triangle argument.

## Premise removal, invariant content and limitations

- **Remove the site comparison.** Choose w=(12+5i)/13 and aligned u,v. Use a=(1/3,k,0), b=(1/3,kw,0), y=(p,Y₀,√(1−p²−Y₀²)), z=(q,wZ₀,√(1−q²−Z₀²)), with Y₀=(q−p/3)/k and Z₀=(p−q/3)/k. All six tiles match, each spans C³ and F(a,b)=1037/1053>19/20. The projected site directions differ by a nonzero imaginary component in one coordinate, so this pair is below saturation. For any outer fidelity in (19/20,1), including the tilted witness’s exact value, the same construction works with Re(w)=(81F(a,b)−65)/16 and Im(w)>0. Thus the outer fidelity can be matched exactly when the site comparison is omitted.
- **Remove the high outer comparison.** The aligned saturated interval is nonempty, including its w=−1 endpoint. Thus saturation alone cannot force tilt. Nor is arbitrary complete pairwise data sufficient, as the predecessor's same-table countermodels show.
- **Coordinate, phase and role checks.** Plane coincidence and all supplied fidelities are ray invariants under rephasing and common unitaries. Exchanging the two tiles swaps the two circle centers and radii, conjugates w and leaves the squared-distance formula, interval and tilt predicate intact. The chart is only a proof representation. Each tilted fit yields a distinct second plane and, in occupied rank three, distinct local normal lines. The two magnitudes used here certify their difference without identifying the full relative orientation.
- **Stasis and reach.** The identity preserves the entire witness, source data, full Gram matrix and separation. The comparisons are supplied, along with pure-ray kinematics and the inherited incidence. No access to the comparisons, physical observer or receiver, realization rule, channel, onset or departure from stasis follows. No new empirical fact or adopted revision is claimed.

The deterministic verifier uses Python 3 and SymPy 1.14.0, no seed or sampling. Cartesian endpoint and Gram identities, primitive radical bounds and rational margins are checked separately from the circle argument. Two local author runs are repeatability checks, not independent review. A falsifier would be an aligned fit outside the interval, a violating aligned near-saturation fit, or failure of either rank-three realization to preserve the six given comparisons and its stated cross targets. Next distinguish whether incomplete data can force coincidence at other boundary targets, or whether an independently accepted native occurrence can make the certified separation available. Observer34's joint-effect error floor addresses different supplied probabilities and is not included in the result.
