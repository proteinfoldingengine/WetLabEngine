# How far must a repeated rule reach?

We work on the **full space of zero-boundary edge currents** on an odd periodic square grid of side L = 2m+1, L ≥ 3. T is real linear and respects translations and signed square symmetries. Each such T has a [unique scalar translation kernel](algebra.md). Write T = ∑ k(x) τₓ, where τₓ shifts the entire current by x. Its support radius is the largest wrapped Manhattan distance of a shift with nonzero coefficient. The maximum is 2m. All four corners have the same coefficient. The zero kernel omits every corner.

## One application

Symmetry ties together shifts with the same unordered pair of absolute coordinates. The dimension at radius r is the number of pairs 0 ≤ i ≤ j ≤ m with i+j ≤ r. Every scalar kernel is detected on the cycle space since every frequency occurs. For L = 7, the dimensions for radii zero through six are **1, 2, 4, 6, 8, 9, 10**.

Let A sum the four unit translations. Every polynomial of degree ≤ r in A has radius ≤ r. Each power up to 2m adds an independent direction since it reaches a new shell via a shortest walk. For L ≥ 5, write S for the four straight shifts of length two and D for the four diagonal shifts by one in each coordinate, summed separately. Then

**A² = 4I + S + 2D.**

There is only one shortest path to each straight destination but two to each diagonal. The radius-two space spans I, A, S, D. A quadratic cannot give S because its two outer coefficients are locked in the ratio 1 to 2. On side seven the unique polynomial for S reduced modulo the minimal polynomial has leading coefficient −25/1274 in degree nine. The [rational walk matrix](locality.py) reproduces all eight degree-nine orbit kernels from v15.35. This degree concerns representation by the particular operator A. One can implement S directly as four shifts.

## Repeating a signed rule on a prime grid

The [corner lemma and projector proof](persistence.md) show that if L is prime, a nonscalar T reaches the maximum in at least one power between 1 and r−1, where r counts distinct multipliers. We can improve the size-only bound using the signs of the orbit contributions.

For each frequency orbit O let w(O) be its projector coefficient at (m,m). Up to the positive factor |O|/L² it is

`cos(2πmi/L) cos(2πmj/L) = (−1)^(i+j) cos(πi/L) cos(πj/L).`

The orbit average gives this product because signs of the coordinates are independent and exchange does not affect the product. Both cosines on the right are positive. Thus exactly b = floor((m+1)²/4) orbits have negative weight, one for each pair of opposite parity. These signs refer to the projector at the corner, irrespective of the signs of the kernel. Let λ(O) be the real multiplier of T on O.

Suppose the corner coefficient of Tⁿ vanishes through n = 2b. The n = 0 moment also vanishes since the identity has no corner shift. Thus ∑ w(O) P(λ(O)) = 0 for every polynomial P of degree at most 2b. Choose

`P(x) = ∏_{w(O)<0} (x−λ(O))².`

All negative terms disappear. Every remaining term is nonnegative and must vanish, so each positive-weight orbit has the same multiplier as some negative-weight orbit. Consequently r ≤ b. If T were nonscalar, the projector proof would now require a nonzero corner by r−1, a contradiction.

**Bound.** Some power through min(r−1, 2b) reaches a corner for every nonscalar rule on an odd prime grid. On side seven this gives **at most eight applications**. The [subsequent construction](sharp.md) shows that eight is optimal for signed kernels over the reals.

## Nonnegative coefficients on side seven

A nonscalar nonnegative kernel includes at least one complete nonzero shift orbit with positive coefficients. Paths within that orbit cannot be cancelled by other positive paths. The first corner occurrence for each orbit alone is as follows.

| Shift type | (0,1) | (0,2) | (0,3) | (1,1) | (1,2) | (1,3) | (2,2) | (2,3) | (3,3) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First power | 6 | 4 | 2 | 3 | 2 | 2 | 2 | 3 | 1 |

These are direct integer convolution counts. Thus **six is sharp for nonnegative kernels**. The normalized nearest-neighbor average A/4 attains it. At power six its coefficient there is 20/4⁶. Positivity of the eigenvalues alone would not justify this path argument.

## Every odd composite size admits an exception

Let k be a proper divisor of L with 1 < k < L. Average translations over the subgroup H of displacements whose two coordinates are multiples of k. The kernel is constant on H and zero elsewhere. The subgroup is invariant under the square symmetries. Every element of H is a sum of two elements of H in exactly |H| ordered ways, so the average is idempotent. It is nonscalar since its unique kernel includes nonzero displacements. Each coordinate reaches at most (L−k)/2 and the support radius is exactly L−k < L−1. All positive powers omit the corners.

Together with the prime proof this gives an **if and only if for odd side lengths**. Every nonscalar rule in the stated class eventually includes a farthest shift exactly when the side length is prime. A composite example can still have substantial range. The condition is exact omission of the farthest shifts, not a size-independent bound on range.

## Limits and reproduction

A nonzero shift coefficient need not change any particular state. For example, A/4 fixes every constant current. No minimum signal strength follows either. For 0 < ε ≤ 1 the normalized rule (1−ε)I + εA/4 has sixth-power corner coefficient 20(ε/4)⁶, which tends to zero. This is a statement about algebraic composition on a supplied grid. No physical repeated operation, timing or interaction is inferred.

Run `python -B locality.py` with SymPy installed and compare against [locality.json](locality.json). The exact tests cover odd sizes 5 through 21. The arguments above establish the general statements.
