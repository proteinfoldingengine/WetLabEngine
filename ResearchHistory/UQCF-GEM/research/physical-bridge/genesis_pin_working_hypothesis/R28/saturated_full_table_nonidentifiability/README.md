# Complete fidelity tables cannot certify coincidence at site saturation

F16/Q02-R28-SATURATED-FULL-TABLE-NONIDENTIFIABILITY · 26 December 2026 · conditional finite-complex-pure-ray theorem. Prospective scope: 4173ab7a808d21e8238e2fe23a4c7c7288cde2a8. Parent 25cf2f7c70f159162490ae899af346308cff096a, reviewed §4.19.55/ref298. Signed predecessor 8090041374. Observer35's finite common-effect optimization does not enter this proof.

## Claim and premises

Use the same five distinct rays a,h,y,b,z, the six BDRH tile fidelities, and F(y,z)=M=(pq+st)^2 of ref298. The anchor planes are span(h,a) and span(h,b). If a complete ten-fidelity table on this boundary admits an aligned realization, it also admits a tilted realization of occupied rank three with both original tiles spanning. Thus no feasible complete table at this boundary forces coincidence. The separate reviewed high-outer example continues to force tilt. This statement concerns exact feasibility and assumes complex pure-ray kinematics, hinge incidence, tile values and site saturation; it asserts neither a physical observation of the table nor any change to the states.

## Shared reduction

Choose positive hinge overlaps. Ref298 implies y=ph+se and z=qh+te with common unit e orthogonal to h, and the other rays have form a=h/3+ku and b=h/3+kv. Write α=e†u and β=e†v. The left and right site circles are |α+c|=r and |β+d|=R as in ref298. All four site–outer fidelities are magnitudes of an affine real-coefficient expression in α or β separately. They are unchanged if only one coefficient is conjugated. The hinge data and y,z pair are independent of the residual directions. The only remaining constraint is
     
    81 F(a,b) = |1+8(α*β + (1−ρ²)ξ)|²

when |α|=|β|=ρ and the two residuals occupy the same unit line f perpendicular to h,e, with relative unit phase ξ. Both residual amplitudes are nonzero because ρ≤c+r<.444. This reduction also applies when the starting realization lives in a larger finite-dimensional Hilbert space: if aligned, v=w u, so it already uses only h,e and one residual line. In any aligned candidate the projected factor w obeys |w|=1, β=wα and ξ=w. Ref298 excludes w=1 (disjoint circles for that phase).

## Nonreal w: reflect a residual phase

Set C=1+8ρ²w, D=8(1−ρ²)>0. The aligned outer comparison is |C+Dw|. C is nonzero for nonreal w. Keep α,β and replace ξ=w by

    ξ' = (C/C*) w*.

This is the reflection of w about the complex line through C. It is a unit phase and |C+Dξ'|=|C+Dw|. A fixed point would require C/w to be real. But C/w=w*+8ρ² has nonzero imaginary part. Thus ξ'≠w. Also α is nonzero (r>c), so alignment would require v=w u from β=wα, implying ξ'=w, a contradiction. No other fidelity changes. This includes the aligned upper tangency endpoint since −1<L<1 and Re(w)=L.

## w=−1: conjugate one projected coefficient

At w=−1, keep α and replace β=−α by β'=−α*. The two circles in the α plane have real centers −c and +d. Since |R−r|<c+d<R+r strictly, they cross at two nonreal points. Thus α has nonzero imaginary part. As above, conjugating β preserves each of its site fidelities and its modulus. The new center and radius for the scaled outer amplitude are C'=1−8(α*)² and D=8(1−ρ²). Let x=ρ² and K=|C'|. Then

    K² − (1−8x)² = 32(Im α)² > 0,
    |1−8x| < K ≤ 1+8x,     x < 7/8.

The range of |C'+Dξ| over unit ξ is [|K−D|,K+D]. The target is 7, corresponding to F(a,b)=49/81. We have K+D>|1−8x|+8(1−x)≥7 and D−K<8(1−x)−|1−8x|≤7. Also K−D≤16x−7<7. Thus 7 lies strictly inside the new range. Explicitly choose ξ=(C'/K)(t0+i√(1−t0²)) with t0=(49−K²−D²)/(2KD), which lies strictly between −1 and 1. This gives the exact complete table. An aligned fit with outer 49/81 would necessarily have relative unit phase −1. Here β'≠−α because α is nonreal. Hence the replacement is tilted. The direct reflection would fix w=−1 and is insufficient at this endpoint; this calculation closes that exception.

## Controls, scope and implication

Both replacements use h,e,f, preserve normalization and all pairwise fidelities, and preserve distinctness because the original table has no fidelity 1 between different roles. Both tiles span dimension three since their f components are nonzero. Their anchor planes differ by the phase tests above. The two cases exhaust aligned fits on the site ceiling. The line-coordinate choices are a proof chart. The claim, all input fidelities and plane coincidence are invariant under ray rephasing, a common unitary and exchange of the two tiles. The tilted completion demonstrates compatibility, not a physical motion from the aligned one. Identity fixes either entire table and either geometry.

The deterministic verifier reconstructs the two case identities symbolically, checks the exact site-circle inequalities and the phase obstruction, and checks Cartesian Gram rank identities and exact rational chart fixtures for both phase recipes. The chart fixtures exercise the algebra and are not additional BDRH realizations. A first author run hit a structural SymPy determinant equality; the expanded difference is exactly zero and both final replays match. It also rejects the naive reflection at w=−1 and preserves the prior high-outer forced-tilt example. A falsifier would be an aligned saturated complete table with no distinct rank-three tilted fit after these exact procedures. This theorem applies at site saturation only. It cannot be carried to every unsaturated table or to enriched tables carrying an independently available collective phase. Next test whether one unmeasured relative phase can be eliminated by an independently justified native relation, without a supplied effect, event or frame.
