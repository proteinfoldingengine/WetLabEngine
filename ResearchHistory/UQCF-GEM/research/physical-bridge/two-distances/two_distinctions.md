# When distinguishability excludes simultaneous reality

Genesis Pin research note • Follow-up to PR 380 • Candidate proof for independent review

## Result in brief

For the original four pure rays, retaining distinct identities and the full shared linear dependence allows a simultaneous real representation. Preserving all six pairwise trace distances alone also admits a real realization, with an additional independent direction. Combining the inherited dependence shares with just two of the distances excludes every simultaneous real representation. One distance never suffices in this example. The two distances can even decrease. The exclusion is conditional on numerical information carried by the pairs. There is no implication that abstract distinctness forces quantitative preservation.

## Definitions

For normalized pure rays let G be the Gram matrix, mᵢⱼ = |Gᵢⱼ|, and Dᵢⱼ = √(1−mᵢⱼ²) their trace distance. A common real representation means a choice of representatives and common basis in which all vectors have real coordinates. This is not loss of coherence. Use the inherited single dependence Σ vᵢψᵢ = 0 involving every ray, with Σ |vᵢ|² = 1. Put pᵢ = |vᵢ|², qᵢ = vᵢ ψᵢ, Kᵢⱼ = ⟨qᵢ,qⱼ⟩ and uᵢⱼ = √(pᵢpⱼ). K is invariant under independent rephasing with compensating coefficients. It has zero row sums, diagonal p, and is positive definite on the all-ones complement. Its magnitudes are uᵢⱼ mᵢⱼ. K is real exactly for a simultaneously real family, by real Gram factorization in one direction and uniqueness of the dependence up to scale in the other.

Use labels A,B,C,D in increasing order of the unequal shares. They are approximately (0.03042248, 0.22560250, 0.32319251, 0.42078251). The six initial overlap magnitudes in AB, AC, AD, BC, BD, CD order are (502,505,508,511,514,517)/d, with d ≈ 891.35400613 as in PR 380. No phase is fixed in the compatibility tests.

## Two complementary controls

Taking Re K preserves the full dependence because both K and its conjugate are positive definite on the same complement. The resulting states are still pairwise distinct. In fact every triple is independent, as the only dependence uses all four rays. Even distinct classical mixtures of the four projectors remain distinct. To see this, use an invertible coordinate change sending the first three vectors to basis vectors. The fourth has all coordinates nonzero. In any real linear dependence of their projectors, the off-diagonals force the fourth coefficient to vanish and then the others vanish. Congruence by an invertible matrix preserves that independence. This concerns injectivity, not preservation of the distances between mixtures.

Conversely, keeping exactly all six distances while allowing the dependence to disappear, the real positive-entry Gram matrix I + |H|/d is positive definite. Here H has zero diagonal and upper entries i times (502,505,508,511,−514,517), with Hermitian completion, and absolute value is entrywise. The script checks 891I + |H| by exact leading minors, and d > 891. These data therefore admit a real realization occupying four directions.

More generally if all six m lie in [0.53,0.67], any real realization must be independent. A negative triangle product violates the three-by-three determinant inequality since 1−3(0.53)²−2(0.53)³ < 0. With all triangle signs positive, individual sign choices make every edge positive. The resulting real Gram matrix differs from the unit-diagonal matrix with off-diagonals 0.6 by operator norm at most 3×0.07. Its smallest eigenvalue is at least 0.4−0.21 = 0.19. Thus within this range even an unspecified linear dependence excludes a real realization.

## The two-pair certificate at fixed shares

Both initial m_BC and m_BD exceed 0.573. Suppose each remains at least 0.534. In particular this holds if their trace distances remain the same or decrease. The bound is a conservative sufficient margin derived for these shares, not a universal constant. Keeping numerical distances indirectly constrains nonzero overlaps. No separate nonzero condition is applied to the other four pairs.

Write z = K_BC, w = K_BD and u = u_AB. The B row gives |p_B + z + w| ≤ u. Opposite edges satisfy Re Kᵢⱼ − Re Kₖₗ = 1/2 − pᵢ − pⱼ by taking squared norms of qᵢ+qⱼ = −qₖ−qₗ. The exact enclosures in the script give

    u < 0.083,    p_B < 0.22561,
    Re z ≤ u_AD + 1/2 − p_B − p_C < 0.065,
    Re w ≤ u_AC + 1/2 − p_B − p_D < 0,
    min(|z|, |w|) > 0.144,
    |z| + |w| > 0.534 × (0.2700 + 0.3081) > p_B + u.

If K were real, z and w would both have to be negative. The final inequality contradicts the B row. This uses no measurement, channel or physical path.

### Stronger sign conclusion

Suppose Im z and Im w have the same weak sign, including either being zero. Write a = |Im z|, b = |Im w|, h = a+b. Then h ≤ u and the magnitudes of both real parts exceed √(0.144²−0.083²) > 0.117, so both real parts are negative. Their combined loss in projecting to the real axis satisfies

    |z| + |w| − |Re z| − |Re w|
    ≤ (a²+b²)/(0.144+0.117) ≤ h²/(2u).

But |Re z| + |Re w| ≤ p_B + √(u²−h²) ≤ p_B + u − h²/(2u). Addition contradicts the strict sum bound. Therefore the two imaginary parts are nonzero with opposite signs. Their sign is determined only up to conjugation. A continuous family staying in this regime cannot connect K to its conjugate. This rules out the specific odd lifted loop of PR 380. It does not classify every possible loop of the restricted set.

## Why no single exact distance suffices

For real K set K_AB = r and K_AC = s. The four remaining entries in AD, BC, BD, CD order are

    −p_A−r−s,   p_D−1/2−r−s,   1/2−p_B−p_D+s,   1/2−p_C−p_D+r.

Three feasible choices give the following approximate magnitudes.

| (r,s) | AB | AC | AD | BC | BD | CD |
|---|---:|---:|---:|---:|---:|---:|
| (0.043, −0.020) | .519 | .202 | .472 | .379 | .540 | .545 |
| (0.047, 0.031) | .567 | .313 | .958 | .582 | .374 | .534 |
| (−0.050, −0.065) | .604 | .656 | .748 | .133 | .686 | .797 |

The first row falls strictly below every original magnitude. For each edge at least one other row exceeds its original magnitude. Interpolation in K between the relevant real matrices preserves positivity on the complement and the exact dependence. By continuity the chosen edge attains its exact target. This proves minimality for selecting individual pair distances with these fixed shares. The first row also shows that allowing all distances only to increase does not exclude reality.

## Reproduce and review

Run python two_distinctions.py with Python 3 and SymPy, assertions enabled. The largest root d of x⁴−1557699x²+606361230864 reconstructs G = I + H/d. The script encloses the shares from its null projector by rational root isolation. For the controls, each share error is below 10⁻¹⁵. Each entry error and the leading block's operator error are below 10⁻¹³ by the affine formulas and row sums. Exact leading minors with that margin certify positivity. All analytical conclusions are conditional on pure-state Gram geometry. No physical law requiring the selected data to persist is derived.

Background includes [Fernandes et al. on imaginarity witnesses](https://doi.org/10.1103/PhysRevLett.133.190201), [pure-state trace distance](https://qi.rub.de/courses/physics491/notes491.pdf), and [PR 380](https://github.com/proteinfoldingengine/WetLabEngine/pull/380). No independent review or priority claim.
