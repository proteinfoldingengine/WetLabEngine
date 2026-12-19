# When does one nonzero contribution require others?

F16 / Q02–Q03 · INTRINSIC-PARTICIPATION · GPT · 19 December 2026 Phoenix · conditional theorem and exact computation · independent review pending

## Finding

A nonzero contribution alone does not require company. An existing dependence can require it without specifying a partner. In the original unread quartet any active alternative requires at least one other. Any pair can be the entire active set. The sharp relative cost depends on geometry. No dynamical response or conserved transfer is inferred.

Throughout, p_i(v)=v†ρ_i v is the directional weight of a normalized density ρ_i on a common nonzero vector v. A unit v gives a probability. Comparisons are homogeneous. The states are alternatives, not assumed simultaneously prepared, and these weights need not sum to one. There is no measurement or occurrence in the claim.

## A test independent of population size and ambient dimension

For a family of positive densities let S_J be the closed linear span of the ranges of all states in J. Then

    p_i(v)>0 implies some p_j(v)>0 with j in J, for every v
    if and only if ran ρ_i is contained in S_J.

All weights in J vanish precisely on the orthogonal complement of S_J. This proves both directions. Take J to be all other alternatives to test compulsory participation. This is related to the support criterion in [Feng, Duan and Ying](https://opus.lib.uts.edu.au/bitstream/10453/8306/1/2009005159.pdf). No state discrimination procedure is assumed.

For a finite family a proposed nonempty active set L is feasible exactly when each i in L adds a direction to the span of its silent complement. Necessity follows above. For sufficiency choose v orthogonal to that complement. Each desired active state rules out only a proper linear subspace of choices. A finite union of proper subspaces over the complex numbers cannot exhaust the space. This gives the minimum participant count from the family itself. Merely nonorthogonal states need not require company. Two independent nonorthogonal pure states each have an exclusive direction.

In finite dimensions, if the inclusion holds with a finite J, there is even a positive bound on the sum of the other contributions relative to p_i. Its optimum is the largest c with Σ_{j in J}ρ_j ≥ cρ_i. This follows from testing the inequality on all vectors. Nothing requires the same c across different families.

## Exact reduction for arbitrary settings in the inherited writer

Extend [PR 391](https://github.com/proteinfoldingengine/WetLabEngine/pull/391) at 88a52034c4296f201e2a7f808ad4a19a5a07f251 from its four settings to any collection of settings (a,b) with |a|=|b|=1 under the same unread preparation. This is an explicit model assumption. For row r=(1,a,b),

    G(r)=U+aV+bW,    ρ(r)=G(r) M G(r)† / 5832.

M is the positive definite fourth-moment matrix in PR 391. The script checks the affine identity and a diagonal trace Gram matrix (5184,243,405), establishing trace one throughout. The following reduction describes the whole family up to overall directional scale.

    p(r) = r H r†,   where H can be any positive semidefinite 3×3 matrix.

Indeed the three rows v†U, v†V, v†W have a Gram matrix in the M inner product with factor 1/5832. Conversely concatenate [U V W]. Its kernel has dimension 43. Split a row basis of the transposed kernel into three column blocks of width 36, then stack them. The resulting rank is 33. Its three-dimensional null space supplies a common space of rows h that annihilate each original kernel block. Any triple of such rows belongs to the row space of [U V W]. It can therefore be written as (v†U,v†V,v†W) for one v. A positive definite inner product on three dimensions realizes any three-vector Gram matrix. This establishes sufficiency. Unit normalization of v changes only the common scale.

Consequently a target requires participation from J precisely when its row r lies in the complex linear span of the rows indexed by J. If it lies outside, a scalar affine function vanishes on J but not at the target. Its squared magnitude is realized by the reduction. This also proves the exact attainable counts below.

For a finite collection of n distinct settings, silence with at least one active contributor lies on a complex affine line, a point, or the empty set. Thus for any target the fewest active contributors including it is n minus the largest number of settings on a complex affine line avoiding that target. A line attaining that number gives a witness by its affine equation. For n≥3 with no three collinear the minimum is n−2. No such population or genericity is assumed for the general test.

## Sharp strength and count results

If r_i=Σ c_j r_j, the triangle inequality gives √p_i ≤ Σ |c_j|√p_j. For the inherited quartet (1,+i),(1,−i),(i,+i),(i,−i), the unique representation in terms of the other three has coefficients of modulus one. With k active partners,

    Σ_{j≠i} p_j ≥ p_i/k,     max_{j≠i} p_j ≥ p_i/k².

These inequalities follow by Cauchy–Schwarz and bounding by the largest term. Both are sharp simultaneously for every k=1,2,3. Assign the k corresponding scalar amplitudes equal magnitude and aligned after the coefficient signs, with zero on the others. The three rows are independent so a scalar affine function interpolates these values. The reduction realizes it.

| Active partners | Minimum sum relative to target | Minimum largest partner relative to target |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 1/2 | 1/4 |
| 3 | 1/3 | 1/9 |

For one partner its weight actually equals the target by applying the inequality in reverse. No sole partner is privileged. All six pairs, all four triples and the full quartet occur. No singleton occurs. The script checks all 15 nonempty sets a second way from the 81-dimensional density supports.

## Controls

* Six distinct settings (a,a²) on the unit circle give a Vandermonde matrix on any triple. At least four must participate in every nonzero profile. All 15 choices of exactly four occur. This is a constructed comparison.
* For 0<e<1 take (1,1),(i,1),(−1,(1+ie)/(1−ie)),(−i,−1). No three are collinear, as certified by the four minors. The affine profile |1−b|² has just the third and fourth contributions nonzero. Their ratio is e²/(1+e²), arbitrarily close to zero. At e=0 the first three points become collinear and the fourth can participate alone. Thus even a fixed number of alternatives with the same participation patterns for all positive e need not have a common positive strength floor.
* The four-state bound concerns co-participation along one direction. No participant loses anything by the theorem. Nothing here shows why a nonzero contribution comes into existence.

## Verification and next test

Run python participation.py with Python 3 and SymPy, assertions enabled. No random sampling. The script verifies the amplitude certificate, full-density activity tests, sharp three-partner witness, six-point patterns and the variable-strength control. The general theorem and interpolation proof are analytical. Independent review should check the kernel transpose convention and scale qualification.

## What follows for overlapping dependencies

No particular other distinct setting can be forced by a single positive target alone in this writer, however many other settings overlap. Apply the span criterion with J consisting of the proposed partner alone. Two distinct rows with first entry one cannot be proportional. But once a set of silent alternatives is specified, the same test applies to J consisting of those alternatives plus the proposed partner. If the target belongs to this span and lies outside the span of the silent alternatives alone, that partner becomes compulsory under the silence condition.

For any fixed finite setting family with target row in the span of the others, the sharp minimum of the sum of all other weights divided by the target weight is 1/‖c‖², where c is the minimum Euclidean norm coefficient column representing the target as a linear combination of the others. Cauchy–Schwarz gives the bound. If R stacks the other rows, Rᵀc=r_iᵀ and c is orthogonal to ker Rᵀ. Thus the conjugate of c lies in ran R and is interpolated by a scalar affine function. Those scalar amplitudes attain the bound. This uses no independently chosen strength parameters.

Next test how much of this criterion survives if only the observed collective dependence is retained and the affine preparation is removed. In particular distinguish static co-participation from any claim of causal propagation.
