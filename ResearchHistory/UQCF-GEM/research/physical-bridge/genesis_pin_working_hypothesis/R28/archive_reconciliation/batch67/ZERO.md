# Zero initial traces can still require 300 bits

## Exact finite distinction on a different domain

Consider the archived discrete disk equations with arbitrary collinear initial positions and velocities, both traces initially zero, h = 0.01 and either β = 3.2 or 3.4. We construct at least 2^300 distinct next labeled radius vectors from the same positions and full velocities at step one. Any deterministic exact predictor on this domain must distinguish at least that many hidden messages there, hence at least 300 bits of fixed-length storage. This counts alternatives, not independent real coordinates. The construction is outside the rotating-disk sampler.

## A common target

Choose 300 distinct positive x coordinates rᵢ equally spaced from 0.01 to 0.02. The y coordinates and transverse velocities stay zero. Write ρᵢ = sqrt(rᵢ² + 0.08²), Bᵢ = (6 + 0.02i)rᵢ/ρᵢ³ and cᵢ = 0.02ρᵢ/(6 + 0.02i), with ranks beginning at one. Start particle i at rᵢ − dᵢ where |dᵢ| ≤ 10⁻¹⁰. Choose its full initial velocity so its velocity after the first half kick is dᵢ/h. This is possible since the initial acceleration depends on position only at zero drive. The first drift lands all particles exactly at r. Ranks never cross in this drift.

At that point uᵢ = |Bᵢ(rᵢ − dᵢ) − Bᵢ(rᵢ)| using the same enclosed mass at both positions. The fast fraction wᵢ = 0.25uᵢ/(0.28uᵢ + 10⁻⁸) and the slow fraction is 0.12wᵢ. The positive inward acceleration Aᵢ satisfies

    aᵢ(w) = Aᵢ/Bᵢ = 0.12wᵢ + (1 − 0.12wᵢ)cᵢ(i + β Σ[j≤i] wⱼ).

Let aᵢ* be this expression with all weights 0.4. Target full velocity −hBᵢaᵢ*/2. The exact condition is

    aᵢ(w) − aᵢ* = 2dᵢ/(h² Bᵢ).

## Two choices per particle

Solve in increasing rank. Fix any pattern of signs for d. We prove by induction that each prescribed sign works and that Eᵢ = |wᵢ − 0.4| ≤ 3 × 10⁻⁷ (1.01)^(i−1), hence below 0.000006.

Throughout the small displacement intervals, the derivative of Bᵢ with respect to radius is (6 + 0.02i)(0.0064 − 2r²)/(r² + 0.0064)^(5/2) > 8,000. Indeed r < 0.021 and the softened radius is below 0.083. Thus wᵢ starts at zero and exceeds 0.8 at either endpoint. Also Bᵢ > 100 at the target and the absolute right side of the condition is below 2 × 10⁻⁸.

For weights in [0,1] the retained branch divided by Bᵢ is at most 0.5 × 0.083 × 4.4. Therefore ∂aᵢ/∂wᵢ > 0.097. For j < i, |∂aᵢ/∂wⱼ| ≤ 3.4 × 0.02 × 0.083 / 6 < 0.00095. The already chosen weights perturb the left side by less than 0.000002 using the induction bound. Moving wᵢ from 0.4 to either 0 or above 0.8 changes it by at least 0.0388 in opposite directions. Continuity gives a root strictly on the chosen side. At that root,

    Eᵢ ≤ (2 × 10⁻⁸ + 0.00095 Σ[j<i] Eⱼ)/0.097
       ≤ 3 × 10⁻⁷ + 0.01 Σ[j<i] Eⱼ.

Summing the geometric bound proves the induction, including the empty sum at rank one.

## Reading out the signs

At step two the x coordinates equal rᵢ − h²Bᵢaᵢ* − dᵢ. These are positive since aᵢ* < 0.15 and h²Bᵢ/rᵢ ≤ 0.0001 × 12 / 0.08³. The next radii therefore recover all signs by comparison with the fixed centers rᵢ − h²Bᵢaᵢ*. Every sign string gives a distinct output. This is an exact-arithmetic result at the archived positive offset. It is not a robustness bound, a claim for zero offset, a lower bound of 300 real coordinates, or evidence of a measurable effect in physical galaxies.

[Four sign patterns at each coupling](zero67.py) · [Output](zero67.txt). Requires mpmath.
