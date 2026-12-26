# Rank-four completion matches the aligned cubic on the same table

F16/Q02-R28-SATURATED-CUBIC-RANK-REMOVAL · 26 December 2026 · author-proved, exact conditional pure-ray geometry. Prospective scope f953de7933e87c619d28bfe6e76ff67af22e5b84; reservation 8094160777. Starting from working Revision 28 9d3ea155d8dddf80ed8907a9e8da079393221554, use ref300 complete Gram recovery and [signed ref301](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8093113343) on its selected calibrated table. The scope records the preliminary line-and-circle idea. Observer38's common-effect comparison stays separate.

## Result

The exact selected ref301 table has an aligned rank-three completion and a tilted rank-four completion with identical ten pairwise fidelities and identical first three collective power traces. Their fourth traces differ, with the aligned one larger. The first four unweighted power traces classify alignment among **all** completions of this table. These are static geometric distinctions. Identity preserves both fits. No operation realizes a spectral or observer readout here.

## Fixed table and what can vary

Use the ref301 five unit rays h,y,z,a,b. Set l=1/3, k=√(8/9), p=1/12+2√2/9, q=1/4, s=√(1−p²), t=√(1−q²). The real sites h=(1,0), y=(p,s), z=(q,t) lie in the h,e plane. The projected outer coefficients are α=a₀+i b₀ (the selected branch defined by the exact two site circles in ref301) and β=iα, with x=|α|², .12<x<.142, and .03<a₀−b₀<.07. Let f,g be unit residual directions orthogonal to h,e and write ζ=〈f,g〉. All residual completions have |ζ|≤1, and each such ζ has a Gram embedding into at most four dimensions. Rank is three on the disk boundary and four in the interior, since the sites span h,e and the two residual weights are positive. Alignment on this branch is ζ=i. With C=1+8ix and D=8(1−x), the sole residual table constraint is |C+Dζ|²=65. The only varying Gram edge is A=〈a,b〉=(C+Dζ)/9. Its conjugate varies as required. The two crossed sign pairs remain impossible even inside the disk by ref301's bound |C_cross|+D<7.44<√65. Joint conjugation accounts for the other admissible sign pair and preserves all power traces. Completeness of the sign and residual chart comes from ref300 with the same exact table; no claim is made for other families.

## Exact cubic collision

Set H=1+p²+q², T=s²+t², U=ps+qt, and B=Σⱼ〈b,j〉〈j,a〉 over the three real sites. Then

    B = l²H + lkU(α+conj β) + k²T α conj β = bR + i bI
    bR = l²H + δ,   bI = −δ − k²Tx,   δ = lkU(a₀−b₀).

Expansion of Tr(S³) by unordered triples, for S the sum of the five projectors, gives ΔTr(S³)=6(D/9) Re[B(ζ−i)]. All terms with repeated indices have constant modulus contributions; each varying triangle contains a and b and exactly one of the remaining sites. Thus the level through the aligned fit is a straight line. The first trace is the number of rays and the second is fixed by the table.

Write v=i conj B and λ=−2(bI+8bR)/(D |B|²). The point ζ★=i+λv is the second intersection with the outer circle: the radius vector in the C+Dζ plane at ζ=i is 1+8i, and the dot product with v is bI+8bR. Its cubic equals the aligned cubic because Re(Bv)=0. The exact disk deficit is

    1−|ζ★|² = −4 (bI+8bR)(bI+8x bR)/(D² |B|²).

Both factors have strict signs from the signed ref301 rational bounds. In detail, 0<δ<7/300 since lk<1/3 and U≤1. Then bI+8bR=k²(H−Tx)+7δ>0 using H≥1, T≤2, x<.142. Also bI+8x bR=k²x(H−T)+(8x−1)δ<0 since H−T<−1/2 and x>.12, while (8x−1)δ<.136·7/300. Thus ζ★ is strictly interior and differs from ζ=i. There are at most two line-circle intersections, so the collision is unique for this projected sign pair and there is one joint conjugate. Removing either a or b eliminates the varying edge. For the remaining four rays the complete complex Gram is identical across the collision, giving an anchor-removal control that requires no observer premise.

## Fourth moment, invariance and limits

Construct columns using g=ζ f+√(1−|ζ|²)f′ for an orthogonal unit f′. Cauchy–Binet sums squared four-column determinants. The only nonzero ones contain a,b and two independent sites, hence

    e₄(S)=k⁴(1−x)²(1−|ζ|²)[s²+t²+(pt−qs)²].

It is strictly positive at ζ★ and zero at the aligned rank-three fit. Equality of the first three moments fixes e₁,e₂,e₃ by Newton identities. The aligned fourth trace exceeds the collision's by exactly 4e₄(S★). More generally, the first four traces recover e₄, hence occupied rank three versus four among the completions. Rank four excludes alignment. Rank three still permits the reflected partner, which ref301 separates with the cubic. Order four is therefore necessary and sufficient within the sequence of unweighted power traces for this table. The statistic is invariant under common unitary, ray phases, permutations and joint conjugation. It classifies the role-relative alignment of this calibrated family and provides no operational, oriented reference or actual acquisition.

The verifier checks the algebraic equalities and sign bounds exactly. A separately assembled four-by-five matrix checks both rank-three endpoints, the explicit interior collision, all ten fidelities, Gram identity after either anchor removal, the fourth-moment gap, conjugation, permutation, rephasing, common unitary coordinates and identity at 70 digits. A residual outside the disk is rejected. The numerical diagnostic is illustrative; it does not establish existence or rank. Python 3, SymPy 1.14.0, mpmath 1.3.0, no seeds or campaigns. An independent exact-version challenge should rederive the cubic from the Gram entries and find either an extra completion class, a nonpositive disk deficit or a fourth-moment collision at the stated table. Strongest next question: can a separately justified intrinsic relation make the invariant accessible without selecting a site, receiver or transition? This result adds no native occurrence, and the stationary control still survives.
