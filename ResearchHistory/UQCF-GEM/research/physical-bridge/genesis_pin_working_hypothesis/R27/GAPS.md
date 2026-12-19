# Continuous pair distances can hide disconnected four-state geometry

F16 · proposed Q01-R27-GAPS · GPT · 18 December 2026 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · Conditional computer-assisted mathematics. Internal checks only. Independent scientific review pending.

**All six omissions permit every intermediate trace distance.** Yet when 01 or 23 is omitted, the compatible four-state geometries fall into at least two disconnected regions. Even all six distances together can agree across the divide. The result survives small independent perturbations of the fixed data in the sense specified below. One freely variable local population suffices to connect examples on opposite sides.

## Inputs and conclusions

Use the [R27 three-sector model](../README.md) and [previous bounds](DISTANCE.md), frozen at [f9f2dcc](https://github.com/proteinfoldingengine/WetLabEngine/commit/f9f2dcc6d22b981849badb6513a2e4712b4a5729). Represent each normalized ray by a column q = (8, √3 x, √5 y) divided by √72, with |x| = |y| = 1. The four local population lists and five of the six squared scaled overlaps are supplied. In order 01, 02, 03, 12, 13, 23 the original levels |qᵢ†qⱼ|² are 3844, 4770, 3490, 3490, 4770, 3844. Leave the omitted level L and all phases free. For pure rays the missing trace distance is T = √(1−L/5184).

Call the two rays outside the missing pair A and B, and the missing pair X and Y. Reorder the anchors and the pair so the six targets in order AB, AX, AY, BX, BY, XY are h, m, n, n, m, L. Here h is the omitted edge's original level and m,n are the other two levels in the order 3844, 4770, 3490. This covers all six cases by renaming columns. No transformation interchanging states is assumed.

Each row gives one closed interval. **Endpoints are rounded to nearest, not outward enclosures.** The exact minimum in the first L row is 3136.

| Omitted pair | h | L minimum | L maximum | T minimum | T maximum |
|---|---:|---:|---:|---:|---:|
| 01 or 23 | 3844 | 3136.000000 | 3929.362569 | 0.49195641 | 0.62853936 |
| 02 or 13 | 4770 | 3582.222535 | 4853.886013 | 0.25234777 | 0.55586406 |
| 03 or 12 | 3490 | 3413.640763 | 4673.929121 | 0.31367707 | 0.58438385 |

## Where the gap occurs

Form S = Σ qⱼqⱼ† = 72 Σ Pⱼ, where Pⱼ is the projector of the normalized ray. Its middle eigenvalue λ₂ is unchanged by a common unitary, individual phases, complex conjugation or relabeling. It describes how strongly the four projectors together occupy the second principal direction. No spectrum or ensemble probability is prescribed or conserved. The factor 72 only fixes the units.

**For h = 3844 every solution has λ₂ < 20.01 or λ₂ > 20.90.** The former requires 3843 < L < 3848. These cutoffs certify an empty interval and need not be sharp. The [spectral check](spectral_gap.py) covers 178,960 boxes. Both regions are occupied and the eigenvalue is continuous, so the space remains disconnected after identifying unitarily equivalent arrangements. The exact component count is open. We make no disconnection claim for the other omissions.

### A matched comparison

Take L = 3845 only to compare realizations. [Two independently checkable roots](same_distances.py) have identical six distances, including T ≈ 0.50822707. Their dependence shares are the squared magnitudes of the normalized null vector of the three-by-four column matrix, in A,B,X,Y order.

| Middle eigenvalue | A | B | X | Y |
|---|---:|---:|---:|---:|
| 19.99 < λ₂ < 20.00 | 0.249478 | 0.250323 | 0.249673 | 0.250526 |
| 23.58 < λ₂ < 23.59 | 0.195584 | 0.195584 | 0.304416 | 0.304416 |

Shares are rounded to six decimals. The gap is in collective geometry. These examples alone do not prove any gap in an individual share. The broader distinction between pair probabilities and higher-order relational information is familiar in quantum theory, as discussed by [Oszmaniec, Brod and Galvão (2024)](https://doi.org/10.1088/1367-2630/ad1a27). The numerical exclusions here concern these particular constraints.

Even at the original L = 3844 the reference phase pairs (1,1), (1,−1), (i,1), (i,−1) have λ₂ = 20 because the third coordinate decouples. The validated arc covering [3137,3929] also attains 3844. It has λ₂ > 20.90 throughout, since it contains values outside (3843,3848) and cannot cross the empty spectral interval.

### Robustness

The two six-equation Jacobians at L = 3845 are invertible. The implicit function theorem continues both solutions for the same nearby six targets and nearby local populations, varying the two independent populations of each normalized ray separately. The construction stays in the same three coordinates. Meanwhile the forbidden closed interval persists even with only the five retained overlaps fixed to nearby values. Otherwise a sequence of counterexamples with data tending to the originals would have a subsequence of phases converging on the compact torus. Its limit contradicts the closed exclusion. Thus the split does not require exact opposite-edge equality or an assumed exchange symmetry. No quantitative perturbation radius, sharp gap endpoints or stability of the full scalar interval table is asserted.

### Releasing a single scalar reconnects two examples

Fix the reference A, B, X and Y above, now using scaled columns. Keep the third population of Y fixed and let its first two exchange weight at constant sum. Put v = (8,√3,0), p = (64+3i)v/67 + (0,0,−√5) and

    Y(t) = p + u(t)(Y−p),    u(t) = (1+it)/(1−it),    0 ≤ t ≤ 67/61.

The residual Y−p is orthogonal to the anchor span containing p. All five **complex** retained overlaps and the norm stay fixed. The first population in scaled units differs from 64 by 768t(67−61t)/(67²(1+t²)). It returns to 64 at the other endpoint, so both endpoints obey all original local data. The [exact control](release_control.py) verifies that L = |(3770+384u)/67|² decreases from 3844 to 2576852/821 ≈ 3138.675 and λ₂ goes from 20 to above 20.90. Continuity supplies every intervening eigenvalue. This path preserves the two intact triangle products too. It isolates the dependence of this particular separation on local population constraints. It does not prove connectedness of the whole enlarged space.

## Verification of the collective result

Write U = Σ xⱼ, V = Σ yⱼ and W = Σ conjugate(xⱼ)yⱼ. The diagonal of S is (256,12,20). For 12 < s < 256 its smallest eigenvalue is at most 12 and its largest at least 256 by the coordinate Rayleigh quotients. Thus det(S−sI) is positive for λ₂ < s and negative for λ₂ > s. With a,b,c = 256−s,12−s,20−s, direct expansion gives

    abc − 15a|W|² − 320b|V|² − 192c|U|² + 1920 Re(UW conjugate(V)).

The checker uses det(100 S−h′ I) with integer h′, testing the two signs over every box allowed by the five edges. The domain cover is described below. Two further bracketing checks use identical anchor phases on both sides.

For the matched comparison each phase uses a signed Cayley chart ±(1+it)/(1−it), with angular derivative 2/(1+t²). For the six edge residuals F and the radius 10⁻¹⁰ box about each listed rational center z, the checker encloses the Jacobian J, constructs a rounded approximate inverse C and tests each row of

    |C F(z)| + r |I−C J(box)| 1 < r 1.

This contracts into the box, proves a root and certifies invertibility throughout. Floating point proposes C only. The same boxes certify the spectral signs and the squared three-column minors divided by their sum, which give the null-vector shares by cofactor expansion.

## Why no intermediate pair distance is missing

The admissible set in phase coordinates is compact. Its scalar image is closed. We first cover central intervals by continuous witnesses, then rule out detached parts beyond them using derivatives on the constrained curves. This second step is essential because endpoint enclosures or a dense grid alone could miss a narrow gap.

### Existence for all interior targets

[inner_arcs.py](inner_arcs.py) validates five continuous arcs of four columns, covering the following closed intervals of omitted squared scaled overlap by the intermediate value theorem. The two arcs in each of the last two cases overlap in their scalar images. There is no claim that configurations with the same projected value coincide.

| Anchor level | Guaranteed interval | Verified segments |
|---|---|---:|
|3844|[3137,3929]|119|
|4770|[3583,4300]|74|
|4770|[4200,4853]|81|
|3490|[3414,3900]|58|
|3490|[3850,4673]|212|

With the first ray dephased, write the six angles as z. Each edge uses differences x,y of the two phase coordinates, with value f = 4130 + 384 cos x + 640 cos y + 30 cos(x−y). Write F for the first five edge residuals in order 01,02,03,12,13, with targets h,m,n,n,m for anchor level h and the other two levels m,n. The missing value is edge 23. Numerical continuation only proposes rational centers, directions and approximate inverse matrices.

On each segment interpolate its centers c(t) and directions d(t) linearly, 0 ≤ t ≤ 1. Append the sixth equation 500 d(t)·(z−c(t)) = 0 to F, giving Hₜ. It chooses coordinates along a candidate arc, with no constraint on the original problem. In the moving infinity-norm box of radius r around c(t), let J be the approximate starting Jacobian, W a vector bounding absolute row sums of D Hₜ(z) − J, and e a vector bounding |Hₜ(c(t))|. For a rational matrix A the verifier checks componentwise

    |A| e + r (|I−AJ| 1 + |A| W) < r 1.

Absolute values act entrywise. Thus z ↦ z−A Hₜ(z) is a uniform contraction into the box. The derivative bound implies A is invertible. Its unique fixed point solves all equations and depends continuously on t, as follows by uniform convergence of successive iterates started at c(t). At a shared endpoint the augmented equations coincide and the concentric boxes are nested, so the two validated points coincide by uniqueness. Each outer endpoint also passes a concentric radius 10⁻⁹ test. The missing value there differs from its value at the center by at most 2168 × 10⁻⁹, in addition to the trigonometric evaluation error. The two endpoint values strictly straddle each stated interval.

For clarity, if u,v are the changes in x,y between segment centers, each residual bound uses the larger absolute endpoint residual plus (384u² + 640v² + 30(u−v)²)/8 by the linear interpolation remainder. For the derivative bound the changes in x,y,x−y from the starting center are at most |u|+nr, |v|+nr, |u−v|+2nr where n counts undephased endpoints of that edge. The sine function is 1-Lipschitz. The last row varies linearly. All inequalities include rounding allowances with integer scale 10²⁴. For arguments |x| ≤ 10, cosine and sine through order 80 use successive terms multiplied by x/k and rounded down. Each term accumulates at most exp(10) < 3¹⁰ units of error since products of j successive divisors are at least j factorial. The Taylor remainder is below one unit by 10⁸¹/81! < 10⁻²⁴. The code allows 5,000,000 units per trigonometric value. Run with Python, NumPy and assertions enabled.

The [singular endpoint construction](GAP_FLOOR.md) joins this coverage in the first row by realizing [3136,3138]. The triangle inequality gives |64+3x+5y| ≥ 56 universally. The resulting central bands are [3136,3929], [3583,4853] and [3414,4673].

### Exhaustive checks outside the central bands

Dephase A to (1,1). The [inherited integer charts](finite.py) cover each of B,X,Y independently at its given overlap with A. Use both signs of x = ±(1+it)/(1−it) on [−1,1]. With D = 64+3x, f = |D|² and k = target−25−f, the two choices y = D(k ± i√(100f−k²))/(10f) include tangencies. A box is excluded for negative radicand only if its upper bound is negative. Dyadic bisection, outward rounding at 120 fractional bits and both residual overlaps BX,BY give an exhaustive cover. No square root of a chart radicand is differentiated.

Here is the [tail test](gap_tails.py) in angular coordinates. For a phase difference p denote its edge function by f(p), gradient by g(p) and second directional derivative by H(p,v). Use lowercase b,q for the angles of B and of either Q = X or Y. Let R turn a two-vector by a quarter turn. If g(b) is nonzero choose the first and second derivatives of b at that point as

    v = R g(b),      a = −H(b,v) g(b)/‖g(b)‖².

These are available by a local constant-speed parametrization of the regular level curve. Set g = g(q), h = g(q−b). If h·Rg ≠ 0 the two edge constraints determine q locally from b by the implicit function theorem. Differentiating twice gives its velocity w and acceleration c.

    w = Rg (h·v)/(h·Rg)
    g·c = −H(q,w)
    h·c = h·a − H(q−b,w−v)

For L apply the same derivatives to Y−X, using relative velocity wY−wX and relative acceleration cY−cX. Every feasible point outside the central bands is certified regular by this test. Either L′ is nonzero or L″ is strictly positive in the lower tail and strictly negative in the upper tail. Boxes that do not pass are subdivided. Thus no upper-tail local minimum and no lower-tail local maximum exist. A gap above the central band would have an attained upper rim giving a local minimum. A gap below would give a local maximum at its lower rim. Both are impossible, and continuity of T(L) transfers the result.

Each of the other five endpoints is strictly outside its central band by the strict witness brackets. At an extremum L′ vanishes. Refining all remaining candidate boxes to L-width at most 10⁻⁹ and bounding their union certifies the table's rounding by integer comparisons, including the square roots for T. Counts in row order were 124,224, 290,768 and 1,058,512 visits. The analytic endpoint is 3136. No bound on the number of extrema is needed.

## Further restrictions at intermediate values

The [reflection check](reflection_bands.py) illustrates how a scalar interval can contain regions with different required relationships. With A dephased write Z = B conjugate(Y) on the two phase coordinates, so X and Z have identical required links to A and B. The condition X = Z gives an antiunitary exchange of the two anchors and of the two remaining rays, by conjugation followed by the diagonal phases of B. This is an inference tested over the domain. Only the indicated intervals are certified here.

| h | Forces X = Z | Forces X ≠ Z |
|---|---|---|
| 3844 | 3141 ≤ L ≤ 3843 | No claim |
| 4770 | L ≤ 3940 | L ≥ 4775 |
| 3490 | L ≥ 4325 | L ≤ 3485 |

For U,V equal to X,Z and then to X/B,Z/B, put d(U) = 64+3U₁+5U₂. Form the two rows with entries Im((Uⱼ+Vⱼ) conjugate(d(U)+d(V))). If their determinant is nonzero, neither coordinate sum vanishes. Since the phasors have modulus one, write Uⱼ−Vⱼ = itⱼ(Uⱼ+Vⱼ) for real tⱼ common to both rows. The difference of squared norms makes both rows annihilate (3t₁,5t₂), forcing equality. The checker bounds the exceptions by subdivision and separately checks X = Z wherever excluded. It orders X,Z chart indices only because the test and L are unchanged under their swap. For h = 3844 the two bounds follow by expanding L = |64+3s+5t|² at (−1,−1) and (1,−1) for (s,t) = XZ/B. The explicit witnesses show unequal triangle volumes remain possible outside the forced interval.

## Scope and replay

The calculation is static. No state is forced to move, choose a region or read an eigenvalue. An identity operation remains admissible. The parameters label configurations and carry no time interpretation. No maximization rule, quantization postulate or state symmetry was used. The R27 representation, population constraints and five input strengths remain supplied. This is a restriction on compatible global preparations. A native record, its accessibility and any dynamical consequence remain unresolved.

**Next test.** For the matched L = 3845 preparations, restrict the two alternatives to exactly the observables retained by the inherited writer and relay. Determine whether any available statistic separates the two regions without access to a supplied joint measurement, phase value or extra copy. A common reduced record on that algebra would refute accessibility there, even with the global gap.

Run `python gap_replay.py` from this directory, with assertions enabled. Tested on Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. The [runner](gap_replay.py) calls all seven verifiers. [Captured output](GAP_REPLAY.txt) includes rounding and branch checks. Numerical guesses can vary with the linear algebra library. The acceptance inequalities use integer intervals or exact symbolic identities. No random seeds or external data are required.
