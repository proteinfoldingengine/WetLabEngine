# Seven powers can miss every farthest shift

**Addendum to the Batch 51 challenge.** On the supplied 7 × 7 grid, the [eight-power bound](locality.md) is sharp over the reals. Even a positive semidefinite contraction fixing both constant currents can have zero corner coefficients in powers one through seven and a strictly positive corner coefficient in power eight. The kernel must allow negative weights. The sharp nonnegative-kernel bound remains six.

## A moment construction

For a frequency orbit ij with 0 ≤ i ≤ j ≤ 3, let its weight be the sum of its characters evaluated at displacement (3,3). This is 49 times its projector coefficient there. Use the following **ordered** blocks of orbits, assigning one multiplier xᵢ per block. Index the blocks from 0 to 8.

| Block | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Orbit labels | 33 | 03 | 22 | 23 | 13 | 01 | 11 and 02 | 12 | 00 |
| Sign of weight | + | − | + | − | + | − | + | − | + |
| Sign of cumulative sum | + | − | + | − | + | − | + | − | 0 |

Write wᵢ for the sum of the weights in block i. The final sum is zero by character orthogonality at a nonzero displacement. For n ≥ 0 the corner coefficient of Tⁿ is exactly

`(1/49) ∑ᵢ wᵢ xᵢⁿ.`

Each orbit counts once. In particular 00 contributes 1, the constant Fourier term of a scalar translation kernel, even though the constant cycle space is two dimensional. Every orbit occurs on that space of currents, so the kernel is unique. Reflections give the same coefficient at all four farthest shifts.

### Exact signs

Put cⱼ = 2 cos(2πj/7) for j = 1,2,3 and use d₁ = c₃, d₂ = c₁, d₃ = c₂. The orbit weights for 0j, jj and ij with 0 < i < j are 2dⱼ, dⱼ² and 2dᵢdⱼ respectively. The three roots of x³ + x² − 2x − 1 lie in (1.24,1.25), (−0.45,−0.44), (−1.81,−1.80) in decreasing order. Evaluate at each endpoint to verify the three sign changes. Substituting these intervals with rational arithmetic gives the displayed signs. [Certificate](sharp.py) · [Intervals and initial moments](sharp.json).

### Existence of the nine multipliers

We prove there are real values 0 = x₀ < x₁ < ⋯ < x₈ = 1 with all moments of orders 0 through 7 zero.

Start with weights uᵢ = (−1)ⁱ binom(8,i) and xᵢ = i/8. The eighth finite difference of any polynomial of degree below eight vanishes, giving the required moments. Every proper prefix ending at i has sum (−1)ⁱ binom(7,i).

Interpolate the weights linearly as aᵢ(t) = (1−t)uᵢ + twᵢ for 0 ≤ t ≤ 1. The total remains zero. Every weight and every nonempty proper prefix sum stays strictly of its original sign. Fix the two endpoints of the node interval throughout.

- **Open.** The seven equations ∑ aᵢ(t)xᵢⁿ = 0 for n = 1,…,7 have Jacobian entries n aⱼ(t) xⱼ^(n−1) in the seven interior nodes. At any strictly ordered solution this is an invertible Vandermonde matrix with nonzero row and column factors. The implicit function theorem gives a solution for nearby parameters.
- **Closed.** For any convergent sequence of admissible parameters, compactness gives a subsequence of ordered nodes converging in [0,1]⁷. The limit still solves the equations. If nodes collide, there are at most eight distinct nodes. Combine weights at equal nodes. The vanishing moments from order zero through seven force every combined weight to vanish by the Vandermonde determinant. At the left endpoint the combined weight is a nonempty proper prefix, because the right endpoint remains 1. This is impossible.

The admissible parameter set contains zero and is relatively open and closed in the connected interval. It contains 1. No numerical solution of the node equations is required.

### First occurrence

Use these multipliers on the [real invariant sectors](algebra.md). The resulting rule is a nonscalar positive semidefinite contraction, with multiplier 1 at zero frequency. It respects all the required symmetries. For the monic polynomial P(x) = ∏_{i=0}^7 (x−xᵢ), all terms below degree eight contribute zero to its weighted sum. Hence

`49 k_{T⁸}(3,3) = ∑ᵢ wᵢ xᵢ⁸ = w₈ P(1) = ∏_{i=0}^7 (1−xᵢ) > 0.`

This proves exact first occurrence at eight. It gives no positive universal strength. Replacing T by (1−ε)I + εT for 0 < ε < 1 keeps the first seven corner coefficients zero and multiplies the eighth by ε⁸. The modified rule is positive definite. The construction does not establish sharpness for rational operators, an observable response on a prescribed current, or the occurrence of a second application.

**Independent challenge.** Please try to break the frequency grouping, rational sign intervals, open and closed argument, endpoint normalization, or eighth moment. Distinguish exact existence from numerical evidence and kernel signs from spectral positivity.
