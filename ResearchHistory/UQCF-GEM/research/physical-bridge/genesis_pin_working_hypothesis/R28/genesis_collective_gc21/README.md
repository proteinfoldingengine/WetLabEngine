# GC21 · Every comparison can matter

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC21 · RAOP v1.2 · proteinfolding-gpt · 25 December 2026 Phoenix · conditional author proof

[Pre-replay scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/2e377dd650919ca465b7f1119eb2306fdca91233) · [GC20 definitions, proof and dependencies](https://github.com/proteinfoldingengine/WetLabEngine/blob/09f4e71eeb8a71909dc62363f3682078db3c4b77/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc20/README.md) · [GC20 review disposition](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8083518904)

For each n≥9 take the GC20 construction **changing h everywhere to 10⁻¹⁰/n⁵**, including the rotation offset across a cut. Keep γ=.000005 h² and η=γ/(8n). There are N=n(n+1)+4(n−1) labels and E=n(2n−1)+10(n−1) supplied pair fidelities strictly between 1/8 and 7/8. The least possible complex Gram rank is three. **Every single comparison deletion permits rank two**, with all labels still distinct. Every proper label subset fits two by restriction. Every single deletion of either kind leaves a strict comparison, so the maximum proper-subset minimum is two. Refits need not agree. This is inclusion minimality, not an extremum over graphs of this size.

We minimize over Hermitian PSD unit-diagonal completions, fixing only listed squared moduli, excluding coincident rays. For rank at most two, D=2F−1 is exactly the dot of real unit Bloch vectors by writing each projector as (I+v·σ)/2. Conversely these projectors realize the list. All phases are covered. Any full fit thus contains three independent vectors. Conditional on being supplied a test, projection onto the normalized residual of one outside the other two's span singles it out against those two with nonzero probability. No distinguished triple across fits, receiver, acquisition, tensor product, time or physical event is derived. The rays, comparison pattern and tuning are supplied.

## What carries over

Each of n branches has n path labels P through V to R and one private pole. There are n pole dots and n−1 path dots per branch. Each of two terminal chains has n−1 five-edge diamonds. Use exactly GC20's latitudes, special branch-1 gap permutation and link parameters. With H=nh, all changes to the GC20 upper bounds improve as H decreases. Specifically the inverse-angle error .002H²/.99 stays below h/4, the signed-step reconstruction bound 10⁶nε/h stays below γ/50 for ε=η²/100, and 4(n−1)η+2γ/50<γ. The curvature shift lower bound scales with h². Thus the inherited incompatibility of signed azimuth sums survives even with absolute fidelity errors up to ε. This one-sided certificate shrinks as n⁻²². Feasibility and deletion fits under arbitrary perturbations are not asserted.

The GC20 strict lift bracket survives because the doubled gap still straddles the omitted interior target on branch 1. Its three-dimensional spinor interpolation gives existence. Path and diamond cuts, the V spoke cut (2H≤.02q for q=.001/n), reflection separation and the changed-omission rank-two control carry over. No assumption of a supplied physical geometry enters beyond complex ray kinematics. We prove the remaining n−1 spoke cuts per branch below.

## Ordinary interior spoke

Cut the pole comparison at X between A and C on branch j, X neither terminal nor V. Set all terminal separations to B_j, so all other branches use their ordinary prefix fits. In local pole coordinates put P at azimuth zero, R at T=f(B_j). Write M for the final step and S for the sum of all positive half-gaps. Write b,c for the two half-gaps incident to X. Give every other half-gap the same sign opposite T−M (either at equality), growing from P forward and R backward, using +M on the final edge. The absolute azimuth gap between A and C is

    L = |T−M| + S − b − c.

Since S≥.49(n−2)h, and at most one gap doubles, b+c≤1.515h. Therefore b+c<L<3H. This choice works even across the reordered gap.

At angular gap b+c the two prescribed distances to X already fit, by taking consecutive steps +b,+c. Increasing the gap to L strictly increases the A,C spherical distance since their latitude cosines are positive. This makes the lower triangle inequality strict. The distance remains below .82 since their latitudes differ by at most .81 (both are on the opposite side from X relative to P, or one is P). Each incident distance lies between .75 and 1.59, so the upper triangle inequality and perimeter bound of 2π are strict. A unit X therefore exists. Equivalently, with incident distances u,v, the dot of A,C lies strictly between cos(u+v) and cos(u−v), giving positive three-vector determinant.

### Why the new point stays separate

Use the meridian of A as the first two coordinates, with pole in this plane. Let X₀ be at the intended latitude of X on this meridian. Write X−X₀=(d,w), d in the plane. The dot errors of X₀ with A,C relative to the prescribed targets are bounded by 6H² from 1−cos t≤t²/2. The out-of-plane component of C has magnitude ≤3H. The determinant of the two in-plane rows is at least .01/n² in absolute value. Indeed the latitude difference is at least .02/n² by the private offset spacing two positions apart, or ≥.01 against V or ≥.76 against P. Take its sine and subtract at most L²/2 for the azimuth change. Both row norms are ≤1. Inverting gives

    ||d|| ≤ 100 n² (12H² + 3H |w|),     w² ≤ 2 ||d||.

The second inequality uses unit length. Solving yields |w|≤610 n²H and ||d||≤185000 n⁴H². In particular ||X−X₀||<10⁻⁶/n². The azimuth of A is within 3H of P. Hence the common equatorial projection separation of GC20 still holds (ideal gaps ≥.006/n²). This bound covers either intersection. The unchanged vertices retain their small azimuth estimates.

## Terminal spoke

Keep B_j fixed. Change only the missing terminal height by z in [−10H,10H], holding all private heights fixed. Rebuild the pole from the new heights x',y' by the GC20 formula. T(z)=acos((cos B_j−x'y')/√((1−x'²)(1−y'²))) remains within (.99,1.01) with |T'|<.04, directly by differentiation using |x'|,|y'|<.015. Keep the half-gap signs as above at z=0. For a P cut grow back from R, and for an R cut grow forward from P. Only the terminal path comparison at the affected end remains to solve. Its dot is

    d u + √((1−d²)(1−u²)) cos θ(z),

where d is the changed height and u is its fixed neighbor height. Here θ(z)=T(z) minus the signed sum of all other steps. At z=0 this angle differs from the desired unsigned step by less than 3H (|T−M|≤1.01H and S≤.51H). Thus the dot error is at most 3H. The derivative differs from u by less than .056 since |d|<.015 and |θ'|<.04. The neighboring private height has magnitude >.67, so the endpoints bracket the target. At the resulting solution all other path dots hold by construction. Pole projection changes by at most 10H. Each private azimuth stays within 4H of P, and its dot with P changes from its ideal cosine by at most 10H+8H². Rotations cost at most nη. These errors preserve GC20 separation. All new cuts have intact diamonds. As in GC20 each auxiliary retains a strictly varying terminal dot, so finitely many collisions with previously placed labels over all these fits can be avoided simultaneously by choosing each link parameter in its open interval. The explicit sampled choices are checked only at the replay sizes.

## Controls and reproducibility

For three distinct rays of overlap magnitudes a,b,c strictly between zero and one the determinant spans 1−a²−b²−c² ± 2abc over the loop phase. Negative maximum means impossible, positive minimum forces three, otherwise two suffice by principal minors. Equal thirds force three, equal halves allow two. Unequal (1/5,1/3,1/2), (3/5,4/5,1/2), (9/10,9/10,1/10) respectively force three, allow two and fail. Thus there is no universal necessity. See [Fannes and Vanpeteghem](https://arxiv.org/abs/quant-ph/0402045) for three-state constraints and [Laurent and Varvitsiotis](https://arxiv.org/abs/1204.0734) for graph Gram dimension. Here the question is instance-specific with complex phases free. No priority claim.

Run python3 verify.py and compare stdout with expected.txt. Check sha256sum -c SHA256SUMS. Python 3.12.16, mpmath 1.3.0, assertions enabled, 155 digits. For n=9…12 the replay constructs 380 diamond, 404 path and 446 pole cuts (1,230 total), four lifts and four controls. It checks retained dots within 10⁻¹⁰⁰, uses two-plane intersection for ordinary and V cuts and a scalar root for terminal cuts. For ordinary cuts the height shift is checked for both intersections and the full fit uses the second. Lifted V is checked separately. Label deletions follow by restriction. These are numerical checks, separate from the proof.

Development audit. An initial stale rotation offset failed a link test and was corrected. An extra uniform Euclidean separation target η/2 in the sorted-coordinate check failed for auxiliary-inclusive data. Distinctness alone is required. The final replay checks the smaller η/10⁸ threshold using first-coordinate separation or the full dot, with unit norm checked to 10⁻¹²⁵. No larger numerical separation is claimed.

Next test whether every comparison can stay essential with a less rapidly shrinking fidelity tolerance, or whether compactness and redundant constraints impose an upper bound. Challenge with a full rank-two fit, an impossible required cut or an invalid lift. Working integration only after independent exact-version review.
