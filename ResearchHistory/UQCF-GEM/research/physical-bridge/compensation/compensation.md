# When positivity forces compensation

F16 / Q02–Q03 · 19 December 2026 Phoenix · Analytical deduction and exact controls · Independent review pending

## Static answer

Continue [PR 415](https://github.com/proteinfoldingengine/WetLabEngine/pull/415) at ab0fbd06f4ac5e850aa09d82a8afb824d7b5197e. Quantum positivity restricts admissible configurations. It cannot make an already admissible family inconsistent with itself. The unchanged family satisfies every original inequality, including those from unlisted directions. There is a conditional compensation requirement when comparing admissible configurations. No time parameter, channel, conserved scalar, or physical occurrence enters its proof.

## General inequality

Let ρ₁,…,ρₙ be a finite family with a perfect state-exclusion certificate. This means there exist positive matrices Eᵢ summing to I such that Eᵢρᵢ=0. See [Bandyopadhyay et al.](https://doi.org/10.1103/PhysRevA.89.022336) for state exclusion. The certificate is a mathematical witness and no measurement is required. Here the Eᵢ can be chosen so every normalized Eᵢ has a profile outside the original mixture hull. Their existence is a feature of this family, not universal.

For any candidate densities σᵢ in the same space define the signed pair contrast

    gᵢⱼ(σ) = Tr[(Eⱼ−Eᵢ)(σᵢ−σⱼ)].

This is a comparison against the same fixed tests on both families. It is not a distance. Expanding the sum gives

    Σᵢ<ⱼ gᵢⱼ(σ) = n − n Σᵢ Tr(Eᵢσᵢ) ≤ n.

Every original contrast is nonnegative and the original total is n. The gain in any one contrast must therefore be matched or exceeded by aggregate losses elsewhere. In fact total losses minus total gains equal n times the candidate exclusion error for these tests, using the unweighted sum convention. This is an inequality, without a conservation postulate. It holds for every original certificate. Which pairs gain may depend on the certificate. No recipient or allocation of the losses was chosen. If just one original operator difference grows proportionally with unchanged orientation and has positive original contrast, that pair gains.

## Orientation bound independent of the coordinate frame

Let Dᵢⱼ = ρᵢ−ρⱼ for distinct states. Compare with D'ᵢⱼ = U(σᵢ−σⱼ)U† for any one common unitary U. Set sᵢⱼ = ‖D'ᵢⱼ‖₁/‖Dᵢⱼ‖₁. Suppose all trace distances increase by at least a fraction δ>0. Decompose

    D'ᵢⱼ = sᵢⱼ Dᵢⱼ + Rᵢⱼ.

The first terms alone would give total contrast at least (1+δ)n. Since the actual total is at most n and ‖Eⱼ−Eᵢ‖∞ ≤ 1, trace duality yields

    Σᵢ<ⱼ ‖Rᵢⱼ‖₁ ≥ nδ.
    maxᵢ<ⱼ ‖Rᵢⱼ‖₁ ≥ 2δ/(n−1).

Equivalently, since ‖D'ᵢⱼ‖₁≤2, some pair's two trace-norm-normalized difference operators are separated in trace norm by at least δ/(n−1). The normalization is a diagnostic of direction. The bound holds even after the best common unitary alignment. This is not a bound on physical space or on any particular receiver. No growth premise follows from positivity.

## Exact six-label control

Use the PR 415 projectors onto the normalized columns (1,a,b) with a=1,i,(3+4i)/5 and b=±i. Include all six in the certificate. Let X and Y be the two Pauli matrices in the first two coordinates. For a=1 and i take T=9I/20 ∓ (X−Y)/4 respectively. For the last phase use T=I/10. Stack I₂ over −(1,a)†/conjugate(b) to form L and use E=LTL†/2. The replay verifies positivity, annihilation and the identity sum. In the two PR 414 profile coordinates the normalized tests have x+y≤0. All original labels have x+y≥2/3. The tests are thus outside the original hull.

Compare with normalized columns (1,a',21b/20), where the new phases are (399−40i)/401, (−40+399i)/401 and (3+4i)/5. This family was selected to test feasibility, without claiming it is selected by the original data. Exact rational squared overlaps show all 15 pure-state trace distances increase. The same 18 directional patterns remain possible. The range of increases is approximately 0.10689% to 13.87231%. The pair 5–6 difference grows by the exact factor 1260/1241 without turning. Its contrast therefore grows. For the displayed certificate five contrasts increase and ten decrease. The total changes from 6 to 2969808/497641 ≈ 5.967772.

This does not contradict PR 415. An expansion preserving the directions of every difference is excluded. Lengths can all grow together only with a change of relative operator geometry. Moreover no single deterministic quantum channel acting on the original states alone can implement this particular comparison, by [trace-distance contractivity, Proposition 63](https://arxiv.org/pdf/0810.3536#page=106). The two configurations are static alternatives. A physical occurrence or external interaction has not been inferred.

## Replay

Run python compensation.py with Python 3 and SymPy, assertions enabled. The adjacent text contains rounded output after exact checks. Run python compensation_plot.py with NumPy and Matplotlib using that output to reproduce the chart. General bounds above are analytical. No priority claim is made.
