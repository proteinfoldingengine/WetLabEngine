# What order of dependence do the two exclusions require?

F16 · proposed Q01-R27-PHASE-ORDER · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**The feasible set has a four-sign restriction invisible in every proper projection. A positive statistical measure of four-way dependence needs a definition and a condition on which possibilities actually receive weight.** No sampling law is derived.

## Probability-free result

Use the [14-pattern theorem](OVERLAP_PHASE.md) with the six archived R27 overlap magnitudes, a minimally dependent quartet, and nonzero imaginary triangle products. The triangle phase magnitudes are free. This describes alternative geometries, not four experimental outcomes. In face order 012,013,023,123 write the signs a,b,c,d. Reverse two coordinate conventions by writing y = (a,−b,c,−d). The excluded patterns become the two constant strings. This coordinate choice imposes no symmetry.

Every triple projection contains all eight assignments. For any omitted coordinate, if the other three adjusted signs agree, the missing one must oppose them. In the six other contexts either sign extends the triple. Thus there are eight forced completions across four possible omissions, with no probabilities, dynamics or preferred direction.

Any list of separate hard constraints, each inspecting at most three signs, that accepts all 14 patterns must accept all 16. Each such test sees every possible input among the allowed patterns. The restriction is irreducible in this precise sense on the four sign variables. A pooled comparison of pair scores can express it via (Σ yᵢ)² ≤ 4. That comparison uses all four signs. This is no claim about a fundamental four-body interaction, hidden variables or the order of a physical law.

There is also an additive obstruction. The eight odd-product strings and eight even-product strings have identical triple counts. Any sum of functions of at most three signs therefore has equal totals on those two groups. It cannot take its common minimum on exactly the 14 allowed strings, since all eight odd strings are allowed and two even ones are excluded. This is a representation test only. No minimization is assumed in the derivation.

## Sharp tradeoff without a chosen weighting

On each allowed string the forbidden indicator gives

    0 = 8·1_forbidden = 1 + Σᵢ<ⱼ yᵢ yⱼ + y₁ y₂ y₃ y₄.

Consequently for every possible probability law on these alternatives the six raw pair moments and the raw four-sign moment sum to −1. At least one has magnitude ≥ 1/7. The uniform law on 14 strings attains equality in all seven. If all six raw pair moments vanish, the product must be −1 with certainty. Raw moments include bias and are not centered correlations. Neither fair signs nor vanishing pair moments follow from geometry.

There is no mandatory nonzero fourth moment or fourth joint cumulant. As counterexamples put total mass b uniformly on the six balanced strings and 1−b uniformly on the eight odd strings. For 0 < b < 1 all 14 possibilities carry positive mass. Means vanish, each pair moment is −b/3, the product mean is 2b−1, and the joint fourth cumulant is 2b−1−b²/3. The product mean vanishes at b=1/2 and the cumulant at b=3−√6. These example weights do not enter the structural proof.

## Exact test for four-way connected information

Use the [Schneidman et al. definition](https://arxiv.org/abs/physics/0307072) in bits. Compare a law p with the highest entropy among all laws q on the 16 strings having exactly its four triple marginals. Call the entropy difference C₄. Optimization defines a diagnostic, not a physical process.

**C₄ is positive exactly when every odd-product string has positive probability.** Equivalently, every triple must show all eight patterns with positive probability. No values of those probabilities need to be supplied. Full support on the 14 is sufficient and unnecessary.

Proof. Equality of triple marginals forces q−p to reverse sign across every single-coordinate flip. Thus q(y) = p(y)+t·product(y). The two forbidden even cells start at zero, so the feasible interval is

    0 ≤ t ≤ min over odd y of p(y).

When the minimum is zero, p is unique. Otherwise increasing t slightly fills at least two zero cells while taking mass only from positive cells. The entropy gain from newly filled cells is of order −t log t and dominates the finite linear cost. This proves strict positivity. Every odd string has three equal signs, so removing it removes the corresponding triple because its other completion is forbidden. Conversely each triple has one odd completion. This proves the support equivalence.

The distinction between comparison sets matters. If the same exclusion rule is also imposed on q, then t must vanish, and the triple marginals together with the rule determine the entire distribution. The positive gap above measures what the triple data alone miss.

## Limits and controls

* Equal mass on the six balanced strings gives C₄ = 0 although every individual sign varies. With no occupancy condition even a fixed allowed configuration is admissible.
* Uniform mass on the eight odd strings gives C₄ = 1 bit. Its triple marginals equal those of the uniform cube. This upper bound follows because entropy at fixed triple marginals varies by at most one binary conditional entropy.
* No strictly positive universal bit floor exists even with all 14 weights positive. In the b family let b tend to 1. The interval for t shrinks to zero, so entropy continuity forces the gap to zero.
* Every law with all four signs nonconstant fails mutual independence. A product law with both values possible at each coordinate would populate both forbidden strings. This weaker observation does not identify the order of the dependence.

The same-parity property of the two forbidden strings is crucial. If instead one forbidden cell had each parity, both signs of t would be blocked. The projected support and the information diagnostic answer different questions.

## Reproduction

Run python phase_order.py with SymPy and assertions enabled. It imports the [prior construction](overlap_phase.py). The [verifier](phase_order.py) checks all 16 strings, four projections, exact moment and marginal identities, and all 16,383 nonempty subsets of the allowed set. Exactly 64 subsets contain all eight odd strings. This is a count, not a likelihood. The continuous entropy step is analytic. [Replay](PHASE_ORDER_REPLAY.txt) matched twice. No physical selection, measurement or interaction follows.
