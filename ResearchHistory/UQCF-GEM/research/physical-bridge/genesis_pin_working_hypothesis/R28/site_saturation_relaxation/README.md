# Relaxing one site fidelity opens an exact rank-five path

F16/Q02-R28-SITE-SATURATION-RELAXATION · 26 December 2026. Author proof, independent review pending. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/959c32fa1fb3918e2d96dec1e868e279d3a0f37b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/site_saturation_relaxation/SCOPE.md). Dependency: signed ref303, evidence 012221750f1a37cc8c6a72f0be999ca8cbeb303e, review 8095518614. Use its two ref302 endpoints and selected five-ray table, including the original calibration.

## Result

There is an exact continuous family of five pure rays between the aligned rank-three and tilted rank-four endpoints, with rank five throughout the open path, keeping the complete cubic trace and nine pairwise fidelities fixed. Only the fidelity between the two non-hinge sites decreases temporarily. The construction specifies an exact maximum decrease for its own path, without an optimality claim. It analytically certifies the kind of premise-removal route suggested by the reviewer's numerical diagnostic, without identifying the two routes or inheriting the reviewer's numerical peak.

## Start with the known fixed-table arc

Order the rays h,y,z,a,b. In the ref302 plane notation y=p h+s e and z=q h+t e, with s=sqrt(1−p²), t=sqrt(1−q²), g0=<y,z>=pq+st. Write a=l h+k a′ and b=l h+k b′, where l=1/3, k²=8/9. Set x=|alpha|² and w=<a′,b′>=i x+(1−x)zeta; the scaled outer overlap is u=1+8w. On the fixed-fidelity arc |u|²=65, so 1−|w|²=Re(w)/4. In ref303 notation B=bR+i bI and the cubic excess on this arc is E=(2/3)Re[B(u−u0)], where u0=1+8i.

Parametrize the right-hand arc by the chord slope kappa=(8−Im u)/(Re u−1). The exact nonzero chord is

    u = u0 + d(1−i kappa),   d=(16 kappa−2)/(1+kappa²).

The aligned endpoint is the limit kappa=1/8. The tilted cubic-matched endpoint is kappaStar=bR/(−bI)>1/8, and E=(2/3)d(bR+bI kappa) is positive on the open arc. The ref303 disc condition gives a continuous saturated Gram G0 along the full arc. Since d<8 and bR<1/6, 0<E<8/9 there. The latter bound follows from ref302 bR=l²H+delta, H=1+p²+q²<1.223 and 0<delta<7/300.

## A new Schur direction restores the full cubic

Use h,a,b as pivots. On the open arc these are independent, since Re w=d/8>0. The squared residual length of the site direction e after projection off their span is

    rho = (1−x)²(1−|zeta|²)/(1−|w|²) = 1−8x kappa.

The first equality is the determinant ratio of the Gram matrices of e,a′,b′ and a′,b′. The numerator is the determinant of the Gram of the two residuals after projecting off e. For the second equality, substitute zeta=(w−ix)/(1−x), and use 1−|w|²=Re w/4. There is a uniform margin rho>1/6: its minimum on this slope range is (x k²(T−H)+(1−8x)delta)/(x k²T+delta), by ref302 bI=−delta−k²Tx, T=s²+t². Use .12<x<.142, T−H>1/2, T≤2 and 0<delta<7/300. The numerator exceeds (8/9)(.12)/2−.136(7/300), and the denominator is less than (8/9)(.142)2+7/300; their ratio exceeds 1/6.

Replace only the two conjugate entries G0[y,z]=G0[z,y]=g0 by g0−eta, for eta≥0. The Schur complement for y,z has diagonal s²rho,t²rho and off-diagonal st rho−eta, so its determinant is eta(2st rho−eta). Thus it is strictly positive when 0<eta<2st rho. This holds for 0<eta≤1/10 because s>.9, t>.95 and rho>1/6. All nine other complex Gram entries keep their baseline values at the same position on the saturated arc, hence their nine fidelities stay constant.

Set Q=Re sum over j=h,a,b of <z,j><j,y>, which is constant along the baseline arc, and L=2g0+Q. The exact cubic decrease relative to G0 is

    C(eta) = 6 eta (L−eta).

The repeated-index terms contribute 6[g0²−(g0−eta)²], and the six permutations of each triple yield the remaining 6 eta Q. For any unit j, Re <z,j><j,y> is at least −(1−g0)/2: write the Hermitian symmetrization of |y><z| as the difference of the two rank-one operators of y+z and y−z divided by four. Since g0>.9, L>1.65, and C(eta) is strictly increasing on [0,1/10], with C(1/10)>.93>8/9.

The continuous smaller root eta=(L−sqrt(L²−2E/3))/2 therefore restores the full cubic exactly and belongs to (0,1/10) at each open-arc point. At the endpoints E=eta=0 and the original Gram matrices are recovered. The open path is rank five by the pivot and Schur ranks. A continuous lift comes from the columns of the positive Gram square root in C⁵; continuity at the aligned rank-change endpoint requires no continued choice of pivot basis. The square-root lift represents the endpoint rays up to their physical Gram equivalence.

## Controls and consequence

The largest site-fidelity decrease on this specific route is g0²−(g0−etaMax)², where etaMax uses the exact sharp ref303 cubic rise for E. The 70-digit matrix diagnostic gives 0.021291017881352162, numerically matching the reviewer’s reported peak. The present proof derives the exact continuum independently, without using their samples. The numerical value is diagnostic and does not assess sharpness over all site-fidelity routes. Strictly positive eta is compulsory on this construction's open path. Pinning eta to zero gives the original rank-at-most-four saturated comparison and positive cubic barrier. Pinning both complete endpoints to the same configuration permits identity. Negative eta or eta above the Schur allowance gives a negative two-by-two determinant. Simultaneous relabeling and joint conjugation preserve the statement; no physical basis or evolution is privileged. This result describes hypothetical paths in Gram configuration space. It supplies neither a native trigger nor operational availability, so the stationary null remains admissible. The minimal relaxation among all one-fidelity routes, and physical realization of any route, remain open.
