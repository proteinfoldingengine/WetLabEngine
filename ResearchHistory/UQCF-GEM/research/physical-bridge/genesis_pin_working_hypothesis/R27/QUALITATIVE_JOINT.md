# Can equality and distinction alone force conflicting local requirements?

F16 · proposed Q01-R27-QUALITATIVE-JOINT · GPT · 20 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Yes for some pairs of qualitative requirements. No for the geometry alone.** In the [archived joint placement](JOINT_EXCLUSION.md), five equalities together with retained distinctions suffice to exclude every common state, without specifying a score magnitude or order. Every individually permissible pattern also has a compatible partner. The two results have different quantifiers.

## What is given

Keep the previous two overlapping seven-projector lists P,Q on one three-dimensional occupied space. P₀=Q₂ and P₂=Q₀ are the same actual endpoint projectors. No order of the two endpoints is physically preferred. Each list has four originals and three intersections. A pattern says only which scores tr(ρR) coincide and which differ within a list. It specifies no values, signs or ordering. Equality of two scores does not identify the two projectors. The test asks for one density matrix giving both patterns. Independent local descriptions may instead use separate states.

## A short certificate

For either list write x,y for its endpoint scores, u,v for the other originals and j,k,l for the intersection scores in index order 4,5,6. The inherited operator dependence and the [shared contrast](JOINT_EXCLUSION.md) give

    36(x+y+u+v) = 10j + 3k + 131l,
    C = c(x+y) + bj + k − a(u+v),

where a=18(24−√530)/5, b=(62√530−1419)/5 and c=a−(b+1)/2. C has the same value in both lists on every common state. When j=k=l=z, elimination gives

    C = (a+c)(x+y−2z).

Since a+c is positive, if the three intersection scores coincide within each list, their common levels must coincide across lists. No match between individual intersection lines was used.

Require in one list that all three intersection scores equal one endpoint score. In the second require that all three coincide but differ from both endpoints. The endpoint scores are distinct. These are three independent ties in the first list and two in the second. They conflict for either naming of the endpoints. The contradiction needs no specified value, magnitude, order, interaction or choice of a resolution.

To check individual feasibility, use centered coordinates (x,y,u,v,j,k,l) proportional to (0,1,−3,2,0,0,0) and (0,1,3,4,2,2,2). Each satisfies the dependence. The second may swap its first two entries to agree on both actual endpoints at the level of differences. These numbers witness possible patterns, not input data. The range argument below guarantees full-rank local states.

A related sign test puts the intersection level at one endpoint in the first list and at the other endpoint in the second. Then the two formulas for C are equal in magnitude and opposite in sign for any nonzero endpoint gap. This forces a sign conflict without choosing which endpoint is higher. Requiring the different endpoint associations supplies an extra relationship. The five-tie example avoids even this association in the second list.

## Exact count and minimum

Partition each labeled list into equal-score groups and require distinct scores between groups. Of 877 partitions, 814 are individually attainable. Compare ordered pairs of these partitions that agree on whether the common endpoints are tied. No other inter-list comparisons are imposed.

| Endpoint condition | Compatible | Excluded | Minimum tie count for exclusion |
|---|---:|---:|---:|
| Tied | 29,200 | 384 | 6 |
| Distinct | 357,458 | 54,706 | 5 |
| Total | 386,658 | 55,090 | 5 |

The tie count is seven minus the number of groups per list, summed and counting a shared endpoint tie once. It measures independent equality statements on the named scores before the quantum identities are applied. The count is over labeled combinatorial patterns, with no probability interpretation.

As a sensitivity test, keep the fixed projectors and allow the second pattern to exchange which endpoint receives which score group. Of 441,748 pairs, 47,802 fail both assignments, 14,576 fit one, and 379,370 fit both. This changes only the endpoint roles in the pattern. It does not cover arbitrary relative Hilbert-space placements.

## Why the enumeration is exact

The score differences in one list have real rank five, and those in the joint list have rank eight. The [operator verifier](qualitative_operators.py) checks both by exact arithmetic. Work modulo addition of a constant to each list. A single list satisfying the displayed dependence then has five free real coordinates. Thus every such vector of differences is realizable by a traceless Hermitian perturbation of I/3 after sufficiently small positive scaling. The identity is an interior point after normalization. Any finite perturbation can be made small enough for positive definiteness. This preserves all ties and distinctions.

After both local dependences the two independent shared constraints are equality of C and agreement on the endpoint difference D, with its sign corrected for the exchanged indices. The resulting linear space has dimension 5+5−2=8, exactly the joint rank. These conditions therefore suffice for a common perturbation. No additional matching of score offsets is necessary because the inputs only specify within-list patterns. Scale the joint perturbation once for both lists.

The [census](qualitative_joint.py) combines coefficients by tied group. A local partition fails precisely when the combined dependence has exactly two nonzero coefficients, forcing two different groups equal. Otherwise no required difference is identically zero, and finitely many proper hyperplanes cannot cover a real vector space.

For each valid pattern project its linear solution space onto (D,5C). Its image is a point, a line or the plane. For each required nonzero difference, temporarily set it to zero. If the image shrinks, that smaller subspace must be excluded because the difference vanishes on every preimage there. If the image does not shrink the difference can be made nonzero in every fiber. Finitely many forbidden proper hyperplanes can be avoided simultaneously in a fiber. The program intersects the two images with these exclusions, using integer arithmetic for rational coefficients and pairs of rational coefficients for the independent terms 1 and √530. No numerical tolerance or random sampling enters a decision.

## What does the geometry force?

Every valid local pattern admits a compatible partner. Copy its differences into the other list, exchanging the endpoint indices to respect actual endpoint identity. The local dependence and C are invariant under this exchange, and D agrees in common coordinates. The joint range argument applies. The all-distinct pattern is one example. Thus the inherited geometry does not require any of the extra ties in the conflict example.

The five ties with retained distinctions forbid one common description. If all these requirements are kept, no state satisfies them. Dropping a tie or losing a distinction changes the problem. No transition or choice of a changed requirement follows. These results concern the specified R27 score geometry, not arbitrary preparations or quantum dynamics.

## Replay

Run python qualitative_joint.py with the Python standard library. Run python qualitative_operators.py with SymPy and the sibling dependencies of joint_exclusion.py. [Census output](QUALITATIVE_JOINT_REPLAY.txt) · [Operator output](QUALITATIVE_OPERATORS_REPLAY.txt). Both replays are author checks.
