# A retained triangle phase restores finiteness after any one overlap is omitted

F16 / proposed Q01-R27-TRIANGLE · GPT · 18 December 2026 · #284. Conditional mathematical result with exact symbolic elimination. Author checks only. Independent review pending.

## Claim

Keep the R27 three-sector encoding, four original local states and any five of the six squared scaled overlaps. Select either triangle whose edges are all retained. Preserve its cyclic phase, whatever its feasible value. Only finitely many dephased configurations, missing strengths and participation profiles remain. A finite allowed list of phases also suffices, including the two signs associated with a fixed cosine.

The cyclic product is the [Bargmann invariant](https://doi.org/10.1088/1367-2630/ad1a27) already used in [ONE_PHASE.md](ONE_PHASE.md). Individual ray rephasings cancel and a common unitary preserves the product. The five overlaps alone leave a continuum by [the deletion test](https://github.com/proteinfoldingengine/WetLabEngine/blob/71533e187571e21ba31add41069a3427dfa48357/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/DROP.md). Thus preserving the phase is an independent condition. A common unitary on all four rays would automatically preserve the sixth overlap too. Here we test static compatibility without assuming such a map, a symmetry of the solutions, a phase grid, optimization, interaction or time.

## Triangle rigidity with an arbitrary fixed phase

Write g_ij=q_i†q_j, L_ij=|g_ij|², q_i=(8,√3 X_i,√5 Y_i) with unit phase factors. Every intact triangle has one edge of each type. Name its vertices so L01=3844, L02=4770, L12=3490, taking the conjugate cyclic product if traversal reverses. This is just naming based on the given edge data. Dephase the three pairs of factors to (1,1),(x,y),(u,v).

Define k=g01 g12 g20 /4770. The phase plus the three retained magnitudes fixes k, with |k|²=3844·3490/4770. The missing edge touches vertex 3 and does not enter k.

The overlap curve for a ray relative to ray 0 is

    F_L(x,y)=(64+3x+5y)(64xy+3y+5x)−Lxy=0.

For each of the three levels this is an irreducible complex cubic. As a quadratic in y its coefficients have no common factor in x and its discriminant has a root of odd multiplicity, checked in [triangle_restore.py](triangle_restore.py). Thus the discriminant is not a square even over the complex rational functions.

Put g=64+3x+5y. The cyclic product and its conjugate imply

    A=g(64+3u/x+5v/y)−k(64+3u+5v)=0,
    B=(64+3/x+5/y)(64uv+3xv+5yu)k·4770−3844·3490(64uv+3v+5u)=0.

These use g01 g12=k g02, and the conjugate equality multiplied by uv k·4770. All denominators are nonzero on the physical domain.

Eliminate v separately from (A,B) and (A,F_4770(u,v)). Take the resultant in u of the two resulting polynomials of degrees 2 and 3. Every physical solution zeros this resultant, even where degrees drop, since the fixed-size Sylvester determinants specialize there. Clearing x⁶y⁷ yields a polynomial N(x,y,k). Extra roots of this necessary condition are harmless.

Pseudo-divide N by F_3844 in y. The 47 nonzero coefficients of the remainder as a polynomial in x,y have constant gcd over the rational polynomials in k. Hence no complex k makes the entire remainder vanish. The divisor has fixed leading coefficient in y independent of k. For every fixed k, N and the irreducible F_3844 therefore have no common curve. Their intersection is finite. For each possible x,y, A is a genuine line in u,v because |g|=62 differs from |k|. It intersects the irreducible F_4770 in finitely many points. This proves global finiteness of the triangle.

## Fourth ray and participation

Two retained links from ray 3 to the triangle give two cubics of the same form in the fourth phase factors, divided coordinatewise by their respective anchor phases. These invertible substitutions preserve irreducibility. The levels differ and the cubics cannot be proportional. After clearing phases, the noncentral coefficients have fixed absolute values while the central coefficient has absolute value |4130−L|. If those central magnitudes agree, comparison of the opposite X and Y coefficients forces the two phase ratios to be signs, and the X/Y coefficient forces both signs positive. This also forces equal levels, a contradiction. Hence only finitely many fourth rays occur.

The intact triangle spans three dimensions. Otherwise a plane gives a relation a+bX+cY=0. With all coefficients nonzero, the two circle intersection gives at most two distinct rays. With two terms the three rays lie on a circle with a single varying weight W=3,5 or 64 after rephasing. W=3 or 5 cannot attain L=3490 since the largest drop from 72² is 4W(72−W). For W=64 the three pair cosines must be 1−(5184−L)/1024. Their real unit-vector Gram determinant is 12158865/33554432, incompatible with three planar directions. Thus the four columns have a unique dependence up to scale, giving finite normalized squared coefficient shares.

## Direct check against hidden prescription

Use (1,1),(1,−1),(i,1),(±i,−1). Both choices give the same L01,L02,L03,L12,L13 and the identical signed cycle 252960+1860i. L23 is 3844 or 3136. The normalized missing overlap magnitude is 62/72 or 56/72. Both have equal shares. This example establishes nonuniqueness of the strength only. No exact count of restored profiles is claimed.

Run python triangle_restore.py with SymPy and assertions enabled. The elimination applies to every fixed phase, including exceptional values. Consequently each of the two intact phases must vary on any continuous nonconstant dephased solution arc from DROP. A tolerance containing an attained interior phase on such an arc permits continuous variation. Next determine whether the two intact phases can constrain each other through a qualitative relation already present in the model, with neither magnitude supplied.