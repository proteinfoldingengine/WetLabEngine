# Rank changes the multiplicity of complete saturated fidelity fits

F16/Q02-R28-SATURATED-FIT-MULTIPLICITY · 26 December 2026 · conditional finite-complex-pure-ray theorem. Scope e0e15ee196327952552773e6561abb362eb83d36, parent 2e5dffc5426e8212bcaecf780d5129940a8a6e95. Ref298 sharp aligned interval and ref299 same-table tilt construction are prerequisites. Observer36's finite joint effects lie outside this scope.

## Result

In the reviewed five-ray BDRH model, fix any complete labeled table at exact maximal site fidelity which admits an aligned fit. In occupied rank three it has at most eight distinct fits modulo individual ray rephasing and a common unitary (at most four also identifying complex conjugates). Eight is attained by tables on an interval of the aligned family near its lower endpoint. The very same tables can admit a continuum of rank-four fits when occupied rank is free. No fit can have occupied rank above four on the saturation boundary. The result describes kinematic multiplicity under supplied data and never selects an occurrence.

## Recover the projected overlaps

Set l=1/3, k=√(8/9), p=1/12+2√2/9, q=1/4, s=√(1−p²), t=√(1−q²). Positive hinge overlaps fix the phase of every ray relative to h. At saturation y=ph+se and z=qh+te for the same unit e orthogonal to h. Use a=lh+ku and b=lh+kv. Write α=e†u and β=e†v. Each site–anchor pair provides one linear equation in squared modulus and real part. For instance,

    F(a,y)−l²p² = k²s² |α|² + 2lpks Re(α),
    F(a,z)−l²q² = k²t² |α|² + 2lqkt Re(α).

The determinant is 2lk³st(sq−tp)≠0 since p>q and t>s>0. The same two equations for b determine |β|² and Re(β). Thus at most four choices of (α,β) remain, from independent signs of the imaginary parts. An aligned fit has u and v proportional, so the table fixes |α|²=|β|²=x in every fit. The site-circle bounds give 0<x<.198. The lower bound uses r>c for the left circle. No external coordinate or reference is part of the data.

## One circle per sign choice

Write u=αe+√(1−x)f and v=βe+√(1−x)g with unit residual directions perpendicular to h and e. Put ζ=f†g, C=1+8α*β, D=8(1−x)>0 and A=9√F(a,b). The remaining comparison is |C+Dζ|=A. The phase-normalized Gram matrix is uniquely specified by (α,β,ζ): the overlaps with e are reconstructed from the site expressions, and the complex outer overlap determines ζ. Conversely a solution with |ζ|≤1 can be realized by f and g in a two-dimensional residual space, and the Gram equality theorem yields unitary equivalence exactly for equal parameters. Hinge gauge choices differ only by a common phase. All solutions keep the table, so all rays remain distinct. Both tiles span three dimensions because their residual components are nonzero.

The case C=0 would require x=1/8 and β=−α. Then the two inherited site circles imply

    x = [d(r²−c²)+c(R²−d²)]/(c+d),

where c,d,r,R are those of ref298. This follows by eliminating Re(α) between x+2c Re(α)=r²−c² and x−2d Re(α)=R²−d². The rational enclosures of ref298 make the right side strictly greater than 1/8, ruling out the degeneracy. A≥7 because an aligned fit exists.

Rank three means |ζ|=1. For nonzero C, this unit circle meets the other circle in at most two points. It has two, one, or zero points according as A is strictly between ||C|−D| and |C|+D, equals an endpoint, or falls outside. Hence at most eight distinct triples. Complex conjugation conjugates the entire triple, giving at most two sign groups after joint conjugation, each with at most two phases. Tile reversal is a relabeling bijection, while common unitaries and phase changes preserve the Gram classification.

## Sharpness and rank removal

Start with either strict circle-crossing branch of the aligned w=−1 endpoint in ref299. Both α and β=−α are nonreal. The crossed circles for the aligned charts remain strict near w=−1. One may follow α continuously along either branch using the radical-axis coordinates and the strictly positive discriminant, and β=wα. Thus both imaginary parts remain nonzero. The sign pair of the aligned chart and its joint conjugate each have two distinct unit overlaps for nearby nonreal w by the ref299 reflection and fixed-point obstruction.

For the other two sign pairs, at w=−1 the conjugation construction of ref299 places A=7 strictly between ||C|−D| and |C|+D. These inequalities persist along that same nearby aligned branch by continuity. Those sign choices also have two distinct unit overlaps. This gives four distinct coefficient pairs with two different Gram fits each, making eight. At w=−1 itself the original residual reflection is fixed, so the count uses nearby nonreal w rather than the endpoint as a sharp rank-three example.

For either crossed sign pair, the corresponding circle in ζ crosses the unit circle transversely because the strict triangle inequalities hold. A nonzero open arc lies inside the disk. A point on that arc gives linearly independent f,g, hence occupied rank four. Distinct ζ values give distinct hinge-gauged Gram matrices. The same exact table therefore has a continuum of rank-four fits, both at the endpoint and on the nearby rank-three-sharp family. Rank above four is excluded because h,e and at most two residual directions span the five representatives.

## Controls and interpretation

The exact checker verifies the two-by-two recovery determinant, nonzero-center margin using inherited enclosures, circle geometry and symbolic residual rank. An illustrative algebraic circle has two different unit solutions and a disk solution; it tests the counting procedure and is not a separate physical or BDRH realization. The sharpness argument is exact by strict intersection and continuity, independent of this fixture. Ref299’s failed naive endpoint reflection is retained as a control, and ref298’s aligned high-outer fit off the site ceiling shows that this rank classification uses the site reduction. More directly, the same two aligned planes can coexist with nonidentical projected site directions away from saturation. No statement about fit counts off the site ceiling follows. Identity fixes each feasible configuration, including its full coherence. The remaining question is whether any independently established informational relation restricts these Gram choices or makes them available without supplying an observing operation.
