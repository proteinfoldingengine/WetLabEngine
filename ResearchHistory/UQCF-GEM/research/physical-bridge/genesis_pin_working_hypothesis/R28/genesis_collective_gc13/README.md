# GC13 · No fixed number of branches suffices

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC13 · 25 December 2026 · conditional author proof. Scope 78689d72639c642fbd315fd52234474f89255687. Motivated by [GC12](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8077065743), independent of its proof.

For arbitrarily large branch counts n there are pure-ray comparison tables whose minimum complex span is three but every proper subfamily of branches fits in two, simultaneously with all rays distinct. Even a fixed bound on the number of labels inspected cannot catch all such obstructions. This statement concerns whole branches. We do not claim edge minimality, every vertex deletion or an explicit error box for this construction.

## Comparisons

Take r≥1, m=2^r, n=m+1, h=1/(10m) radians. Use shared labels Z,P,R with F(Z,P)=F(Z,R)=1/2 and no PR edge. For each j=0,…,m add a fresh path P through r+1 internal labels to R. Prescribe absolute azimuth steps in order

    (h/2) times 1, 2, 4, …, m/2, m+1
    followed by B_j = 1+jh.

Concretely these are just instructions for generating numbers. Give P,R and all branch-zero internal labels polar parameter θ=π/2. Enumerate the remaining internal labels i=1,…,M in branch and path order and give them distinct θ=π/3+iπ/(12(M+1)). Supply F(Z,a)=(1+cos θ_a)/2 on each spoke and

    F(a,b)=(1+cos θ_a cos θ_b + sin θ_a sin θ_b cos(step))/2

on each path edge. Nothing else is constrained. The common pole and the exact comparisons are supplied premises. No physical coordinate space is inferred.

## All qubit fits and proper subfamilies

Minimize PSD Hermitian unit-diagonal Gram rank with given absolute entries √F over every phase and missing pair, requiring distinct rays. Gram factorization gives the least span. In any qubit fit take Z as north pole in the unit Bloch sphere. The spokes fix the polar angles and all sines are positive. Every azimuth difference is therefore exactly either sign of the indicated step modulo 2π, and any consistent choices realize the supplied edges.

The smaller binary weights sum to m−1 and their positive subsets sum to each integer 0,…,m−1. Including m+1 gives additionally m+1,…,2m, missing m alone. Signed sums divided by two thus give every integer −m,…,m except zero. After reflecting the entire path to make its final step positive, total angle is in [0.9,1.2] so no wrap or absolute-value ambiguity remains. The possible minor azimuth separations of P,R ignoring collisions are exactly

    1 + h S_j,   S_j = {j−m,…,j+m} minus {j}.

A common integer would lie between 0 and m by the first and last windows, yet its own branch excludes it. After dropping branch j use separation 1+jh for every other path. All internal labels off branch zero have unique polar angles. In branch zero no consecutive nonempty signed subsum of the small steps vanishes, since each weight exceeds the sum of all earlier ones. Their cumulative angles stay within 0.1 of P, avoiding R. Thus these simultaneous fits are distinct. Unconstrained labels can be added freely. For any fixed label budget k choose n>k. A subset of size k misses all internal labels of some branch and hence fits in two. This need not hold for every proper label subset. The shared spokes exclude rank one.

## Exact full fit

Use separation 1, realizing branches 1 through m in a common qubit. In branch zero start at P with all binary steps negative. The last row before the m+1 step, call it A, is separated from R by g=1+(m−1)h/2. Only the final internal label V remains. Its incident edges are to Z,A,R. In a basis with Z first, write A=(1,1,0)/√2, R=(1,exp(ig),0)/√2 by an azimuth shift, and put b=(m+1)h/2. Seek

    V=(1,z,√(1−|z|²))/√2.

This enforces the Z spoke. Keep |1+z|=2cos(b/2), preserving the A edge. The arc z=−1+2cos(b/2)exp(it), −b/2≤t≤b/2 joins exp(−ib) to exp(ib). Its interior has |z|<1 since cos t>cos(b/2). The R fidelity varies continuously between (1+cos(g+b))/2 and (1+cos(g−b))/2. As 0<g−b<1<g+b<π, the required (1+cos 1)/2 is attained inside. V has nonzero third component and cannot coincide with any earlier ray. This completes a rank-three realization. The proof uses a third component as a construction, not a distinguished physical record or a necessary location for that component.

## Audit

This is a finite intersection obstruction for disconnected sets on a line. The signed sums and circle interpolation are elementary, with no priority claim. The new scope relative to GC12 is unbounded branch count, at the cost of an additional shared label and exact calibrations. Neither a measurement nor an event follows. A common qubit fit, failed simultaneous proper subfamily, or failed V interpolation falsifies the corresponding step.

Run python3 verify.py without optimization (3.12.16, standard library), compare expected.txt. Two enumerations check all signed identities through r=8, partial collisions, omitted branch witnesses and angular inequalities. The zero-insertion control rejects a filled gap. General r and the complex lift are analytic arguments. Next test whether polar spokes or path edges are redundant, and whether the pole can be made local without admitting unwanted azimuth choices. Check #284 for signed reviews before integration.

