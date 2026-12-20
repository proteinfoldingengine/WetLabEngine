# Symmetric compatibility and a strict order of permissible partners

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical deduction and exact census

## Two questions

Does exchanging the two participants change joint feasibility? No. Does replacing one participant by another preserve feasibility in one direction only? Yes, for the shared normalization model of [Section 4.20](../cross-geometry/cross_geometry.md). This comparison uses existing contrasts and no time or physical channel. It tests alternative configurations. It does not assert that any substitution occurs.

## General trace argument

Take a finite pattern P of exact traceless Hermitian differences on one sector, consistent under addition along paths. Write the differences as Dᵢ−Dⱼ with Dᵢ traceless. Let m(P) be the smallest trace of a common H such that H+Dᵢ ≥ 0 for all i. This number is invariant under common traceless changes of origin and relabeling. Feasibility follows by adding a large multiple of identity. A minimizing sequence has bounded trace, and positivity of each translated matrix makes it bounded, so a minimum exists. If the pattern is given by density matrices ρᵢ, use Dᵢ=ρᵢ−I/d. Substituting G=I/d−H gives m(P)=1−max Tr G over G≤ρᵢ, exactly the exclusion score of Section 4.7. This is the dual of the [state exclusion program](https://doi.org/10.1103/PhysRevA.89.022336) in the paper's normalization. Evaluating a minimum is a bound on feasibility and requires no physical optimization.

Compare two prescribed diagonal-sector patterns P,Q in a common trace-one family, with no prescribed off-diagonal differences. A pattern on a subset of labels constrains only those entries. A missing label can repeat any one sector entry at the same trace. Every pair of sector traces sums to one for each label. For the equivalence below we use a common trace in each sector across the family, as in Section 4.20. Under this comparison,

P and Q fit together exactly when m(P)+m(Q) ≤ 1.

Necessity follows from positivity of both principal blocks. Sufficiency follows by allocating any remaining trace as common positive offsets and taking block diagonal matrices. Arbitrary off-diagonal coherence cannot loosen this bound. The theorem uses a shared trace and independent sector constraints. Couplings required between the sectors or a relaxation of common sector weights define different questions.

For any common candidate list define K(P) as all patterns that fit P. If m(P)>m(Q), then K(P) is contained in K(Q). Inclusion is strict precisely if the list contains a partner of cost in (1−m(P),1−m(Q)]. This proves a one-way implication without prescribing which side will be more restrictive. In a full comparison allowing any two-label qubit contrast and 0≤m(Q)<m(P)≤1, every cost in [0,1] is achievable with two diagonal states at that trace distance. In particular a pattern forcing more than half the weight excludes some individually balanced partners. A compatible partner of that pattern necessarily needs less than half and admits every partner that fits at balance. With unrestricted candidates even that weaker partner can exclude costly alternatives.

## Existing example and finite controls

For the [four-state coordinates of Section 4.19](../forced-imbalance/forced_imbalance.md), the eigenvalues of a Pauli block show m=R/2 where R is the smallest enclosing radius. The full X pattern has cost 0.520338051 and full Y has cost 0.178325914. The corresponding partner ceilings are 0.479661949 and 0.821674086. The two sectors themselves are recovered from the centered contrast squares in that family. The illustrative alternatives reuse sector patterns. They need not reproduce that orientation rule when recombined.

Use all pairs, triples and the quadruple in each sector as the same 22 labeled candidate patterns. Each comparison uses one pattern per sector, so testing X against one of its own subsets is a hypothetical placement of that subset in the other sector. There are no new state labels. It is not a second realization already present. Symmetry, exact support checks and the rational census give:

| Pattern | Number of patterns | Allowed partners per pattern |
|---|---:|---:|
| Full X | 1 | 17 |
| X triple | 4 | 21 |
| X pair or any Y | 17 | 22 |

There are 475 feasible and 9 infeasible ordered comparisons including self-comparisons. The excluded entries are full X with itself and both orders of full X with each X triple. For example X123 costs 0.490442846. It fits Y with combined cost 0.668768760 but fails X at 1.010780897. The different set sizes therefore reflect strict nesting, not just counts. There are three distinct sets for this list, with no claim of three universal levels. Halving every contrast on both axes makes all 484 comparisons feasible. The order of minimum weights survives the rescaling, while the finite set differences disappear.

As a control against mistaking this for causality, for any feasible pair P,Q the weight of P ranges from m(P) through 1−m(Q). The width 1−m(P)−m(Q) is exactly the width for Q as well. Any increase of either minimum by a given amount decreases the remaining slack equally. Neither time order nor a privileged direction of action follows. The result orders permissible alternatives.

Run python partner_order.py with SymPy and assertions enabled. Compare stdout with partner_order.txt. Run python partner_order_plot.py with Matplotlib for the matrix. No claim of literature priority.
