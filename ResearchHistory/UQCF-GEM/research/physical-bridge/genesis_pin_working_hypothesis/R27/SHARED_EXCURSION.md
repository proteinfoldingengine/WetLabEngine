# How far a common population must change

F16 · R27 · Conditional analytic control · Independent scientific review pending

Start at the **actual reference columns** A,B,X,Y of [GAPS](GAPS.md). Keep the five [complex overlaps](FIVE_COMPLEX.md) fixed, including their two signed cycles. All four columns must share a population profile at each point, but no ratio or individual population is fixed. The three sector projectors stay fixed. Measure the largest absolute displacement of the scalar probability from 64/72 along a continuous family reaching middle frame eigenvalue 20.5.

**The minimum possible peak displacement is (√4105−61)/144 ≈ 0.02132135**, about 2.13 percentage points. The same threshold holds for the largest displacement among all three probabilities. It is attained with the third probability fixed. This is a statement about paths through compatible configurations. A disconnected alternative at the original population need not be far away in population space.

This question differs from the [pinned-anchor calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7859282701), where three columns stay exactly fixed and the fourth can have a separate profile. Here all four can vary together. The two path classes do not contain each other.

## A path attaining the bound

Use scaled weights p, q = 67−p, 5. Increase p from 64 to p* = (67+√4105)/2. Write T = 64+3i and

    D = (4105+p²−q²)/2,    h = √(384(pq−96)),    Z± = T(D±ih)/4105.

Then |Z±| = p, |T−Z±| = q and Z−(64) = 64. Put A,B = (√p,√q,±√5). For X,Y use the first two components (Z/√p, (T−Z)/√q) and the third components √5, −√5 respectively. First use Z− for both X and Y. This holds the full reference Gram matrix fixed. The choices coalesce at p*. Return to 64 with Z− for X and Z+ for Y. This holds the five complex links fixed. The [pure-row calculation](FIVE_COMPLEX.md) gives a final middle eigenvalue above 24, so this family crosses 20.5 and the whole earlier gap. The largest absolute changes of the first two probabilities are equal.

## Why a smaller excursion is impossible

Write p for the common first scaled population. Suppose its entire displacement is strictly smaller than p*−64. Then 62 < p < p*. Choose ray phases by the five nonzero complex links, possible continuously by a spanning tree. Their residual common phase cancels below. Define

    I = Im[(64−3i) conjugate(A_S) X_S].

Use χ = cos² d from [FIVE_COMPLEX](FIVE_COMPLEX.md), a continuous quantity since X†Y = |u|²−5+δ² exp(−2id). It starts at 1, and must leave 1 to reach the specified eigenvalue. While χ = 1 the full Gram is the reference Gram. We show that I cannot vanish there under the proposed displacement bound. Initially it is −192.

Use the sign decomposition x ± y ± z in [WRITER_STRENGTH](WRITER_STRENGTH.md). The row argument there precedes the ratio restriction, so it applies to any common populations.

- If z occupies one row, that row has weight 5 and is outside S. The two remaining contributions to T have lengths p and 67−p. If I = 0 they are collinear, so √4105 is 67 or 2p−67. Both are excluded.
- If y is confined to a row, that row has weight 3 and is outside S. Then X_S = A_S and I = −3p.
- If x is confined to a row it must be S by its weight 8585/131. Then conjugate(A_S) X_S = 131/2 − 9/262 + 3i and I < 0.

At the first departure from χ = 1 we therefore have I < 0 by continuity. Take a sequence with χ < 1 approaching that point. A pure w row along a subsequence would force p → p* by the formula for χ, impossible under the strict displacement bound on the compact path.

Otherwise use the symmetric matrix J of [FIVE_COMPLEX](FIVE_COMPLEX.md). Pass to a convergent subsequence of real frames and phase factors, taking cos g positive. In the limit C = cos d = ±1, b = c = 0, tan g = 527/4096. The w eigenvalue −e is separate from the two eigenvalues of the vt block because e² + 2ae − 1 ≠ 0. The limiting S row is an eigenvector and cannot be pure w because p > 62. Hence w_S = 0. In the vt block the eigenvalue l = v_S/t_S has magnitude above 1 since p = 67v_S² > 62. Its equation l²−2al−1 = 0 implies its sign is that of a, hence that of C. But now

    I = √67 δ v_S t_S C (64 sin g − 3 cos g) > 0,

contradicting the sign at departure. This proves the lower bound. The [symbolic check](shared_excursion.py) verifies the identities, signs and rounding. No cost-minimizing behavior, physical interpolation or clock is posited.
