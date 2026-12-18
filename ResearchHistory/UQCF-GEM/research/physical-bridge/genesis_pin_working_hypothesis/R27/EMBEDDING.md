# Releasing the three input orientations

F16 / proposed Q01-R27-EMBED · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284 · conditional computer-assisted result pending independent review.

[Token predecessor](https://github.com/proteinfoldingengine/WetLabEngine/blob/02990748e5449a513d388e49dbbff5047228fb87/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/TOKEN_TRADEOFF.md) · [Frame background](https://arxiv.org/abs/1312.5393).

## Result and premises

The same two token populations remain jointly excluded even when the three initial orientations are free. The old B minimum and quantitative tradeoff do not survive this relaxation. This restricts a set of local states without determining one. Keep the R27 normalized three-sector writer, fixed token/pointer decomposition, mixed logical input, and three initial token marginals with weights (64,3,5)/72. They are identical across preparations. The sector labels are still supplied. Keep the initial three global overlap magnitudes and cyclic phase and only the fourth ray's three overlap magnitudes. No phase is prescribed on the fourth ray. No receiver, time, dynamics or measurement is used. This is a compatibility question across alternative configurations.

## Elimination for the first triple

Scale coordinates by √72. Choose column phases to give inner products 01,02,12 equal to 62,69+3i,59+3i respectively. The signed loop allows this choice. The conjugate case follows by conjugating everything. Choose common coordinate phases to make the first vector positive. The three scaled vectors are

    (8,√3,√5), (8M,√3 X,√5 Y), (8N,√3 Z,√5 W)

where the six letters have unit modulus. Set H=62−64M, K=69+3i−64N, L=59+3i−64N/M. These are inner products on the remaining two coordinates. M,N cannot be −1 since |H|,|K|≤8. Put M=(1+is)/(1−is), N=(1+it)/(1−it) for finite real s,t.

Two necessary polynomial conditions after clearing nonzero denominators are

    p: 512−8(|H|²+|K|²+|L|²)+2 Re(H L conjugate(K))=0
    q: 1−d²−e²−f²+2def=0

where d,e,f are (|entry|²−34)/30 for H,K,L. The first is the residual Gram determinant. The second is the determinant of the real Gram matrix of three unit planar directions with angles given by the relative coordinate phases. For example |3X+5Y|²=34+30 Re(X conjugate(Y)).

For the regular roots the two conditions with all squared moduli strictly between 4 and 64 also suffice. The residual Gram is positive semidefinite of rank two by its principal minors. The real cosine Gram is positive semidefinite of rank at most two, so realize its three planar directions and use them as relative phases on residual coordinates of lengths √3,√5. The resulting three complex inner products have the required magnitudes. The vanishing residual determinant fixes the real part of their cyclic product. Conjugating the construction if necessary matches the imaginary part as well. Individual ray phases then align the residual entries exactly.

The exact resultants have five distinct real s roots and six distinct real t roots. For each nonzero real s root, p is quadratic in t with positive discriminant and nonvanishing leading coefficient, so a common real t exists. The interval checks leave one compatible choice per such s. For s=0 the two t roots are 0 and 3/64, giving X=1,Y=−1,Z=(K+L)/6,W=(K−L)/10. Both realize the prescribed moduli. The six choices count dephased triples with fixed ordering. The code encloses the regular choices via

    X=H (D−16 ± i√(36D−(D−16)²))/(6D), D=|H|², Y=(H−3X)/5

and similarly for Z,W, then tests the complex L equation.

## Exclusion of the target

Use a=√4770/72, b=√3490/72, r=62/72. The fourth vector has required magnitudes b,a,r against the first three. Test exactly the predecessor pair

    A0=12(b²+r²−2br·23/√530), B0=72(a−b)²/20.

Set U=√(64(1−A0−B0)/72), V=√(3A0/72), W0=√(5B0/72). For each regular triple divide the second and third vectors by their scalar phases M,N. For each resulting row with relative phases x,y the required overlap magnitude is

    |U+V exp(iα) conjugate(x)+W0 exp(iβ) conjugate(y)|.

Both unknown unit factors are covered by ±(1+ik)/(1−ik), −1≤k≤1. Subdivide the four initial squares, eliminating a box only when an interval excludes at least one required equality. All boxes are eliminated after 72,40,64,44 visits in increasing nonzero s order. No sample grid or approximate equality cutoff is used.

At s=0 set the first overlap positive b. Since 2W0=a−b, equality in the reverse triangle inequality fixes the second overlap to positive a and the last contribution to (b−a)/2. The remaining two complex terms must sum to (a+b)/2 with lengths U,V. Both reflection choices fail the third magnitude for either t root. The closest residual in these four tests has magnitude about 0.0000044286. This is not a general tolerance. The predecessor's separate attainability and one-overlap removal controls survive because the original orientation is still allowed.

## Counterexample to the stronger bound

Even keeping the complete original Gram data on all four vectors, take the fourth vector equal to the second plus the third minus the first in the aligned gauge, as in R27. Its B population is 5|Y+W−1|²/72. Two regular branches yield approximately 0.00414740 and 0.00390631, both below B0≈0.06929126. Thus the old fixed-embedding B bound fails here. This leaves the original conditional proof intact. All four full-Gram examples on regular branches, and both special branches, were also reconstructed numerically. Global data alone still admit common rotations if local inputs are released. Identity and the unchanged original token marginals remain possible. Nothing forces an event.

## Audit

Run python embedding.py and python embedding_numeric.py without optimization. Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0 (40 decimal interval digits, exact rational root isolation to 10⁻³²), NumPy 2.3.5, SciPy 1.17.0. The exclusion relies on interval arithmetic and the stated model. Recheck with another interval implementation before elevating confidence. The separate least-squares control uses seed 2720, 80 starts and verifies full-Gram agreement to 10⁻¹¹. It is not the exhaustiveness argument. Next release just one of the three initial marginal constraints while keeping all relational inputs. Seek a normalized witness at the excluded pair, or a positive separation bound across the remaining continuous family.