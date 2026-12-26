# Does least overlap select loss?

Use the [overlap notation](GEOMETRY.md). The least possible s=M/[pg(1−d²)] at fixed P and fixed five rows is

    s_min = 1−c²/(1−d²)   for c+d ≤ 1,
          = 2(1−c)/(1+d)  for c+d ≥ 1.

These formulas agree at c+d=1. The minimum selects loss exactly when at least one Gram is proportional to the identity. For cd>0 it is strictly below the loss value 1−c², so every minimizer has rank two in the comparison. This is a conditional optimization. The model supplies no requirement to minimize M.

Indeed the triangle condition and q+ + q− ≥ 2√(q+ q−) give

    s ≥ max{2t, f(t)},    f(t)=1−c²−2cdt+(1−d²)t².

The parabola reaches its minimum at cd/(1−d²). Its first intersection with 2t occurs at (1−c)/(1+d), since the other root (1+c)/(1−d) is at least one. The lower envelope of allowed s is minimized at the smaller t★ of these two candidate points. There s_min=f(t★)≤1−c²≤1. Choose q± as the roots of Q²−s_min Q+t★²=0. Both lie in [0,1], and √(1−s_min+t★²)−dt★=c gives the required phases. If cd>0 then t★>0 and f(t★)<f(0).

If the six rows must be independent and at least one such completion exists, the same number is the infimum. For cd=0 the [fixed-row proof](../intrinsic_relative_rank/README.md) already gives a loss example with independent rows. For cd>0 hold t★ fixed and increase s slightly. The triangle condition permits

    f(t★) ≤ s ≤ 1+t★²−(c−dt★)²,

an interval of positive length 4cdt★. The two roots are now distinct in (0,1), and both orders are admissible. For either order choose phases producing the prescribed inner product. Changing the common phase of both z components and, independently, that of both e components preserves that product. The linear span therefore separates the pair of z coefficients from the pair of e coefficients. Each pair has different ratios of magnitudes across the two orders, giving two independent directions for each. All four linear directions allowed by the original orthogonalities are spanned. Some completion must escape the span of the other five rows, by the assumed feasibility of independence. This holds arbitrarily close to s_min. Attainment in the independent subset is separate.
