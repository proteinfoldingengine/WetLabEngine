# GC16 · Arbitrarily many private reference rays

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC16 · 25 Dec 2026 · conditional author proof pending challenge. [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/4f61f98d192b1c139b585b73ff3d728e2abb76f9) · [GC15](https://github.com/proteinfoldingengine/WetLabEngine/commit/6ad16c214849bf71aa251c2dbac6c2fe882a2a50) · [review disposition](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8079016125).

For each n≥3, n branches can each have their own distinct reference ray, sharing only labels P,R. The complete list of specified pairs needs complex span three. Delete any one label, any path edge or any final internal reference comparison and two suffice. This removes GC15's two-reference limit by varying only one end of the terminal calibration and redesigning the paths. It costs longer paths and fine tuning.

## Meaning and controls

Input is distinct pure rays with fidelities F=|Guv|² on listed pairs. Minimize rank over all Hermitian PSD unit-diagonal completions with distinct rays, free phases and unlisted pairs. By Gram factorization this is the smallest complex dimension reproducing the data. Independence here means a nonzero residual outside a span, operationally certified in aggregate by inability to reproduce all comparisons with smaller span. The maximizing proper-subset minimum is two, even though its fits may vary by subset. This certifies neither a designated residual ray nor an accessible independent record.

Three distinct rays of overlap magnitudes a,b,c in (0,1) have determinant range 1−a²−b²−c² ± 2abc by the free loop phase, with all smaller principal minors positive. Negative maximum means impossible, positive minimum forces three, otherwise zero is attainable and two suffice. Thus equal thirds force three, halves allow two, unequal (1/5,1/3,1/2) force three, (3/5,4/5,1/2) allow two, (9/10,9/10,1/10) fail. Each pair needs two. Necessity is conditional.

## Supplied numbers

Write D=2F−1. A qubit realizes exactly dot products of unit Bloch vectors, by expanding rank-one projectors as (I+v·σ)/2 and taking traces. We generate scalars this way without prescribing a realization. Angles in radians. Set

    δ=1/(10000·4^n), B_i=1+δ·4^i, i=0,…,n−1.
    x_j=(j−1)δ/n, f_j(B)=acos(cos B / √(1−x_j²)).

Branch j has pole Z_j and a P to R path of n−1 edges. List t in increasing order from f_j(B_i) for i≠j. Take steps s equal to consecutive half-gaps of t, followed by M=(first+last)/2. The last private vertex is V, its predecessor A (possibly P). Heights along the path are

    x_j, then .001+.008(jn+k)/n² for k=0,…,n−4 (empty if n=3),
    then √(1−q²) at V with q=.5+.05j/n, then 0 at R.

Supply D(Z_j,u)=height of u on this path. For adjacent heights d,e and step s supply D=d e+√((1−d²)(1−e²)) cos s. No other data. There are 2+n(n−1) labels. No specified comparison is trivial or orthogonal.

## Why no qubit works

Relative to each pole the azimuth differences must be ±s, exhausting all signs. Orient the last step positively. The total y lies between first and last t by telescoping. The common terminal angle is acos(√(1−x_j²) cos y). In particular it lies between the corresponding B extremes. All paths can realize every B_i except possibly their own B_j by taking the first several gaps positive, the rest negative, then +M.

In the signed expression for y each t has coefficient 0 or ±1, by collecting neighboring half-gaps and the two half endpoints. Coefficients sum to one and omit j. Replace t by its B. The resulting angle is 1+δ C for integer C equal to the signed sum of corresponding powers of four. Both f_j and its inverse displace these angles by at most 2δ² on [0.99,1.01], by the mean value theorem (acos derivative magnitude below 2 on the argument range and 1/√(1−δ²)−1 ≤ δ²). Thus the terminal angle differs from this code angle by ≤2nδ² < δ/4. Equal angles require equal codes. Two different coefficient lists cannot give the same code since twice the sum of all lower powers is less than the largest differing power. Agreement across all branches would force every coefficient zero, contradicting sum one. This also proves each branch excludes its own B_j. No distinctness assumption entered this lower bound.

## Simultaneous deletion fits

For a cut on branch j use B=B_j. Put P=(1,0,0), R=(cos B,sin B,0). For every branch choose its pole with first coordinates (x,−x cot B) and positive third coordinate completing unit length, x its own x_i. These realize both terminal heights with positive oriented azimuth separation f_i(B). Fit all intact branches by the sign prescription above. For a missing path edge grow from P forward and R backward with positive steps, using the prescribed heights. Removing a path vertex including a terminal follows by restricting any incident edge-cut fit.

For a missing Z_j,V comparison use all negative gaps up to A. Write d for its height, b for the last half-gap, g=f_j(B_j)+sum of gaps before b, u=q cos M. In local axes with A azimuth zero and R azimuth g, vary V with vertical coordinate z and horizontal part

    u(cos g,sin g)+√(1−u²−z²)(sin g,−cos g).

Its R dot stays u. The A dot must reach T=d√(1−q²)+√(1−d²) q cos b, between .49 and .57. At z=−√(1−u²) the dot is <.32. At z=−.2 it exceeds .7 since .99<g,M<1.01, .26<u<.31, |d|<.01 and sin g>.83. Continuity gives an interior solution. Restricting after dropping Z_j covers pole deletion.

Distinctness holds simultaneously. Each pole differs from global north by less than 2δ and poles have different P dots. All ordinary private heights differ from global vertical coordinates by <2δ. Their small positive heights are separated by at least .008/n²>4δ, and V heights by at least .025/n>4δ by differentiation. These bands exclude the terminals at zero and poles near one. The displaced V is below −.2+2δ. An intact nontrivial comparison survives every single deletion. Smaller proper subsets follow by restriction.

## Exact three-dimensional fit

Take B=B_1. Keep all other paths in the common qubit. Branch 1 has x=0. Use negative gaps up to A. Now g=B_1+(B_last−B_2)/2, M=(B_0+B_last)/2 and b=(B_2−B_0)/2, with B_last=B_(n−1). Thus 0<g−b<M<g+b<π.

Use the pole as first basis ray, A=(α,β,0) with α=√((1+d)/2), β=√((1−d)/2), R=(1,exp(ig),0)/√2. Choose c>l>0 with c²+l²=1 and 2cl=q. Set

    V=(c,lw,l√(1−|w|²)), p=αc, r=βl,
    ρ=|p+r exp(ib)|, w=(ρ exp(it)−p)/r.

Between t=±arg(p+r exp(ib)) the endpoints give w=exp(±ib), with |w|<1 strictly inside by expanding the squared modulus. Pole and A fidelities stay c² and ρ². R fidelity at the ends is (1+q cos(g∓b))/2, bracketing the target (1+q cos M)/2 strictly. An interior solution has a nonzero third coordinate. The remaining qubit labels are distinct by the previous bounds. This proves feasibility and exact minimum.

## Controls, limits and replay

Reset all x to zero and regenerate the numbers. Even one intact path fixes a nonparallel terminal pair, so three distinct poles perpendicular to both cannot fit a qubit. This already affects a proper subset retaining only that path, its terminals and all poles. Without distinctness this particular argument fails. Unequal x forces distinct poles by the supplied P fidelities. The construction still shares R's zero height, two terminal identities, a comparison graph and tuned values. A single shared terminal would permit independent qubit branch fits to rotate into agreement about that terminal, avoiding finitely many accidental collisions provided no other vertex is forced antipodal to it.

For fixed n compactness of the qubit product keeps full exclusion stable even allowing collisions. The code margin concerns terminal angles with exact steps. No uniform noise tolerance, persistent exact deletion fits, or generic feasibility claim. No factorization, operation, observer, new physical entity or occurrence follows. Related [Gram dimension work](https://optimization-online.org/2011/12/3297/) studies bounded-rank real PSD completion. Here qubit testing reduces to a particular unit-vector instance, while the upper bound uses complex rays. No priority claim.

Run python3 verify.py with assertions, NumPy and Python 3.12.16, compare expected.txt. Exact rational triples, floating exhaustive signed codes and explicit simultaneous cut and spoke fits for n=3…9, plus numerical lift brackets. The general proof and equal-calibration control are analytic. A lower-rank full fit, failed deletion, or invalid lift challenges the corresponding step. Next test whether the same phenomenon survives removing the second common terminal calibration and whether the path length can be reduced without restoring shared poles.
