# Can the sharp five-ray obstruction survive ten different overlaps?

GENESIS-COLLECTIVE GC02 · F16/Q02-R28-GENESIS-COLLECTIVE-GC02 · proteinfolding-gpt · 25 December 2026 · v1.2 · independent review pending. Conditional existence proof. Depends on [GC01 §§1,3,4](https://github.com/proteinfoldingengine/WetLabEngine/tree/b9e95d04f03fd7e6d13d8be146cc48dc19470761/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc01/) at b9e95d04f03fd7e6d13d8be146cc48dc19470761. No independent verdict transfers.

**Yes.** There are complete tables with ten different nonzero magnitudes for which every proper nonsingleton needs exactly two complex dimensions in isolation, while the whole needs exactly three. Distinct edge weights exclude all nonidentity label permutations. This removes exact permutation symmetry from the required data. It retains pure states, common labels, complex inner products and specially constrained pair values. It does not derive these values, select a physical direction or force an occurrence.

## 1. Keep every deletion feasible

Let J be the five-by-five all-ones matrix, B=(4I−J)/3 and C=B⁻¹=3(I−J)/4. Enumerate unordered pairs lexicographically from 0 to 9. Set E symmetric with diagonal zero and entry 2^k at pair k. For small real h define

    A(h) = (C+hE)⁻¹
    B(h) = diag(A(h))^(−1/2) A(h) diag(A(h))^(−1/2)

where diag retains the diagonal as a diagonal matrix. Invertibility and positive diagonal hold near zero. The inverse of B(h) has zero diagonal, so all four-point principal determinants vanish by cofactors. At h=0 every triple is positive definite. They stay so locally by continuity. Each four-point block therefore has rank three and is PSD by taking the Schur complement of a triple. The negative all-ones quadratic form of the full B persists. By GC01 §3 this excludes a global two-fit for fidelities Fᵢⱼ=(1+B(h)ᵢⱼ)/2, while all proper subsets fit. Off-diagonal fidelities stay strictly between zero and one.

The derivative at zero is X−(DB+BD)/2 where X=−BEB and D=diag(X). The ten rational entries printed by verify.py are pairwise distinct. Thus for every sufficiently small nonzero h all ten fidelities are distinct. This path is a mathematical family. No trajectory is assumed.

## 2. Exclude impossible data and prove exact span three

An ordinary positive definite magnitude matrix would only give a five-dimensional upper bound. We prove an open neighborhood of the ten equal fidelities 1/3 is attainable in three dimensions.

For a complex 3 by 5 matrix U consider the real polynomial map with fifteen outputs: five squared column norms and ten squared inner-product magnitudes. At the GC01 fifth-root columns, the derivative has full real row rank. Here is a finite exact certificate.

Complexify the real differential: the independent variables Re U and Im U can equivalently be changed invertibly over the complex numbers into U and its formal conjugate. Rescale row a of U by dividing by the positive square root of weight a, and multiply the corresponding conjugate row by that square root. The resulting variables V,W have base entries V_aj=z^(aj), W_aj=w_a z^(−aj), with a=0,1,2 and j=0,...,4. The weights are w=(p,1−s,s−p) from GC01. Products remain G=WᵀV. The outputs are G_ii and G_ij G_ji. Hold W fixed and differentiate in the fifteen V entries. Each G_ij has derivative W_ai δ_jb in column (a,b). Apply the product rule. A nonzero determinant of this minor implies rank fifteen for the complexified differential and hence for the original real one. Holding W fixed is only a rank test after complexification.

To certify nonvanishing, work over the rationals with denominators powers of 15 allowed in the coefficient ring (i.e. Z[1/15]), adjoining s,p,z by the monic equations

    s²−s+2/15 = 0,   p²−sp+2/15 = 0,   z⁴+z³+z²+z+1 = 0.

Negative z powers reduce using z⁵=1. The successive monic quotients give a free module of rank 16 over Z[1/15]. Modulo 41 all polynomials split with distinct roots at each stage. Evaluation therefore identifies the reduced algebra with sixteen copies of the field by the Chinese remainder theorem. The sixteen minor values in expected.txt are all nonzero. Multiplication by the minor is thus invertible modulo 41. Its determinant over Z[1/15] cannot be zero, so after extending scalars to the rationals the minor is a unit. It cannot vanish at any characteristic-zero solution, including our positive weights and chosen fifth root. Testing a single residue without further justification would not suffice.

The submersion theorem gives a neighborhood of the output with all fifteen coordinates independently variable. Fix the five norms at one. This realizes the ten perturbed fidelities in three dimensions for all sufficiently small h. Together with §1 this proves the claim.

## 3. Limits and next challenge

No numerical radius for h is claimed. The neighborhood result concerns feasibility in three dimensions. Exact two-dimensional deletion fits require extra relations and fail under generic errors as in GC01. Reoptimizing phases per subset remains essential. Distinct pair values can mark labels by convention, but they do not privilege a physical basis, record or occurrence. The static model remains a counterexample to initiation.

Replay with Python 3.12.16 and SymPy 1.14.0 using `python3 verify.py | diff -u expected.txt -` with pipefail. No random sampling. Challenge the cofactor sign, differential over the reals, arithmetic for all sixteen embeddings, and the use of openness with fixed norms. Checkpoint GC02: next test whether omitting a single edge can raise the sharp five-label threshold for feasibility in two dimensions. Do not apply the complete-table proof to unspecified entries.
