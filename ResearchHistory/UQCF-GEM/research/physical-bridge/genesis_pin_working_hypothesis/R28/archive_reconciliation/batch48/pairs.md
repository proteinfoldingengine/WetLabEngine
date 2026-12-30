# Can one device preserve every distinction that separate devices can preserve?

**A deduction during recovery.** Three sectors suffice for a gap. Hold fixed both the channel that results when the label is ignored and the complete probability law of the label. Each of three pairs can retain a perfect phase distinction with a suitable device. Every single device loses more than 1/150 of the trace distance of at least one pair, even if the reader knows which pair to test. The bound certifies separation. The exact simultaneous optimum is open here.

## What the archive already contained

[Row 2159](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/instrument_access_boundary/RESULT.md) fixes a finite pinching channel E(X) = Σᵢ Pᵢ X Pᵢ, with nonzero orthogonal sector projectors summing to the identity. It classifies all completely positive branches summing to E. Their coefficients obey

    Jᵣ(X) = Σᵢⱼ Cᵣ[i,j] Pᵢ X Pⱼ,       Cᵣ ≥ 0,       Σᵣ Cᵣ = I.

Indeed every branch Choi matrix is supported on the span of the vectorized projectors because the sum is positive and supported there. These vectors are independent even for unequal ranks. Pulling back with a left inverse gives the positive coefficient matrices above. Factoring them gives the converse.

The diagonal Tᵣᵢ = Cᵣ[i,i] gives the label probabilities on sector i. A visible fair bit may identify a random phase reversal. Reading that bit and undoing the indicated change restores the input. An unrelated fair bit appended after the same dephasing gives no such recovery. Both examples and the classification are historical.

## Fix the label law as well

Fix all Tᵣᵢ. Choose a unit vector in each of two different sectors i,j and form the plus and minus superpositions with equal weights. Keep the classical label and the output carrier. Their joint trace distance Dᵢⱼ is half the trace norm of the difference. On branch r the two possible nonzero eigenvalues of that difference are ±|Cᵣ[i,j]|. Thus

    Dᵢⱼ = Σᵣ |Cᵣ[i,j]|,         optimal equal-prior accuracy = (1 + Dᵢⱼ)/2.

Either marginal alone gives distance zero. Write bᵣ = √(Tᵣᵢ Tᵣⱼ), B = Σᵣ bᵣ and m = maxᵣ bᵣ. The exact attainable interval for this one pair is

    0 ≤ Dᵢⱼ ≤ min(B, 2(B−m)).

Positivity bounds each entry by bᵣ. The entries sum to zero, so the entry at the largest allowed magnitude cannot contribute more than the sum of the others. Conversely, if m exceeds B−m, take all the smaller entries in one direction and the largest opposite with length B−m. Otherwise segments of lengths bᵣ close to a polygon. To see this, the length obtained by adding one freely oriented segment of length b to a resultant of length s ranges from |s−b| to s+b. Starting at zero gives the full interval [max(0,2m−B),B] by induction and continuity. Set all other off-diagonals to zero. These choices satisfy the two-by-two positivity conditions and give full positive matrices. Scaling the chosen off-diagonals realizes every intermediate distance.

In particular Dᵢⱼ = 1 is possible exactly when the two label columns coincide and their largest entry is at most 1/2. This follows from equality in Cauchy–Schwarz for the two square-root probability vectors. Two labels of probabilities 3/4 and 1/4, independent of the input, permit at most D = 1/2.

## A simultaneous counterexample with no dominant label

Use three sectors and four labels. Each column of T is

    p = (99,67,67,67)/300.

Every label is independent of the preparation. Every probability is strictly below 1/3. The one-pair result gives D = 1 for each pair separately. An explicit closing choice in units of 1/300 is 99, −67, −16 + i√4233, −16 − i√4233. These entries sum to zero and have the required magnitudes. A different device can target each pair. We now allow an arbitrary device, including mixed branches, and prove

    min(D₁₂,D₁₃,D₂₃) < 149/150.

**Step 1. The first label nearly fixes a common direction.** Suppose all three distances were at least 149/150. For each pair the total deficit Σᵣ (pᵣ−|Cᵣ[i,j]|) would be at most ε = 1/150. Every term is nonnegative, so every magnitude is at least pᵣ−ε. Use the same diagonal change of basis on all four matrices to align entries 12 and 13 of C₁ to positive real numbers. Write s = 99/300 and t = 67/300. In a Gram representation of C₁ the three vectors have norm √s and each of the last two is at most √(2ε) from the first. Their mutual distance is at most 2√(2ε), hence Re C₁[2,3] ≥ s−4ε.

Let Hᵣ = Cᵣ/(3pᵣ). These matrices are positive, have unit trace and uniform diagonal, with Σᵣ pᵣHᵣ = I/3. In the orthonormal Fourier basis (1,1,1), (1,ω,ω²), (1,ω²,ω), each divided by √3 and ω = exp(2πi/3), write their diagonals as xᵣ,yᵣ,zᵣ. The preceding real parts imply s x₁ ≥ s−4ε/3. Consequently for r = 2,3,4,

    xᵣ ≤ (1/3−s+4ε/3)/t = 11/201 < 4/67.

**Step 2. Three other labels must share two directions.** Among the last three rows, two have the same larger coordinate of y,z, breaking ties arbitrarily. Its total weighted mass is 1/3. For one of these rows the larger coordinate is therefore at most 1/(6t) = 50/67. In that row y+z ≥ 63/67 and yz ≥ 650/67². The latter minimum follows by pushing one coordinate to 50/67 and the other to 13/67.

**Step 3. The same row cannot have the required purity.** Write h for Hᵣ in the Fourier basis of Step 1. Uniform diagonal in the original basis gives h₁₂ + h₂₃ + h₃₁ = 0, by taking the trace against the cyclic shift in Fourier coordinates. Hence

    |h₂₃|² ≤ 2(|h₁₂|²+|h₃₁|²) ≤ 2x(1−x) ≤ 504/67².

Each two-by-two principal minor is nonnegative. Twice their sum equals 1−Tr(Hᵣ²). The 23 minor alone gives

    Tr(Hᵣ²) ≤ 1−2(650−504)/67² = 1−292/67².

But in the original basis all three off-diagonal magnitudes of Cᵣ are at least t−ε, so

    Tr(Hᵣ²) ≥ 1/3 + (2/3)(65/67)² = 1−176/67².

The contradiction leaves a strict gap. The proof does not assume rank-one branches. With equal priors the worst pair has success strictly below 299/300.

## How much can one device achieve?

A feasible single device has Fourier eigenvalues for its four C matrices given by the following rows divided by 300.

    297   0   0
      0 201   0
      0   0 201
      3  99  99

All column sums are 300, the original diagonals are pᵣ and all three distances equal (99+67+67+32)/300 = 53/60. Thus the simultaneous optimum lies in [53/60,149/150). Four equal labels do permit all three distances to reach one. For example take four phase vectors with entries (1, ±1, ±1), using each sign combination once, and use their outer products divided by four. This control keeps the number of sectors and labels unchanged.

The calculation concerns a fixed instrument with access to the output and its classical label. Per-pair optimization of the final measurement is allowed. The access, label law and application of the instrument are supplied. No mechanism for initiating an event or mathematical priority is claimed.

[Exact checks](pairs.py) · [Results](pairs.json)
