# Equal participation and the information missing from a spectrum

F16 · proposed Q01-R27-EQUAL-PARTICIPATION · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematical result, author checks only. Independent scientific review pending.

**The six R27 reference distances and even the complete reference collective spectrum allow all four dependence shares to differ.** Yet they confine every share strictly between 24.86% and 25.05%. The full complex reference Gram forces exact quarters. One additional realness test on a suitable four-ray cycle already suffices at this spectrum.

Use four scaled rays in three complex dimensions, norm squared 72, with no sector populations or common writer strength prescribed. They lift to the [three-stack isometries](WRITER_STRENGTH.md) because W(q)†W(r) = (q†r/72)I. No physical transformation between examples is assumed. The construction allows arbitrary coefficient rays. It does not establish membership in the narrower common-strength family. For distances alone the [previous unequal examples](ENCODING_ALIGNMENT.md) already refute necessity even in that family.

## Where participation resides

Write G for the Gram, and pᵢ for the normalized squared magnitudes of the coefficients in its unique linear dependence. For rank three the adjugate of G is the projector onto its kernel times the product of the three nonzero eigenvalues. Thus pᵢ is the determinant of the complementary triple divided by the sum of all four such determinants. This follows by diagonalizing G or by the cofactor formula. These are shares in a dependence, not event frequencies.

The squared edge magnitudes in order 01,02,03,12,13,23 are p,q,r,r,q,p with p=3844, q=4770, r=3490. Write T = 72³−72(p+q+r) and D = √(qr) = √(4080²+30²). Every triple determinant is

    T + 124 D cos φ,

where φ is the argument of the directed overlap product around that triangle. Thus exact equality is equivalent to all four real triangle products agreeing. For the full reference Gram each real product is 62·4080, giving four determinants of 7680.

Trace and trace square are already fixed by the six magnitudes. Fixing the reference collective spectrum adds just one scalar, the product 30720 of the nonzero eigenvalues, equivalently the sum of the four triple determinants. In fact fixing just the middle eigenvalue 20 suffices, since the remaining two then have known sum and sum of squares. Hence Σ cos φ = 4·4080/D. Each cosine lies between 4·4080/D−3 and 1. Substitution and D < 4080.111 give the bounds above. They are conservative. Under the **additional** original population assumptions the [five-profile exhaustion](FINITE.md) places every unequal profile outside these bounds. In that narrower model the reference spectrum therefore forces equality.

## A continuous counterexample with the whole spectrum fixed

Gauge the three edges from 0 positive. Write the triangle phases on 012,013,023,123 as

    a−b+c,  a+b+c,  a+b−c,  a−b−c.

The last is fixed by the first three. The small branches suffice even for necessity, since the sum of cosine losses is less than 0.001, making every principal triangle angle smaller than 0.05 radians. No phase wrap occurs. The three independent four-cycle phases on 0123,0213,0132 are 2a,2b,2c. Put

    A = sin² a, B = sin² b, C = sin² c, δ = 1/18497,
    L = pr, M = qr, H = pq, with L < M < H.

Summing triangle cosines gives 4 cos a cos b cos c. Expanding det G, the variable terms are twice 72 times the sum of the real triangle products minus twice the sum of the real four-cycle products. The latter sum is L cos 2a + M cos 2b + H cos 2c. Subtracting the reference case (0,δ,0) gives exactly

    (1−A)(1−B)(1−C) = 1−δ,
    LA + MB + HC = Mδ.

Take any B in [0,δ). Set e=δ−B, A=ex, C=ey and y=(M−Lx)/H. Solve

    x+y−exy = 1/(1−B).

On [1/4,1/2] the left side increases strictly, since its derivative is at least 1−L/H−δ > 0. At the lower end it is below 1, at the upper end above 1/(1−δ). The unique root varies continuously. Choose nonnegative inverse sine angles of the square roots. At B=δ take A=C=0. This endpoint gives the reference Gram up to column phases or conjugation.

These are actual Gram matrices. All first and second principal minors are positive, all third minors are positive by the uniform bound, and the determinant vanishes. Thus each matrix is positive semidefinite of rank three. Its three nonzero eigenvalues equal the reference ones. One can even choose representatives with **the identical frame operator** by factoring each Gram using the same ordered diagonal matrix of nonzero eigenvalues on the output side. No spectrum measurement or motion is needed.

For B=δ/10 one has 0 < B < A < C since x lies strictly between 1/4 and 1/2 and y exceeds 1/2. The four signed sums then have distinct absolute values (equality would require a zero angle or two equal angles). The shares are all distinct. Representative percentages from the numerical replay follow.

| B/δ | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| 0 | 25.04227 | 25.04227 | 24.95773 | 24.95773 |
| 0.1 | 25.03205 | 25.04404 | 24.92466 | 24.99925 |
| 1 | 25 | 25 | 25 | 25 |

## Which extra relation closes the gap?

At this spectrum equal shares require the four triangle angles to have the same absolute value. Squaring the four signed sums and taking differences gives ab=ac=bc=0. The two displayed constraints then force B=δ and A=C=0.

A single real cycle product on **either 0123 or 0132** suffices. The angles are small, so realness gives A=0 or C=0. For B<δ the product constraint gives A+C−AC=e/(1−B). If A=0 the linear constraint gives C=Me/H < e, impossible. If C=0 it gives A=Me/L > e/(1−B), also impossible because L/(1−δ)<M. Thus B=δ. By contrast a real 0213 product alone permits the unequal B=0 example. Reversed cycles give the same test. The two sufficient cycles are recognizable by their smallest and largest product magnitudes.

This locates missing phase information. Realness is an extra condition, not a consequence of the spectrum. No intrinsic selection of that condition or of a population has been proved. The next question is whether requiring one shared but unknown writer strength already excludes the unequal isospectral family, without fixing any phase or numerical strength.

## Verification

Run python equal_participation.py with Python, SymPy and NumPy and assertions enabled. [Exact checks and numerical replay](equal_participation.py) · [output](EQUAL_PARTICIPATION_REPLAY.txt) · [input revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/c683f4f23b602bc37271752dcb681a6d0dd80904). The script verifies the determinant and all four minor identities as Laurent rational functions, then checks rational bounds. Floating point eigenvectors illustrate the shares and cross-check the analytic construction.
