# Exactly how much can a silent record distinguish?

## A family containing the earlier H

For m ≥ 3 let n = m−1 and let e₁,…,eₘ be an orthonormal basis. Define uᵢ to be the normalized sum of the n basis vectors other than eᵢ and Pᵢ its projector. At m = 3 these are exactly the H rays. Write A(x,y) = |x⟩⟨y| + |y⟩⟨x|, and Eᵢ = |eᵢ⟩⟨eᵢ|.

All distinct inner products are (n−1)/n. The purity quadratic form therefore has constant off-diagonal entries strictly smaller than its diagonal, so the unique minimizing weights are uniform. The mixture has diagonal 1/m and each off-diagonal entry (n−1)/(mn). Direct multiplication gives

    (M−pI)uᵢ = (n−1)eᵢ/(m√n),     Fᵢ = A(uᵢ,eᵢ).
    Tr(PⱼFᵢ) = 2(n−1)/(n√n) for i ≠ j.

These are incompatible pure families and all pairs are reciprocal. With [the same notation for records](SPAN.md), the key identity is

    Pᵢ−Pⱼ = (Eⱼ−Eᵢ)/n + (Fⱼ−Fᵢ)/√n.

It follows by expanding the missing terms of the two uniform sums. If bᵢ = bⱼ = 0, then dᵢⱼ ≤ 1/n. This requires silence only at the two endpoints.

## Simultaneous attainment in every proper fragment

For any finite N ≥ 2 the basis correspondence eₖ ↦ eₖ⊗⋯⊗eₖ in N factors extends linearly to an isometry. It copies the basis labels only. An arbitrary superposition becomes a joint superposition. On any nonempty proper subset, discarding even one factor removes every term between distinct labels. A vector with coefficients xₖ thus has a local mixture with weights |xₖ|² on the retained repeated labels.

Each original uᵢ has weights 1/n except for the missing label i. Any pair of such distributions has trace distance 1/n. In contrast, (uᵢ±eᵢ)/√2 have identical weights 1/2 on i and 1/(2n) elsewhere. Thus all bᵢ vanish simultaneously, while every dᵢⱼ = 1/n for distinct labels in every nonempty proper fragment. The full representation retains all global differences. The factors can be correlated and no statistical independence is claimed.

## The sharp curve above the threshold

Fix any pair i,j. Put a = (eⱼ−eᵢ)/√2, s = (eᵢ+eⱼ)/√2, and let t be the normalized sum of the remaining m−2 basis vectors. Set h = √(2(n−1)), K = 1+h² and z = n dᵢⱼ. Expansion gives

    Pᵢ−Pⱼ = [A(a,s) + h A(a,t)]/n,     Fⱼ−Fᵢ = (h/√n) A(a,t).

Choose the spectral sign of R(Pᵢ−Pⱼ) as a norm witness and pull it back by the adjoint of R, giving the Hermitian contraction C. The positivity and unitality of the adjoint preserve the order interval [−I,I]. With x = Re⟨s|C|a⟩ and y = Re⟨t|C|a⟩, we have

    z = x + h y,     x² + y² ≤ 1,     (h/√n)|y| ≤ bᵢ + bⱼ.

The last step uses |Tr C(Fⱼ−Fᵢ)| ≤ 2(bᵢ+bⱼ). The first two give z ≤ √K and, by solving (z−hy)²+y² ≤ 1,

    bᵢ + bⱼ ≥ (h/√n) max{0, (hz−√(K−z²))/K}.

The right side becomes positive exactly above 1/n in label distance. To attain it for 1 ≤ z ≤ √K, take y equal to the smaller root, x = √(1−y²), and C = A(a,xs+yt). Then 0 ≤ y ≤ h/√K. In the binary record of SPAN.md, dᵢⱼ = z/n and bᵢ = bⱼ = hy/(2√n), with all other b zero by exchange symmetry. For 0 ≤ z ≤ 1 use C = z A(a,s). This proves sharpness for each specified pair. It does not assert simultaneous attainment for all pairs above threshold.

For H, if d = dᵢⱼ > 1/2 then

    max(bᵢ,bⱼ) ≥ (2√2 d − √(3−4d²))/6.

At d = 3/4 this is (3√2−√3)/12 ≈ 0.2092. At the full label distance √3/2 the least possible maximum is 1/√6. A single pair's preserved distance still need not provide recovery of the family. This threshold is specific to these rays and contrasts.
