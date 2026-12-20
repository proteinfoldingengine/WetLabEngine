# Does a gain identify its own comparison?

F16 · proposed Q01-R27-INTRINSIC-GAIN · GPT · 20 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay.

**A newly nonzero relation is determined by the old scores. A new physical resource does not follow.** In the archived common-pair geometry, the first assignment alone specifies a unique direction in the span of two original contrasts which it cannot distinguish. Every second assignment that loses one gap and retains the other gives that direction a nonzero score. This test uses four existing ray values per assignment. It requires no assumption that the set of physically available rays or operators is closed under mathematical constructions.

## A calculation using only the original data

Use the two original projector differences D=P₀−P₂ and B=P₁−P₃ of the [private-gap study](PRIVATE_GAPS.md). For any alternative Z denote the signed scores by d_Z=tr(ZD), p_Z=tr(ZB). Take p_X≠0, p_Y=0 and d_Y≠0. X and Y label alternatives without a specified time order. In the intended case d_X is also nonzero.

The determinant

    Δ(X,Z) = p_X d_Z − d_X p_Z

vanishes for X and equals p_X d_Y ≠ 0 for Y. This is a test of whether the two score vectors are proportional. Its absolute value is insensitive to reversing either pair's naming. No extra probability, weighting rule or new operator availability is needed to evaluate the expression from the original data. A mere increase of a gap does not always do this. Proportional enlargement leaves the determinant zero.

The implication has a precise uniqueness property. The equation α d_X + β p_X = 0 has exactly one nonzero real coefficient direction, namely (p_X,−d_X) up to a common factor. Write

    H_X = p_X D − d_X B.

Writing the relation this way uses linear algebra to represent the test. It does not grant physical access to a linear combination. The line is determined by X before Y is specified. The direction changes when the ratio of the original scores changes. It is intrinsic to the scored quartet. Indeed, replacing (D,B) by any invertible real linear recombination M and recomputing both scores multiplies H_X by det M, leaving its line unchanged. The bare projectors alone do not select this line. The trace Gram matrix of D,B is invertible, so perturbations of the local maximally mixed state in their span realize every sufficiently small signed score pair while maintaining positivity. This explains why [a fixed finite list](DISTINCTION_GAIN.md) can miss a gain.

## One orthogonal pair in the original occupied space

At archive strength let K=√46/24, a=59/69 and b=16√5/69. With the local orthonormal frame f,g,n and S(f,v)=|f⟩⟨v|+|v⟩⟨f|,

    D=K S(f,g),    B=K S(f,ag+bn),
    H_X=K S(f,v),   v=(p_X−a d_X)g−b d_X n,
    R²=‖v‖²=p_X²−2a p_X d_X+d_X² > 0.

The only nonzero eigenvalues are ±KR, both simple. The corresponding unit rays are

    u±=(f ± v/R)/√2.

If Q± denote their projectors, then Q₊−Q₋=H_X/(KR). This is the unique unordered **orthogonal** ray pair whose difference lies along the selected line. At X the two scores coincide. At Y their gap is exactly

    |tr(YQ₊)−tr(YQ₋)| = |p_X d_Y|/(KR).

For arbitrary Z the numerator is |Δ(X,Z)|. This normalized gap is computable directly from the four original scores in each list and the inherited constants. There is no need to assume a complete family of ray comparisons. The orthogonal representation is more specific than the determinant test and uses the archived rank-two form. It should not be extrapolated to arbitrary operator pairs.

Both new rays have squared overlap 1/2 with f. None of the original seven rays has that value. The rays therefore differ from all seven, although their difference operator is already in the original two-dimensional contrast span. The new comparison adds no independent score coordinate.

## What the seven scores leave undetermined

Information about a difference need not determine either constituent score. In the [local hidden form](HIDDEN_IDENTITY.md), let A be a traceless difference invisible on the local seven rays with free real coordinates x,y. Its signed intersection-frame matrix has upper entries 2iy, −2i(x+y), 0, with zero diagonal. Substitution of

    √276 v = (p_X+d_X) w₄ + (p_X−d_X)(w₆−i w₅)

gives

    tr(AQ₊) = tr(AQ₋) = y(p_X²−d_X²)/(138R²).

For p_X²≠d_X² this changes both scores by the same nonzero amount when y≠0. Sufficiently small opposite perturbations of a full-rank local state realize the ambiguity without altering any of its seven scores or the selected line. At p_X²=d_X² this particular ambiguity vanishes for the entire local trace-zero kernel. These claims concern one local list with fixed local trace. More joint data could remove the ambiguity.

## Relation to the six-copy example

In [the preceding example](DISTINCTION_GAIN.md) p_X=10d_X, d_Y=d_X up to local orientation, and p_Y=0. In each copy the normalized gap is zero at X and √(86400/5789)|d_Y| ≈ 3.86327031 |d_Y| at Y, about 0.00545874 in absolute score units. The earlier integer-coordinate pair gave 92160/24109 ≈ 3.82264 times the surviving gap.

The two calculations identify **the same operator direction**. The earlier projector difference equals (9216/24109)(10D−B). Its rays are nonorthogonal. For the new pair the ratio of the w₅ to w₄ coefficients has imaginary part −9/11. Thus neither eigenray is in the real projective frame generated by spans and intersections of the four originals alone. Claiming those operations generated the eigenrays would be incorrect. Both representations yield their gaps from the original projector scores.

## Limits and replay

The direction already exists as a relation in X, where its score vanishes. The other assignment exposes it. No state change, independent record, preparation, measurement or channel is established. Without permitting even derived mathematical comparisons, the original finite list still admits the earlier no-gain example.

Run python intrinsic_gain.py with SymPy and assertions enabled beside the dependencies of [scale_free.py](scale_free.py). [Verifier](intrinsic_gain.py) · [Frozen output](INTRINSIC_GAIN_REPLAY.txt). The script checks the symbolic identities, local kernel, six exact compressions and the relation to the previous comparison.
