# A permutation-invariant cubic separates saturated same-fidelity fits

F16/Q02-R28-SATURATED-CUBIC-SPECTRUM · 26 December 2026 · exact conditional pure-ray geometry. Scope 70eb7ae9e3b6f3c9babb9ceb95e363cb7b6a5199, integrated parent b5d5ae9f89cd1d523c2680c7a13c98da96e0f57d. Ref298 fixes the inherited BDRH calibrations and site ceiling. Ref299 constructs the reflected partners. Ref300 gives complete Gram recovery up to projected sign choices and the residual circle. Observer37's local effect feasibility theorem is outside this derivation.

## Result and domain

In a nonempty local interval of the aligned saturated family, a complete table admits exactly four labeled occupied-rank-three fits modulo common unitary and ray rephasing. There are two fits if joint conjugates are identified, one aligned and one tilted. The permutation-invariant scalar Tr(S³), for S the unweighted sum of the five unit ray projectors, separates the two classes. At the explicit w=i table below its aligned value exceeds its tilted value by more than 3/20. Total weight and Tr(S²) agree, and conjugates still have identical spectra. This is a classifier of kinematic completions in a conditional domain; its independent physical availability is not supplied.

## The table and its complete rank-three fits

Use l=1/3, k=√(8/9), p=1/12+2√2/9, q=1/4, s=√(1−p²), t=√(1−q²). In the (h,e,f) chart, y=(p,s,0), z=(q,t,0), a=(l,kα,k√(1−x)), b=(l,kβ,k√(1−x)ζ), with x=|α|²=|β|². At w=i take β=iα. Use c=lp/(ks), d=lq/(kt), r=q/(ks), R=p/(kt). The site-circle centers for α are −c and i d. Put J=c²+d², F=(J+r²−R²)/(2J), G=√(r²/J−F²). Select

    α=−c+(F−iG)(c+i d)=a0+i b0.

The standard radical-axis formula solves both exact circles, with positive G certified below. The rational enclosures retained in ref298 yield −1.18<F<−1.16, 1.10<G<1.14, hence −.24<a0<−.22 and −.29<b0<−.27. Consequently .12<x<.142 and both projected overlaps are nonreal. All five rays are distinct: the four hinge overlap values 1,l,p,q are distinct and the two outer rays have F(a,b)=65/81. Both tiles span rank three.

The sign pair (α,β) has A=√65, C=1+8ix, D=8(1−x), so |C+Dζ|=A on the unit circle. The two solutions are ζ=i and the ref299 reflection ζ'=−i(1+8ix)/(1−8ix). They are distinct because Re(ζ')=16x/(1+64x²)>0. The aligned fit has ζ=i. The joint conjugate sign pair gives the conjugates of these two fits.

For the crossed sign choice (α,conj β), the center is 1−16a0 b0−8i(a0²−b0²). Its modulus is less than .4 because |1−16a0b0|≤.1136 and 8|a0²−b0²|≤.2856. Thus its maximum amplitude is less than .4+8(1−.12)=7.44<√65. The other crossed choice is conjugate and also impossible. Ref300's recovery exhausts the sign and phase choices, so there are exactly four labeled unitary classes, two after identifying joint conjugates.

## Exact collective spectral gap

Tr(S)=5, and Tr(S²)=5+2Σ F(i,j) over unordered distinct pairs. Both agree for the entire table. In rank three, the Newton identities give the cubic trace difference as three times the determinant difference since the first two coefficients agree. By Cauchy–Binet, det S is the sum of squared three-ray column minors. Changing ζ on the unit circle only changes triples with both a and b: a minor with b and no a has its ζ-dependence only as a factor of unit modulus because h,y,z lie in span(h,e). For a real site vector j=(j_h,j_e,0) among h,y,z,

    det[a,b,j] = √(1−x) [j_h k² α(ζ−i)+j_e lk(1−ζ)].

Write H=1+p²+q², T=s²+t², U=ps+qt. At ζ=i the first term vanishes. At ζ' the exact identities, with den=1+64x², are

    |ζ'−i|²=4/den,
    |1−ζ'|²−|1−i|²=−32x/den,
    (ζ'−i)(1−conj ζ')=(16x−2)(1+i)/den.

Summing the three changed squared minors yields

    det S_tilt − det S_align =
      [(1−x)k⁴/den] [4x(H−T)+2U(l/k)(16x−2)(a0−b0)].

Here l²/k²=1/8, H−T=2(p²+q²)−1<−1/2, 2U(l/k)<1, |16x−2|<.3 and |a0−b0|<.07. The second bracket is therefore less than −.24+.021=−.219. The positive prefactor exceeds (.85)(.75)/2.3, so the determinant difference is less than −1/20. This proves the cubic trace gap greater than 3/20. The determinant signs in this argument do not depend on orienting the column ordering, since the minors are squared.

## Continuity and limits

At w=i the site-circle intersection is transverse, both sign choices for each projection are nonreal, the crossed branches are excluded by a strict amplitude gap, the reflected endpoints are distinct, and the cubic gap is strict. The radical-axis parametrization from refs299–300 is continuous around this w and the branch continues. The corresponding complete tables vary since their outer fidelity varies with Re(w). The rank-three classification and spectral separation consequently persist on an open interval of that aligned family. The result does not claim that the cubic trace separates all tables or all ranks.

S, and therefore its spectrum, is invariant as a statistic under ray rephasing, common unitary and all permutations. Replacing every ray by its conjugate conjugates S, preserving its spectrum, even though the nonreal gauged Grams are distinct as labeled unitary classes. Identity preserves every fit, every moment and all global information. No choice of measurement, coupling, receiver or dynamics is part of the proof. Next test: whether the same spectral separation survives when rank four is allowed and a table admits a continuum, and separately whether an independently established occurrence makes a corresponding quantity accessible.
