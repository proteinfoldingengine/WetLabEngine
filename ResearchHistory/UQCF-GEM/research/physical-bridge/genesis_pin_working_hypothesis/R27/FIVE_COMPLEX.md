# Five complex relationships with one unspecified writer strength

F16 · R27 · Conditional algebraic result · Independent scientific review pending

Keep the [common writer family](WRITER_STRENGTH.md) with any allowed strength. The four alternative preparations have the same scaled sector populations (72−8k, 3k, 5k), 0 ≤ k ≤ 6. Each column has squared norm 72. All sector phases are free. In the order A,B,X,Y retain only

    A†B = 62,     A†X = B†Y = 69+3i,     A†Y = B†X = 59+3i.

This means the data admit these representatives after ray rephasing. It supplies **two signed cycle phases** beyond the five magnitudes in [GAPS](GAPS.md). X†Y is free. The other omission with original level 3844 follows by interchanging the two pairs and conjugating.

## Result

Exactly three values of the middle eigenvalue of the scaled frame sum survive. The intervals below isolate individual algebraic numbers. The parameter x is defined below.

| x | Middle eigenvalue | Compatible k |
|---|---|---|
| 1 | 20 | 1, 5/3, 847/1048 |
| 3721/8210 | between 24.081 and 24.082 | 1 |
| 136806/1128875 | between 26.418 and 26.419 | 5/3 |

Thus the five complex data can reduce the strength to a finite list within this writer family. They leave the original value ambiguous. Releasing the 3:5 relation while retaining equal populations across preparations permits the middle eigenvalue to lie between 20.780 and 20.781, inside the original forbidden interval. Neither the common writer nor the signed phases follow from the five magnitudes alone.

## Reduction to real rows

Set α = 64/√67, β = 3/√67, γ = √5, δ = √(384/67), and u = α+iβ. A common phase on each coordinate makes (A+B)/2 real and (A−B)/2 purely imaginary because A and B have equal coordinate magnitudes. Their sum and difference are orthogonal. The five complex data and the four norms then give

    A = √67 v + iγ w,         B = √67 v − iγ w,
    X = u v + iγ w + δ exp(i(g+d)) t,
    Y = u v − iγ w + δ exp(i(g−d)) t,

where v,w,t are real orthonormal columns in three dimensions. Indeed the two projections on v,w are fixed and the remaining complex line has a real unit vector t. Let x = cos² d. If sin d = 0 then X†Y = 62, restoring the [full reference Gram](WRITER_STRENGTH.md) and its three possible k values. Now assume sin d ≠ 0.

### A row with zero t entry

Such a row must also have v entry zero, since |u|² < 67 and β ≠ 0, by adding the two equal-magnitude equations for X and Y. Hence it is a pure w row of weight 5. This permits only k = 1 or 5/3. The other two weights p,q sum to 67, and after adjusting signs the remaining coordinates of v,t are (√p,√q)/√67 and (√q,−√p)/√67. The equal-magnitude equations in the first remaining coordinate reduce to

    cos(g ± d − arg u) = √384 (p−q) / (2√(4105 p q)).

The second coordinate is automatic by normalization. The two angle choices are distinct modulo 2π, so x equals the square of the displayed right hand side. Both rows of the table with x < 1 occur by taking the two opposite angles. This proves sufficiency as well as necessity.

### No zero t entry

Use v,w,t now for three entries in a single row. Define

    a = cos d (α cos g + β sin g)/δ,       b = γ sin d cos g / δ,
    c = δ sin d (β cos g − α sin g)/(βγ), e = δ cos d sin g / β.

Adding and subtracting the two population conditions gives

    t² − v² + 2a vt + 2b wt = 0,     vw + c vt + e wt = 0.

Equivalently every row, viewed as a column, is an eigenvector of the following matrix with eigenvalue v/t.

    J = [[2a, 2b, 1], [−c, −e, 0], [1, 0, 0]]

Three real orthonormal eigenvectors force J to be symmetric. Thus c = −2b, or tan g = 527/4096. Choose cos g positive by adjusting the sign of t. Since b ≠ 0, no eigenvector of this symmetric matrix can have third entry zero. Otherwise the third and first equations force its other entries to vanish as well. This also rules out repeated eigenvalues.

Write P(l) = det(lI−J). At any eigenvalue l the orthogonal projector is adj(lI−J)/P′(l). Each corresponding row population W = 67v²+5w² therefore satisfies

    P(l) = l³ + (e−2a)l² − (2ae+4b²+1)l − e = 0,
    72l² + (67e−10a)l − 5 − W P′(l) = 0.

The [exact SymPy checker](five_complex.py) eliminates l by a resultant R(W,x). Only even powers of cos d remain. The required pair of weights in ratio 3:5 forces the resultant of R(W,x) and R(5W/3,x) in W to vanish. Its only real root in [0,1] lies strictly between 0.029 and 0.030. Throughout that bracket the cubic R has one root in each of (1,2), (26,27), (44,45), certified by sign changes and exact root counts. These are the three row weights because P has three simple eigenvalues and R is the product of the three corresponding linear factors up to scale. The only possible 3:5 pair uses the larger two roots. This would leave the scalar weight below 2, whereas the writer requires 72−8k ≥ 24. This excludes the case without assuming the value of k.

### Removing the specified ratio

Keep the pure w row in the third sector with weight 5, retain the five complex links, and still require one common population list. Let the other two weights be p and q = 67−p. Increase p continuously from 64 to (67+√4105)/2. In the pure-row construction take g = arg u and choose d by the displayed cosine equation with 0 ≤ d ≤ π/2. Then

    x = 96 (2p−67)² / (4105 p (67−p))

increases continuously from 3721/8210 to 1, since p(67−p) decreases to 96. The opposite angle choices coalesce at the upper endpoint. This path crosses the gap while every ray keeps its third population and the four population lists remain equal. It varies just one common population scalar. At x = 9/10 the middle eigenvalue lies strictly inside the original forbidden interval.

## Spectral check

In the basis v,w,t the frame sum has diagonal (134+2|u|², 20, 2δ²), zero vw entry, and squared off-diagonal magnitudes 4δ²|u|²x and 4δ²γ²(1−x) on vt and wt. Its characteristic polynomial therefore depends only on x. At a trial s between 2δ² and 134 the smallest and largest eigenvalues straddle s, so det(S−sI) changes from negative to positive at the middle eigenvalue. The checker verifies the table and the ratio-release control by exact signs. Run `python five_complex.py` with SymPy and assertions enabled. All parameters describe compatible arrangements. No transformation, readout or temporal conservation is inferred.
