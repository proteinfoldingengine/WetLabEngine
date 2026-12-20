# Can a closed phase network become arbitrarily weak?

F16 · proposed Q01-R27-CYCLE-STRENGTH · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematical result. Author replay, independent scientific review pending.

**The R27 overlap data and dependence force a positive phase floor on a whole directed cycle.** At least one cycle has all its intersection triangle strengths greater than 23/311040. The strongest original triangle also has a sharp minimum absolute phase of 0.0042013398446254 radians. The cycle bound is conservative. Neither bound follows from closure in isolation.

## What has a physical scale?

Use the [closed network](CLOSED_PHASE.md) on four minimally dependent rays. In calculation units n = 72 their Gram magnitudes W have diagonal n and first row off-diagonal b = 62, a = √4770, c = √3490, repeated on opposite edges. All conclusions use phases or unit ray projectors. These fixed overlap magnitudes are inherited data. Individual phase strengths, signs, cycle membership and weights remain free.

If Σ vᵢ = 0 with vᵢ proportional to the original ray i, then Jᵢⱼ = Im⟨vᵢ,vⱼ⟩ is balanced. Rescaling every v by λ multiplies J by |λ|², leaving the rays and signs intact. No absolute lower bound on raw J is possible. Even as abstract balance equations, positive circulations can be scaled down indefinitely.

For a quantity determined directly by the states take Pᵢ to be the unit ray projector and Lᵢⱼ the projector onto the intersection of the ij and opposite pair planes. Define

    Bᵢⱼ = |Im tr(Pᵢ Pⱼ Lᵢⱼ)|.

This dimensionless triangle product uses no coefficient convention. Its signed version has the sign of Jᵢⱼ by the [triangle identity](COMPLETION_OVERLAP.md). This is one explicit measure of strength. No unique measure or implementation is inferred.

## 1. Recheck of the original four rays

The [18 December phase bound](PHASE_FLOOR.md) already established the sharp peak angle. The derivation below uses the mean cosine and also gives a total real-part deficit. The whole-cycle estimate in section 2 is the focus of this investigation.

Let φ be the four principal arguments of tr(Pᵢ Pⱼ Pₖ), oriented as 012, 031, 023, 132. Put P = abc, A = 8nP, m = b²c² and

    C* = (b²+c²−(n−a)²)/(2bc) = 0.9999911743847368…

Then the average C of the four cosines satisfies C ≤ C*. This gives the following simultaneous sharp bounds.

* The largest absolute angle is at least arccos C* ≈ 0.00420134 radians.
* The largest absolute imaginary part of the four unit projector products is at least P√(1−C*²)/n³ ≈ 0.00284743.
* The sum over the four faces of the product modulus minus its real part is at least 4P(1−C*)/n³ ≈ 0.0000239261.

Proof. Every three-ray principal determinant is n³−n(a²+b²+c²)+2P cos φᵢ ≥ 0. Hence each |φᵢ| < 0.18 and the sum is exactly zero by edge cancellation. Write X,Y,Z as half the sums of the first angle with each of the other three. Then C = cos X cos Y cos Z. Expanding the four-ray determinant gives

    0 = det W − A(1−C) + 4[a²c² sin²X + b²c² sin²Y + a²b² sin²Z].

The sum of the three squared sines is at least 1−C² by expanding the product of squared cosines, or by the union bound identity for three numbers in [0,1]. Thus

    det W − A(1−C) + 4m(1−C²) ≤ 0.

The left side is strictly increasing on [0,1] since A > 8m. Its root there is C*. The angle and imaginary-part bounds follow from at least one cosine no larger than the average and the small-angle range.

Attainment. Relabel so edges 01,23 have magnitude a and 02,13 have b. Use the [four-edge construction](CLOSED_PHASE.md) with h=n−a, x=(−h−(b²−c²)/h)/2, y=−h−x, t=√(b²−x²), p=x+it, q=y−it. The upper triangle in edge order 01,02,03,12,13,23 is (−a,p,q,q,p,−a). The pair-sum block has eigenvalues 0,2h and the difference block has positive diagonal and determinant 5240. The all-ones kernel gives minimal dependence. Every face cosine is (t²−xy)/(bc)=C*. Equality requires the two higher-weight squared sines to vanish, so all four absolute angles agree at the minimum. No physical optimization principle is assumed.

## 2. A certified floor on the actual network

Write w = vᵢ+vⱼ and S = Σ ‖vᵢ‖²/n. The quantity M = max |Jᵢⱼ|/S does not change with any common rescaling. We prove M > 1/5 in the n=72 calculation units. The triangle identity gives exactly

    Bᵢⱼ = (n²−Wᵢⱼ²) |Jᵢⱼ| / (n² ‖w‖²).

Indeed the two factors ‖vᵢ‖²‖vⱼ‖² from unit projectors cancel the same factors from the two-ray determinant. As w is also minus the sum of the opposite two vectors, ‖w‖² ≤ nS by applying the two-term norm inequality to both sums and averaging. Therefore

    Bᵢⱼ ≥ 414 |Jᵢⱼ|/(n³ S).

The [previous cycle theorem](CLOSED_PHASE.md) decomposes the positive edges into at most three directed simple cycles, each of length at least three. A largest edge belongs to cycles with total coefficient MS. At least one of those cycles has coefficient ≥ MS/3. All its edges are at least that strong in |J|. Summing over all edges counts each cycle at least three times. Consequently

    max Bᵢⱼ > 23/103680
    Σᵢ<ⱼ Bᵢⱼ > 23/34560
    some complete directed cycle has every Bᵢⱼ > 23/311040.

No predetermined edge enjoys this guarantee. Each opposite pair can vanish in one of the previous constructions. No claim is made that these three rational bounds are optimal.

### Certificate for M > 1/5

Divide v by √S for this proof only, which cancels out of the stated quantities. Write the resulting vectors as rᵢ times rays of squared norm n, with rᵢ positive and Σ rᵢ² = 1. Suppose M ≤ 1/5. Choose a largest coefficient as star center, so it is at least 1/2. Flip individual ray signs and compensate with signed coefficients sᵢ = ±rᵢ to make the star overlaps have nonnegative real parts. Call this Gram matrix H. Then Hs = 0 and |sᵢsⱼ Im Hᵢⱼ| ≤ M.

Let I contain coefficients of size ≥ 1/20. On I every star edge has absolute angle < 0.14 because its sine is at most (1/5)/(59·(1/2)·(1/20)). Every other edge within I has absolute angle < 0.46 by the original triangle bound. Thus Re Hᵢⱼ > 0.89 Wᵢⱼ there and

    |sᵢsⱼ| (Wᵢⱼ − Re Hᵢⱼ) ≤ M tan(0.46/2) < 0.24 M.

All proper principal submatrices of W have least eigenvalue > 2 by the three-by-three minors of W−2I and equivalence of triples. If I were proper, its signed sum of rays would be minus the omitted sum, with squared norm at most n(3/20)². Comparing with W then gives

    2(1−3/400) < s_Iᵀ W_II s_I ≤ n(3/20)² + 6(0.24)M ≤ 1.908,

a contradiction. Thus every index is in I.

Put E = sᵀWs. The preceding estimate gives E < 12(0.24)/5 = 0.576. The smallest W eigenvalue is n−b−a+c > 0.011 on f=(1,−1,−1,1)/2. The other three exceed 5.85. After a common sign choice write s = √(1−d²) f + u with u perpendicular to f and ‖u‖ = d. Then d² ≤ E/5.85 and each |uᵢ| ≤ √3 d/2. Thus d < 0.315, the signs match f, and all rᵢ > 1/5.

For rᵢ ≥ r the squared imaginary part identity improves each weighted error to

    |sᵢsⱼ| (Wᵢⱼ−Re Hᵢⱼ) ≤ M²/(59 r² · 1.89).

Using r = 1/5 on all six pairs gives d < 0.137 and all rᵢ > 0.37 by the same projection estimate. Only two pairs have sᵢsⱼ positive. The other four contribute nonpositively to E = sᵀ(W−Re H)s. Thus

    E ≤ 4(1/5)²/(59 · 0.37² · 1.89) = 160000/15265719 < 0.011.

This contradicts the least eigenvalue. All decimal inequalities in this proof are checked as rationals, using elementary sine and cosine bounds.

## Control with the overlap magnitudes released

The same block construction with a = 62, x = −69, y = 59 and 0 < t ≤ 3 keeps the diagonal 72 and the all-ones kernel. The difference block determinant is 1572−4t² ≥ 1536. The four nonzero J entries have absolute value t and form the same directed four-cycle for every positive t. Every pair-sum squared norm is one of 20, 6, 262. Thus all B tend to zero as t tends to zero. The two changing squared overlap levels are 4761+t² and 3481+t². They recover the archive at t = 3. This family proves that closure plus unit state normalization alone is insufficient.

## Scope and replay

These results describe fixed quantum geometry. They supply no energy scale, probability of observation, interaction or time. The four-ray extrema and intersection network bounds concern different triangle families. Only the former are certified sharp.

Run python cycle_strength.py with SymPy and assertions enabled. [Verifier](cycle_strength.py) · [replay](CYCLE_STRENGTH_REPLAY.txt). The verifier checks the Laurent determinant, algebraic root and attainment identities, spectral gaps and numerical inequalities. The logical steps are analytical. The prior cycle verifier also reproduced its recorded output.
