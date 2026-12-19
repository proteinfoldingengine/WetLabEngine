# Four quantum rays can have disconnected geometries even after conjugation

Genesis Pin research note • 18 December 2026 • Candidate result for independent review

## Result

For **every** choice of six overlap magnitudes in (0.50, 0.56], four pure rays admit at least two disconnected classes, even after simultaneous relabeling and complex conjugation. The six numbers can vary independently. In (0.50, 0.517] each class has a representative with smallest Gram eigenvalue above 0.10. Separation even survives changing the six numbers during a path as long as the triangle inequalities below stay strict. No condition on rank, dimension, phases, population, equalities, dynamics or temporal order enters the feasibility test.

Four is minimal in the fixed pairwise magnitude problem. For three rays rephase two edges positive. The determinant restricts the remaining phase by a lower bound on its cosine, a connected arc or the whole circle when feasible. A zero edge removes the loop. For fewer rays there is no loop. This result strengthens the prior four-ray orientation example. It uses a different invariant from the spectral gap in PR 374.

## A criterion on the relationships

Use a unit-diagonal positive semidefinite complex Gram matrix G. Write m_ij = |G_ij|, the amplitude magnitude, **not its square**. For each triple, let a,b,c denote its three magnitudes. Require positive magnitudes and

    a² + b² + c² + 2abc > 1.                                   (1)

This is automatic for a,b,c > 1/2. The threshold comes from positivity. For B_ijk = G_ij G_jk G_ki the triple determinant is 1 − a² − b² − c² + 2 Re B_ijk. If B_ijk were negative real the determinant would be negative. Thus its principal argument is continuous on the entire allowed family. Equality in (1) could allow a negative product only at a singular triple.

Form the four oriented triples 123, 134, 142, 243. Each edge occurs once in each direction, so their four products multiply to a positive real. Consequently

    W = (arg B_123 + arg B_134 + arg B_142 + arg B_243) / (2π)

is an integer in {−1,0,1}. This is an algebraic use of all four triples. It assumes no spatial embedding, mesh, preferred direction or external ordering. Individual phases cancel. A permutation either preserves or reverses all the orientations, and conjugation reverses all signs. Hence |W| is a continuous invariant on the quotient. A change between 0 and 1 is impossible while (1) holds. This gives at least two components whenever both values are realized. It does not count all components.

## Two realizations with the same magnitudes

In upper-triangle order 12, 13, 14, 23, 24, 34 use the six magnitudes as positive real entries for G0. For G1 multiply them respectively by i, i, i, i, −i, i. Use unit diagonal and conjugate lower triangle. All four products are positive real in G0 and positive imaginary in G1. Thus W is 0 and 1 respectively. These phases only witness existence. Every other phase choice is covered by the preceding exclusion proof.

For a general data set satisfying (1), positivity of both explicit matrices suffices. The accompanying certificate checks positive definiteness of G minus μI by exact leading minors at all 64 corners of each closed box for both matrices. Each matrix is affine in the six independent magnitudes. Any interior matrix is a convex combination of corner matrices, so the strict eigenvalue bounds hold throughout.

| Closed box used for positivity | Certified μ for both witnesses |
|---|---:|
| [0.50, 0.56] | 0.017 |
| [0.50, 0.517] | 0.100 |

Use (1) separately for separation. The all-0.50 corner is outside the strict condition. No symmetry is required. A second example in the script uses 0.421, 0.542, 0.545, 0.548, 0.551, 0.480 and also passes (1).

For 0.502, 0.505, 0.508, 0.511, 0.514, 0.517, the approximate spectra in ascending order are

| Absolute W | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| 0 | 0.482349 | 0.489177 | 0.499935 | 2.528539 |
| 1 | 0.108646 | 0.126394 | 1.873606 | 1.891354 |

The endpoints differ spectrally. This proof certifies separation by |W|. It does not exclude a common spectral value for other realizations. The Gram lower bound applies to both witnesses and all their principal submatrices. It is not imposed on intervening configurations.

## Sharp limit on conditioning for this mechanism

If |W| = 1, some face has absolute argument at least π/2. Its real product is nonpositive. Set S = a² + b² + c². From (1) and abc ≤ (S/3)^(3/2) we have S > 3/4. Let μ be the smallest eigenvalue of G. Subtract μI from the face matrix. Its determinant must be nonnegative, so for x = 1 − μ > 0,

    0 ≤ x³ − Sx + 2 Re B ≤ x(x² − S).

It follows that μ < 1 − √3/2 ≈ 0.133975. The supremum is sharp. For equal magnitudes r tending down to 1/2 from above, G1 = I + rH where H² = 3I and tr H = 0. Its minimum eigenvalue tends to that bound. Unequal perturbations can approach it too. The example therefore eliminates arbitrarily close dependence as a requirement. It does not give arbitrarily well-conditioned configurations. The word “near” needs a numerical criterion.

## Why scale-free information alone cannot do this

Take any finite number of rays with a fixed pattern of pairwise magnitudes up to positive overall scaling. For any two admissible G and F contract their off-diagonal entries via (1−t)I + tG and likewise for F. For positive t this preserves ratios and zero patterns. Choose a common small magnitude scale at which every row's off-diagonal absolute sum is below one. All phases are then allowed by strict diagonal dominance. Interpolate edge phases continuously there, then undo the other contraction. This connects the endpoints, including after quotienting. When only order or ties are specified, interpolate the small magnitudes linearly as well. Strict order and ties persist. More generally one can shrink, align phases and interpolate any two small arrays with a common zero pattern. No path requires an imposed rank cap or a physical time variable.

This obstruction covers unrestricted magnitudes, fixed ratios or ordering alone. It does not cover all conceivable qualitative restrictions. In particular, the separation above needs absolute relational information. It neither generates the input relationships nor explains physical initiation.

## Verification and prior art

Run python four_ray_winding.py with Python 3 and SymPy, assertions enabled. The logical arguments are analytic. The program checks the finite matrix inequalities, phase patterns, and examples. No independent review or novelty determination is claimed. Related work includes [quantum relational invariants](https://arxiv.org/abs/2109.10006) and [oriented triangle sums of Bargmann phases](https://arxiv.org/abs/2610.03104). The question here concerns disconnected sets of compatible finite Gram matrices with freely varying phases.
