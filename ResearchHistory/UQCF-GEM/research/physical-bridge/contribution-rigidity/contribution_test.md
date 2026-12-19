# Four fixed contributions permit reconnection. Adding overlap ratios isolates geometries.

Genesis Pin research note • Candidate result for independent review • Follow-up to PRs 375 and 376

## Meaning of contribution

For four normalized complex rays with one dependence involving all four, write Σ cᵢ ψᵢ = 0 and normalize Σ |cᵢ|² = 1. The contributions pᵢ = |cᵢ|² are invariant under individual rephasings and independent of any population distribution. A single such dependence with every triple independent implies rank three. No ambient dimension is fixed. The argument assumes pure-state Gram geometry. In a higher-dimensional kernel there need not be a unique choice of contributions.

## Contributions alone

Rephase the rays to make cᵢ positive. The weighted Gram matrix K = diag(√p) G diag(√p) is positive semidefinite with diagonal p and kernel exactly the span of the all-ones vector. Conversely these conditions give the required rays. For fixed p, any convex combination of two such matrices is positive definite on the complement of that vector, has diagonal p and annihilates the same vector. Thus every pair is connected with rank and every triple's independence preserved. This proof even keeps the same coefficient vector in a common gauge. The concrete path below avoids zero overlaps. A path denotes feasibility only.

## Holding the relative strengths as well

Start with the actual first configuration from PR 376. In edge order 12,13,14,23,24,34, H is Hermitian with diagonal zero, upper magnitudes w = (502,505,508,511,514,517), and phases i except −i on 24. Let d = −λmin(H). Set G = I + H/d. The characteristic polynomial is x⁴ − 1557699 x² + 606361230864. Its largest root d lies in (891,892). For normalized null vector v of G the projector P = vv* equals

    (dI − H)(H² − (1557699 − d²)I) / (2d(2d² − 1557699)).

This follows by evaluating on the four eigenvalues. Then p = diag(P), and Kᵢⱼ = Pⱼᵢ Gᵢⱼ. The shares are approximately (0.03042248, 0.22560250, 0.32319251, 0.42078251). They are inherited from the example. No equality or particular phase is required in the compatibility test.

Write X for the upper entries of K. Any admissible change at fixed contributions has upper entries

    T(a,b,c,d',e) = (a+ic, b+id', −a−b−i(c+d'), −a−b+ie, b+i(c−e), a+i(d'+e)).

These are exactly the five real freedoms. Real parts have six entries subject to four independent row sums. Imaginary parts form an antisymmetric flow with three independent row sums. The displayed columns are real-linearly independent. The six equations for y in R⁵ and unknown positive squared scale L are

    |Xⱼ + (Ty)ⱼ|² = L |Xⱼ|²,     j = 1,...,6.

The factors √(pᵢpⱼ) cancel. These equations fix ratios only. The absolute scale and all phases are free. The script certifies at least three isolated real solutions with positive physical Gram matrices on the independent support.

| Solution | Squared scale L | Overlap magnitudes, approximate range | Absolute winding |
|---|---:|---:|---:|
| Original | 1 | 0.563188–0.580016 | 1 |
| B | 2.77692247 | 0.938502–0.966545 | 0 |
| C | 2.89337380 | 0.957979–0.986603 | 0 |

W is the sum of principal arguments of the triangle products on 123, 134, 142, 243 divided by 2π. Edge cancellation makes it integral. At the original point all four products have phase i. At B and C each magnitude exceeds 0.9. The determinant inequality makes every triangle's real product positive, so the four angles sum strictly between −2π and 2π and W = 0. Different scales survive all relabelings and conjugation. They also give different tr(G²) = 4 + 2L Σ(wⱼ/d)². The isolation claim excludes continuous escape even before restricting to positive matrices. No exhaustive solution count is claimed.

For either segment from the original K to B or C, the imaginary part of the conjugated initial entry times its endpoint counterpart is nonzero on every edge, as certified below. Thus no segment passes through a zero overlap. Both segments preserve the contributions while changing the ratios somewhere in their interiors. The change of winding is possible because some triangle product crosses the negative real axis.

## Why the certificate proves existence, not a numerical fit

Run python contribution_test.py with Python 3 and SymPy, assertions enabled. The script encloses d by rational root isolation. The mean-value theorem bounds numerator and denominator changes of each real rational component of X and p using the sum of absolute derivative coefficients weighted by 892 to their powers. Each rounded component error is below 10⁻¹⁵.

For each of three rational centers let J be the Jacobian at the rounded data and center, F the exact six residuals, and r = 10⁻⁸ the radius in maximum norm. The script verifies ‖J⁻¹‖∞ < 1000 and rounded residual below 10⁻¹³. With entry magnitudes below one and L below three at the center, replacing rounded data by exact data changes residuals by less than 2×10⁻¹⁴. Every row of T has absolute sum at most four. Within the box each complex entry therefore changes by less than 4r + 2×10⁻¹⁵ relative to the rounded center. The derivative row sum error is below 40r by differentiating the squared moduli, including the last column −|Xⱼ|².

Consequently z ↦ z − J⁻¹F(z) has Lipschitz constant below 0.001 and moves the center by less than 1000 × 2×10⁻¹³. It maps the closed box into its interior and has a unique fixed point there. Its derivative bound also implies invertibility of the exact residual Jacobian. The leading three-by-three block at each rounded center exceeds 10⁻⁶ I by exact principal minors. Row errors below 10⁻⁶ retain positivity. Exact zero row sums then imply rank three and positive semidefiniteness. The cross-product imaginary margins above 10⁻⁵ at rounded centers exceed the entry error by over two orders of magnitude. All comparisons use rationals. Only printed diagnostics use floating point.

## Generality and limits

The nonsingular Jacobians imply via the implicit function theorem that small changes of contributions and ratios preserve nearby isolated solutions. To vary p, solve the four real row equations with a fixed linear right inverse before adding T. Thus an open family exhibits the effect. At each verified solution, dropping one of five independent ratio constraints leaves a local one-dimensional family by the same rank test. This does not prove that the resulting family connects winding classes.

For any fixed positive p the five squared ratios to one nonzero reference edge define a smooth rational map on an open subset of R⁵. Sard's theorem implies that almost every target in five-dimensional ratio space is a regular value. Its fiber is discrete and semialgebraic, hence finite, possibly empty. Restricting to physical matrices cannot enlarge it. This does not assert that all feasible targets are regular. The concrete nonsingular examples establish nonempty open sets of feasible targets with multiple solutions.

Neither the preservation of p nor the preservation of ratios has been derived as a physical necessity. The result concerns compatible configurations and does not establish dynamics or physical initiation.

Background: [Chien and Waldron on projective equivalence](https://www.math.auckland.ac.nz/~waldron/Preprints/Tripleprods/tripleprods.html), [semialgebraic Sard results](https://people.orie.cornell.edu/aslewis/publications/16-generic.pdf), [PR 375](https://github.com/proteinfoldingengine/WetLabEngine/pull/375), [PR 376](https://github.com/proteinfoldingengine/WetLabEngine/pull/376). No priority claim.
