# What does a zero target mean when the cut moves?

**Moving the counting line can change which answer is called zero.** The original [v15.26 program](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.26-response-selector-rank/selector_rank.py#L17-L42) counts horizontal edges starting in column zero and vertical edges starting in row zero. Its reported 0.8571428571 discrepancy from the minimum-norm current is exactly 6/7. We varied the location of that count.

## Which currents can the readings identify?

Use the archived orientation with boundary B and face boundary C. The grid has L² vertices, 2L² edges and L² faces. For a unit horizontal edge δ from (0,0), q = Bδ has a minus at its tail and a plus at its head. We require Bj = −q. The local solution −δ works immediately. Let j₀ be the solution in im Bᵀ. It exists uniquely because the graph is connected, q has zero sum and the constant term in a vertex potential does not affect its gradient. It minimizes the ordinary sum of squares since im Bᵀ is orthogonal to ker B.

The remaining freedom has dimension L²+1. Of that, L²−1 directions come from faces because a face combination with zero boundary must be constant across adjacent faces. Two constant unit flows u and v on horizontal and vertical edges complete the space. They have zero face circulation and nonzero independent totals. They are perpendicular to the face boundaries. Consequently imposing Cᵀj = 0 leaves precisely j₀ + au + bv. One horizontal and one vertical cut determine a and b.

For nonzero face targets the sum of the requested circulations must be zero since C times the all-ones vector is zero. A single 1 among zeros is inconsistent regardless of cut targets. The dimension count above shows this is the only dependence for the L² face readings and two cuts on the cycle space. Full column rank means **at most one** solution for each target. The historical solver checks consistency too.

## An exact comparison for any L ≥ 3

Let Hₖ sum the horizontal current on edges starting in column k. Summing Bj = −q over column k gives Hₖ₋₁ j − Hₖ j = −Σᵧ q(k,y). Every cut of a cycle agrees. At j₀ the sum over cuts is zero because j₀ is a gradient. For the unit defect the cut through the changed edge is therefore −(L−1)/L and each other cut gives 1/L. Vertical counts vanish.

To demand zero at horizontal cut k while keeping zero face circulation and vertical count, use

`jₖ* = j₀ − (Hₖ j₀/L) u.`

Indeed Hₖ u = L and ‖u‖₂ = L. The answer changes by distance (L−1)/L at the defect cut or 1/L at any other cut. The two answers are exactly one unit apart. Their average **over the L cut locations with equal weights** gives j₀. For any neutral source, uniform averaging over both cut positions likewise returns the gradient because its horizontal and vertical totals vanish. Equal weights are part of this comparison. Choosing one fixed cut is not translation-equivariant on the family of input sources.

## Moving coordinates or changing the question?

If H′ = H + AB, then H′j = Hj − Aq. To ask for the same current, change a target y to **y − Aq**. For example Hₖ − H₀ equals minus the sum of boundary rows for columns 1 through k. Keeping zero numerically on both cuts changes the requirement when the intervening source is nonzero. This is different from taking invertible combinations of two fixed rows and transforming their targets, as in [v15.27](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.27-target-origin/README.md).

[Exact replay](cuts.py) · [Saved results](cuts.json). For L = 3 through 9 the code solves square systems over the rationals, checking both orientations and every relative position. It independently constructs the gradient from a reduced vertex Laplacian and verifies the transformed targets. The local and distributed currents use the same source. Zero circulation on each face is already an additional assumption. A counting convention does not make that assumption physical.
