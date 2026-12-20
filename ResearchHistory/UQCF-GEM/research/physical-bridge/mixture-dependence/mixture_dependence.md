# Distinguishing sector existence from mixture dependence

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical result and exact controls

## What the hierarchy does and does not force

In the [Section 4.21 model](../partner-order/partner_order.md) the feasible pair criterion is m(X)+m(Y) ≤ 1. The zero contrast pattern has cost zero. If a pair is possible, either pattern is possible with the other's contrasts zero. Indeed a constant positive matrix in the other sector can keep its weight unchanged. This compares configurations without positing a removal operation. There is no implication that either entire pattern must be present to make the other feasible. This conclusion needs the independent block constraints of that model.

There is a different question within a single list. Can the existence of a distinction between two mixtures in Y require the same mixtures to be distinguishable in X? For signed coefficients c with sum zero define X(c)=Σ cᵢ xᵢ and Y(c)=Σ cᵢ yᵢ in the [Pauli coordinates](../forced-imbalance/forced_imbalance.md). The common offsets cancel. Every nonzero c is proportional to the difference of two probability lists by separating its positive and negative entries. The test quantifies over all such comparisons. It does not assume a physical preparation or measurement.

Y(c) ≠ 0 implies X(c) ≠ 0 for every c precisely when ker X is contained in ker Y on the zero-sum space, by contraposition. The implication is strict precisely when the inclusion is proper. This is about the same coefficients on the same labels. No physical flow or causal necessity follows.

## A geometric guarantee for the first implication

If the full X radius exceeds one while every proper subfamily fits radius one, the X points are affinely independent. To see this, the center of the smallest enclosing ball lies in the convex hull of the boundary points. Otherwise moving it slightly toward that hull reduces the maximum distance. Take a minimal convex representation of that center. Its points are affinely independent, since a dependence would allow reducing a coefficient to zero. The weighted mean squared distance to any center is the squared radius plus the squared displacement of that center. Thus these points alone require the full radius. Minimal failure of balance requires all labels to occur in this representation. This is the familiar [smallest enclosing ball support property](https://doc.cgal.org/6.1.3/Bounding_volumes/classCGAL_1_1Min__sphere__d.html).

Hence X(c) cannot vanish for any nonzero c with zero sum. Every distinction of mixtures in any Y on the same labels must also be present in X. This implication needs no supplied mixture weights. The actual four-state Y in Section 4.19 is also affinely independent, so the converse holds there too. The original family has no strict one-way mixture dependence.

## Holding all 484 answers fixed

Keep X unchanged. For each of the four choices of a Y point use its orthogonal projection onto the plane of the remaining three as an alternative fourth coordinate. These are four static controls. Each alternative has affine rank two and every triple has rank two. No pair of individual labels merges. The single nontrivial affine relation gives a unique pair of disjoint mixtures up to exchange. With label 1 projected, the exact relation reads

79810 y₁ + 12461 y₂ = 36026 y₃ + 56245 y₄.

Both sides have coefficient sum 92271. Dividing by that number gives two convex mixtures. The corresponding X points differ. In the other direction, equality in X requires identical probability lists and therefore equality in Y. This strict implication is an additional property of the comparison family, not the original data. A small out-of-plane perturbation restores affine rank three, so the exact equality is fragile.

For each projection the replay also tests a uniformly rescaled copy with the full Y minimum weight exactly restored. All eight alternatives agree with the original on each of the 484 ordered tests of Section 4.21. The four rescaled versions retain both full-sector minimum weights. Positive definite anchored Gram differences verify that every nonzero zero-sum contrast still yields the same sector orientation by its centered square. The original X and each new Y have radii below 1.1 and 0.9 respectively, so t=0.1 gives a strictly positive joint realization about their enclosing centers. The common split and weights are a feasibility witness, not physical selection.

## Scope

Independent existence of whole patterns, inclusion of the sets of permissible partners, and implication between mixture distinctions are different relations. The 22-pattern census does not determine strict inclusion of the kernels. This does not establish that every possible test of the geometry is insensitive to the difference. No irreversible event, prescribed substitution or temporal dependency is used.

Run python mixture_dependence.py with assertions enabled and SymPy. It imports the sibling partner-order/partner_order.py and checks the original and alternative families using exact arithmetic. Run python mixture_plot.py with NumPy and Matplotlib for the first projection. The rendering uses two coordinates of X and the full plane of the alternative Y, independently scaled. The plot is illustrative and the equality is verified algebraically.
