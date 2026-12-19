# Five rays force a gap that survives complex conjugation

Genesis Pin research note • 18 December 2026 • Candidate theorem, independent review pending

## Claim

There exist ten distinct nonzero pairwise overlap magnitudes for five normalized pure states such that the space of compatible configurations remains disconnected after identifying individual phase choices, unitary and antiunitary transformations, and simultaneous relabelings. In fact, the third largest eigenvalue of the 5 by 5 Gram matrix avoids the entire closed interval [0.53, 0.95], with both sides attained. The exclusion holds for all feasible changes of up to 0.0000001 in each magnitude. The two-sided examples use the exact central data.

This is an existence result conditional on pairwise input. No population distribution, phase, rank limit, symmetry, interaction or time is imposed. Standard complex pure-state geometry is assumed. The Gram spectrum is a diagnostic. Its nonzero entries coincide with the nonzero eigenvalues of the sum of the five ray projectors by the singular value decomposition. No ensemble weights or measurement are required.

## Central data and witnesses

Write G_XY = ⟨X|Y⟩ in order A,B,C,D,E. Set c = 0.599999. For signs j,k independently ±1, use the following upper triangle, its conjugate transpose below, and unit diagonal.

| Edge | Complex witness entry |
|---|---:|
| AB | 0.00000001 |
| AC | 0.8 |
| AD | 0.4 |
| AE | 0.46 |
| BC | c |
| BD | 0.50 j i |
| BE | 0.56 k i |
| CD | 0.32 + 0.50 c j i |
| CE | 0.368 + 0.56 c k i |
| DE | 0.02 |

Here i is the imaginary unit. **Only the absolute values in this table are constraints.** The phases exhibit feasibility. The script verifies identical magnitudes and positive leading principal minors exactly, so the witnesses are positive definite. Their third eigenvalues lie in (0.980008, 0.980009) for j=k and (0.496585, 0.496586) otherwise. Conjugation flips both signs together.

## Uniform proof for arbitrary phases

Take any realization in any complex Hilbert space satisfying the magnitude tolerances. Rephase on the tree AC, BC, AD, AE to make these entries positive. This gauge is possible since all four edges are nonzero. Write t = 10⁻⁷. Direct expansion gives

    ‖C − 0.8A − 0.6B‖²
    ≤ 2 − 1.6(0.8−t) − 1.2(c−t) + 0.96(10⁻⁸+t) < 0.002².

Thus the near-dependence is forced by pairwise data. For X = D,E respectively take (p,r) = (0.4,0.5), (0.46,0.56). Write G_BX = |G_BX| z with |z|=1. Set L² = (0.8p)² + (0.6r)². Cauchy–Schwarz and the triangle inequality imply

    |G_CX − (0.8p + 0.6r z)| < 0.002 + 1.4t.
    ||G_CX| − L| ≤ t + (0.6−c)r.

Consequently the modulus of the parenthesized sum differs from L by less than δ = 0.002002. Square the modulus and use L < 0.5 to get

    |Re z| < δ(1+δ)/(2 × 0.8p × 0.6r) < 0.012.

Choose the sign of Im z. The distance of z to that signed imaginary unit is less than 0.013 by the unit circle identity. These derived signs are j,k. Their agreement is unchanged by conjugation.

## Convert agreement into a spectral gap

Form reference matrices R by replacing AB and DE by zero and c by 0.6 throughout the table with those signs. These are comparison matrices only. For the gauged G the entrywise error bounds are

| Entries | Strict bound | Reason |
|---|---:|---|
| AB, AC, BC, AD, AE | 0.000002 | Input tolerances |
| BD, BE | 0.008 | t + 0.013r |
| CD, CE | 0.007 | 0.002 + 0.8t + 0.6 × 0.008 |
| DE | 0.021 | Magnitude only |

Sum the squared bounds twice for both triangles. The Frobenius norm is below 0.04. The operator norm is no larger. Exact real-root counts of the reference characteristic polynomials place the third eigenvalue in (0.99,1) for equal signs and (0.48,0.49) for opposite signs. Weyl’s Hermitian perturbation bound therefore gives

    j = k    implies λ₃(G) > 0.95
    j ≠ k    implies λ₃(G) < 0.53.

The ordered eigenvalue is continuous and invariant under conjugation, rephasing and permutations. Its two nonempty separated ranges prove disconnection even on the quotient. No assertion of exactly two components follows. This covers global orientation reversal realized by antiunitary conjugation, not arbitrary independent changes of individual relations.

## Limits and controls

The data encode a nearly orthogonal pair and a third ray nearly in their span. This is a strong restriction, even though every witness has full rank. The proof places no upper limit on unused ambient directions. If all magnitudes are released, linear interpolation of Gram matrices preserves positivity and the unit diagonal, so the separation disappears. Interpolation is a mathematical path with no assumed physical dynamics. Five rays suffice. Minimality, generic prevalence and the physical origin of the data remain open. This does not derive TP-0006's population condition or its specific model.

## Reproduction and context

Run python five_ray_gap.py with Python 3 and SymPy, assertions enabled. The certificate uses rational arithmetic and exact polynomial root counts. Decimal spectra are diagnostic only. Prior work on [quantum relational invariants](https://arxiv.org/abs/2109.10006) and [imaginarity witnesses](https://arxiv.org/abs/2403.15066) motivates the question. See also [Weyl's inequality](https://epubs.siam.org/doi/10.1137/1.9780898719079). No novelty claim is made.
