# Joint preservation is possible. Refining a paired distinction has a cost.

F16 · proposed Q01-R27-COMPATIBILITY · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**No further redistribution follows from preservation alone.** The global ray dependencies and the new complementary equalities hold simultaneously in the very same encoding. A different demand, distinguishing inputs that were grouped together, conflicts with preserving all the surviving distances. How many distances must give way depends on which survived.

## Static compatibility

Use the [seven rays](OVERLAP_COST.md) and the [14-loss case](DEPENDENCY_FEEDBACK.md). The four original rays and three intersections give 21 trace distances. A common isometry into N and E preserves the global Gram matrix, all vector dependencies, and every global comparison. Suppose N retains exactly seven distances at their input values and E distinguishes some original alternatives. Then the four original E outputs occur in two equal pairs. Let S denote the seven retained edges.

The same joint state simultaneously determines its original global geometry, both marginal descriptions and all correlations. Leaving it fixed satisfies every one of those constraints, including the new paired equalities. Even in a formal comparison allowing maps, the identity on the joint space satisfies them all. The original pure rays and the paired marginal states refer to different mathematical objects. Requiring one marginal alone to retain all global distinctions as well would add a constraint.

The analysis below tests stronger demands to locate a possible conflict. It does not assume an encounter, time step, compulsory choice or physical availability of the three intersection preparations. None of the bounds makes a new distinction necessary.

## Conditional refinement theorem

Consider any joint extension N′EF of the same input family by a common isometry, keeping the E outputs fixed. It suffices that the old E pair distinction survive. Count an additional loss whenever an edge in S is strictly below its input distance in N′. The theorem concerns those seven edges only. It does not assume anything about regaining other distances. The new distinction may reside in EF correlations alone. The number of distinct EF outputs counts unequal density operators, not perfect discrimination.

| Demand on the four EF outputs | Minimum additional losses among S | Eligible S patterns |
|---|---:|---:|
| Keep the two existing classes | 0 | 16 of 16 |
| Separate at least one previously equal pair | 3 | 16 of 16 |
| Separate both previously equal pairs | 3 | 4 of 16 |
| Separate both previously equal pairs | 4 | 12 of 16 |

These are universal lower bounds for each pattern and attainable minima when the initial encoding can be chosen within the pattern. Attainment for every previously fixed physical implementation is not asserted. The numbers of patterns are not probabilities.

For example, the [earlier witness](OVERLAP_COST.md) retains 05, 15, 23, 24, 34, 45, 46. In that pattern one split requires at least three further losses and both require at least four. A separate pattern retaining 01, 02, 04, 13, 14, 45, 46 admits both splits with three. The original E grouping is 01 versus 23 in both examples. Thus even the paired identities and count of remaining distances do not determine the full restriction.

## Why the surviving edges matter

Use the real constraint system of the [previous verifier](DEPENDENCY_FEEDBACK.md). For any subset T of preserved edges, every Hermitian test of EF pulls back to a member of the nullspace U(T) defined by the two real rows per edge. Its four expectations form the evaluations on the original inputs. Equal columns of the evaluation matrix force identical EF states, since no Hermitian test can separate them. This is a proof using linear functionals, not a prescription to perform tests.

Of 226 candidate seven-edge sets, exactly 16 admit an original signal. In every such case U(S) has dimension two, spanned by the identity direction and one nonconstant direction. Thus all complementary expectations on the input span are affine functions of just one fixed expectation. If all S survive, even the combined EF system cannot split either original pair.

The [new verifier](compatibility.py) checks the subsets of each S in decreasing order of size until the required number of unequal columns is possible. At most four of the seven can remain for the first split. Requiring four unequal columns allows four survivors for four patterns, but only three for the other twelve. The latter distinction is stronger than the earlier count bound in which the old surviving edges were not specified.

## Exact joint witnesses

Choose Hermitian H and K from the nullspaces for S and the selected subset T, undoing the coordinate scaling as in the preceding verifier. Scale them sufficiently small that I ± H ± K are strictly positive for all signs. Choose H separating the original classes and K separating all permitted evaluation columns for T. Exact finite search avoids accidental equalities. Define, for signs s,t,

    A_s = (I + s H)/2,       B_st = (I + s H + t K)/4.

The initial isometry sums √A_s ψ with matching orthogonal labels s in N and E. The extended one sums √B_st ψ with label (s,t) in N′, s in E and t in F. Summing over t returns A_s. Thus the old E channel is exactly unchanged on the entire input space. EF has orthogonal label probabilities given by the B_st. Even F alone separates the requested alternatives in the examples.

These two descriptions are compatible through N alone if such a comparison is wanted. On the s branch send a vector z to the sum over t of √B_st A_s^(−1/2) z with the labels above, leaving E alone. This is an isometry because Σ_t B_st = A_s. The [contrast criterion](DIRECTION_RECOVERY.md) makes the surviving set in N′ precisely the intersection of the sets annihilated by H and K. The script checks strict positivity, all 21 residuals and the exact retained set for both targets in each pattern. This construction proves feasibility. The information does not select the extension.

## A repeated signal and a new distinction are different demands

In the initial binary witness one may instead correlate F with the existing orthogonal label s. Both N and E separately remain unchanged, while F carries the same binary distinction. The old joint NE correlations need not survive. In fact if F distinguishes an original pair, at least 14 of the 21 input distances must shrink in N′E by the earlier theorem. If all seven in S remain in N′, contractivity under partial trace guarantees those seven survive in N′E too. Exactly the other 14 must then shrink there. Full N′EF still preserves every input overlap.

Thus exact preservation of all old joint distances excludes a further exterior signal. Preserving just the old marginals permits repetition. Resolving a new distinction requires additional losses in the retained description. None entails that a further signal appears.

Run compatibility.py with overlap_cost.py in the same directory, Python and SymPy with assertions enabled. Compare [exact replay](COMPATIBILITY_REPLAY.txt). All claims refer to the archived complex configuration. Formal independent review is pending.
