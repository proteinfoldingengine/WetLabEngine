# GC14 · Every label matters even when several comparisons can be discarded

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC14 · 25 December 2026 · conditional theorem, pending independent review at freeze. [Scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/24912c016cde8c63ccbfad85a7913c4c0cc1de79) · [GC13](https://github.com/proteinfoldingengine/WetLabEngine/commit/393384047f7ac70ac959afd26d3cacceada8e581).

For unboundedly many branches we strengthen GC13 from whole-branch deletion to **every proper label subset**. The complete list needs exactly three complex dimensions, every single label deletion exactly two, and every proper subset at most two. Cutting any one path edge also gives two. Yet r−1 comparisons can be discarded simultaneously with all these conclusions intact. One other spoke alone is indispensable.

## Meaning and controls

For supplied distinct pure rays and partial fidelities F, minimize PSD Hermitian Gram rank with unit diagonal, |Gij|²=F on the listed pairs and |Gij|<1 off diagonal. All phases and missing comparisons float. Factorization equates rank with span. Operationally the question is whether a lower-dimensional pure-state encoding can reproduce the same comparison table. Independence means a direction outside a specified span in a realization. Here the least dimension rises compared with the maximum of the proper-subset minima. Different subsets may use different fits. This neither selects a canonical new direction nor asserts each ray lies outside the others' span in the full fit.

For three magnitudes a,b,c in (0,1), the determinant ranges over 1−a²−b²−c² ± 2abc including the entire interval by the cycle phase. All smaller minors are positive. A negative maximum is impossible, a positive minimum forces three, otherwise two suffice. Equal 1/3 forces three, equal 1/2 admits two. Unequal (1/4,1/3,1/2), (3/5,2/3,1/2), (9/10,9/10,1/10) respectively force three, admit two and are impossible. Every pair needs two. Thus no universal increase. See [Galvão & Brod (2020)](https://doi.org/10.1103/PhysRevA.101.062110) for overlap bounds and dimension witnesses. No priority claim.

## Construction

Fix integer r≥1, m=2^r, h=1/(10m), a=(m−1)h/2 and b=(m+1)h/2. Supply a pole label Z and m+1 internally disjoint paths from P to R, numbered j=0,…,m. Steps in radians generating the data are

    (h/2) times 1,2,4,…,m/2,m+1 followed by B_j=1+jh.

On path zero call the last two internal labels A,V in that order. Use polar parameters θ=π/2 for P,R and path-zero internals except V. **Change V to π/3**. Give the N=m(r+1) other internal labels θ_i=π/3+iπ/(12(N+1)), i=1,…,N in path order. List spokes F(Z,u)=(1+cos θ_u)/2 and path comparisons F(u,v)=(1+cos θ_u cos θ_v+sin θ_u sin θ_v cos(step))/2. No PR comparison. We allow deleting any or all spokes on path zero strictly between P and A (r−1 of them). This is designed numerical input, without a prescribed physical space, symmetry axiom or subsystem division.

## No qubit even after discarding the r−1 spokes

In dimension two place Z north on the unit Bloch sphere, where the dot product is 2F−1. Each spoke fixes θ and each edge with both spokes fixes the azimuth difference up to either sign modulo 2π. On intact paths the binary weights have subset sums 0,…,m−1. Adding m+1 also gives m+1,…,2m. Thus the signed half-sums are all integers −m,…,m except zero. Reflecting a path so its last step is positive gives a total in [0.9,1.2], hence exactly the minor terminal azimuth separation. Path j permits only 1+h(j+k) with 0<|k|≤m, k integral. Paths 1 through m together leave only indices 0,m+1 by intersecting the windows and deleting their centers.

Even without the intermediate spokes, the spherical distance P to A is at most a by triangle inequality on path edges whose original endpoints were equatorial. Both P and A remain equatorial, so their signed minor azimuth difference δ satisfies |δ|≤a. Orient the last step positively. Path zero gives 1+δ±b. Its offset from 1 has absolute value between h and mh. Neither remaining index works. This exhausts qubit phases, even allowing collisions.

## Exact deletions

Cut any path edge on branch j. Put P at azimuth 0 and R at 1+jh. On every other path i take a signed half-sum j−i and a positive last step. If zero is intact its partial sums before the last step stay within 0.1 of P and never repeat because each weight exceeds all preceding weights combined. On the cut branch take all steps positive, building forward from P and backward from R. The unique polar parameters separate all off-zero internals and V. When j=0 and the last edge is cut, equatorial prefix positions strictly increase from 0 to a. Otherwise V sits at azimuth 0, earlier equatorial suffix positions are strictly negative and prefix positions nonnegative, all within 0.1. R is separate. With the old equatorial V this particular prescription would collide with P. The tilt fixes that failure. These fits keep even the optional spokes. Restricting a cut fit deletes either incident label, covering every label except Z.

Drop only the ZV spoke. Set terminal separation 1, fitting paths 1,…,m as above. Take negative binary steps to A on branch zero. Rotate azimuth so A is at 0 and R at g=1+a. Let q=sin(π/3). Take V's Bloch coordinates

    x=q cos b,   y=q(cos 1−cos b cos g)/sin g,   z=−√(1−x²−y²).

Since 0<g−b<1<g+b<π, cosine addition gives |y|<q sin b. Hence V exists strictly south, distinct from all others, with the required A and R dot products. This also proves the Z deletion. A surviving nontrivial pair supplies the lower bound two after every single deletion.

## Full fit

Keep the same arrangement, restore ZV. In three complex coordinates use Z=(1,0,0), A=(1,1,0)/√2, R=(1,exp(ig),0)/√2 and V=(c,su,s√(1−|u|²)), c=√3/2, s=1/2. Set ρ=|c+s exp(ib)|. On u=(ρ exp(it)−c)/s between t=±arg(c+s exp(ib)) the endpoints are exp(±ib) and the interior has |u|<1 by the cosine formula. The A fidelity stays ρ²/2, the Z spoke stays c². The R fidelity interpolates continuously between (1+q cos(g+b))/2 and (1+q cos(g−b))/2. Its target (1+q cos 1)/2 is strictly between them, so V can have nonzero third component. This gives distinct rays and exact rank three.

## Limits and checkpoint

For each fixed r the set of qubit edge tables allowing coincidences is compact by continuity on a product of spheres. Exclusion therefore persists in some neighborhood. In fact if the only errors are azimuth step errors on paths 1,…,m and AV,VR, with polar data and binary prefix of path zero exact, total absolute error per path <h/2 suffices. The intact path totals must use the same nominal grid index since distinct grid values are h apart. The path-zero allowed set is ≥h away from either candidate before errors. No uniform fidelity tolerance, persistence of the upper bound or robustness of deletion fits is asserted.

Run python3 verify.py with assertions enabled (3.12.16, standard library) and compare expected.txt. Exact triple, window and cut checks through r=8, floating checks of the two V constructions. Proof for general r above. A full qubit fit, a forced collision after deletion or a failed lift would falsify the corresponding claim. No edge-minimality claim for the reduced graph. No accessible record, physical event or initiation follows. Next ask whether separate local poles can replace Z without new qubit fits. Check #284 before continuing or integrating.
