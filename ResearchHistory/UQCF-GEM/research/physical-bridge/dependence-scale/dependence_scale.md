# An overlap floor need not protect collective geometry

Genesis Pin research note • 18 December 2026 • Candidate proof, independent review pending

## What is preserved?

Let G be the Gram matrix of n normalized complex pure states with arbitrary ambient dimension. Strength here means root mean square overlap magnitude s, with s² = Σ(i≠j) |Gij|² / [n(n−1)]. This diagnostic assigns no physical populations. Smaller overlap means greater pairwise distinguishability. It is not itself loss of global information.

1. Exact pairwise magnitudes fix s by definition. A common deterministic quantum channel on the same inputs also cannot decrease their pairwise fidelities. For pure outputs an isometric dilation maps each input to output times environment, so the input overlap is the output overlap times an environmental overlap of modulus at most one. A channel is an additional assumption. None is used below.
2. For independent rays the path (1−t)I + tG, 0 < t ≤ 1, preserves independence of every subset, all zeros, ratios of nonzero magnitudes and phases of every cycle product. It scales s by t. Even nonzero four-ray winding may persist at arbitrarily small strength while its protection disappears. These matrices need not be related by a deterministic channel.
3. If at least one exact linear dependence must persist, the conclusion changes. Let r be the actual rank. Cauchy–Schwarz on the positive eigenvalues gives tr(G²) ≥ n²/r, so

    s² ≥ (n−r)/(r(n−1)) ≥ 1/(n−1)².

This is the Welch bound applied to occupied rank. No ambient dimension is specified. It is sharp for the normalized regular simplex, whose off-diagonal entries are −1/(n−1). Symmetry is only used to demonstrate attainability. For fixed finite n and preservation of which subsets are independent, dependence is therefore necessary and sufficient for a nonzero lower bound on s. The floor is collective and need not hold edge by edge. There is no n-independent constant. Requiring dependence to persist is extra relational content, not a consequence of positivity. PR 375's full-rank examples do not have it.
4. If relative magnitudes AND all cycle phases are fixed, the off-diagonal pattern is determined up to rephasing and scale. Gauge a spanning forest positive and each remaining edge phase follows from its fundamental cycle. Write G = I + aH where H is a nonzero Hermitian zero-diagonal pattern. Its smallest eigenvalue is negative by zero trace. Positivity allows 0 < a ≤ −1/λmin(H). Dependence forces equality. Thus exact dependence plus this complex pattern fixes the scale. When phases are free this formula instead continuously accommodates phase changes. It never requires imposing a scale externally.

## Four rays with a floor and a route between winding classes

In order 12,13,14,23,24,34 take off-diagonal magnitudes of H proportional to (502,505,508,511,514,517), using these integers directly. Set d = −λmin(H) and G = I + H/d. Use conjugate entries below the diagonal. Define z(t) = (1+it)²/(1+t²).

- Segment A takes t from −1 to 1. Multiply all upper entries by i except edge 24, which is multiplied by z(t).
- Segment B takes t from 1 down to a value t* between 0.4 and 0.5. Multiply every upper entry by z(t).

The matrices join at t=1. The parameter is a mathematical path coordinate. This is a feasibility counterexample, not a physical evolution. All magnitudes change together. No relative strength, edge ordering, zero pattern or subset rank changes. The actual dependence coefficients and cycle phases may change.

For the oriented triples 123, 134, 142, 243 define W as the sum of the principal arguments of Gij Gjk Gki divided by 2π. Where no product is negative real or zero, W is continuous and integer since their product is positive real. Its absolute value survives conjugation and permutations. If all magnitudes exceed 1/2, a negative real product would give a negative triple determinant. At fixed endpoint magnitudes the two classes are therefore disconnected.

Initially all four normalized products are i, so W=1. On B two are z and two its conjugate, so W=0. On A at t=0 the product on 243 is negative real and the phase crosses its cut. The matrices themselves stay continuous. No pair becomes orthogonal.

| Position | d (approximate) | Range of magnitudes | RMS |
|---|---:|---:|---:|
| Start | 891.354 | 0.5632–0.5800 | 0.5716 |
| A, phase cut | 1143.896 | 0.4389–0.4520 | 0.4454 |
| Join | 1230.113 | 0.4081–0.4203 | 0.4142 |
| End | 891.354 | 0.5632–0.5800 | 0.5716 |

Exact polynomial root counts put d at the start in (891,892), on B at 0.4 in (888,889) and at 0.5 in (965,966). Continuity gives t* with precisely the initial d, numerically about 0.40401536. The two endpoints therefore have identical six magnitudes, each above 1/2. The join lies below 1/2. Throughout, s ≥ 1/3 and even the smallest individual magnitude is at least 502/(3×517) by the maximum absolute row sum bound on d.

## Certificate and limits

Run python dependence_scale.py using Python 3 and SymPy with assertions enabled. For both segments, the script clears denominators and computes resultants of the full characteristic polynomial and each principal triple polynomial in the eigenvalue variable. Exact real-root counts certify all eight resultants are nonzero throughout the parameter intervals. Thus no triple shares the least eigenvalue, so every normalized triple Gram matrix is positive definite. The singular four-ray Gram matrix has rank exactly three. This proves the rank claims over the entire path, not just at samples. Decimal numbers are illustrative.

This distinguishes a strength floor from protection of a topological class. It does not show a native law that preserves any dependence, that initiates transformation, or that every dependent family reconnects. A next test is to hold the magnitudes of the unique normalized dependence coefficients fixed while freeing phases.

Related work includes [Welch bounds](https://www.math.auckland.ac.nz/~waldron/Preprints/t-designs/t-designs.pdf), [pure-state transformation criteria](https://arxiv.org/abs/quant-ph/0307227) and [PR 375](https://github.com/proteinfoldingengine/WetLabEngine/pull/375). No priority claim.
