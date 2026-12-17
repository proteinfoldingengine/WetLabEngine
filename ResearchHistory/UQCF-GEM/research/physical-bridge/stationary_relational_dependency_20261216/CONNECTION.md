# What can require a connection across a missing link?

UQCF-GEM · December 16, 2026 · Exploratory mathematical result, pending independent scientific review

[Revision 26, decisive test](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9108c2cc33abbe2e89a2192ae70d948b1f80a6e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md#the-decisive-test-of-the-working-hypothesis) · [Parent derivation, section 5](https://github.com/proteinfoldingengine/WetLabEngine/blob/79775876474edc23d0f5b505d8b1193bae9156cb/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/OVERLAP_RECURSION.md#5-can-the-rule-work-beyond-three-levels)

**With only the original within-group constraints, two independent groups are possible.** The same mean occupation of one also admits states with strong correlations across the gap. The distinction is whether the total can fluctuate. Requiring exactly one occupied site forces every cross-group pair to be correlated. A mixture without exchange coherence still suffices. The requirement on the total is an extra assumption in this test.

## 1. The control with no new input

Suppose each group has an allowed quantum state and every restriction concerns only one group at a time. In the ordinary tensor product, the product of those two states preserves both sets of restrictions. This argument applies even if we know the entire density of each group. Global preservation of distinguishability by itself does not exclude this example. The identity preserves all inner products and leaves the product unchanged. No elapsed time, communication, measurement or implementation of a gate is needed.

This argument assumes the two factors and their ordinary joint state space. A theory that restricts the joint space must explain the restriction. For the tests below, a necessary connection means that **no compatible joint state is a product across the cut**. We separately test whether the specific coherence used in the earlier transitivity proof is forced. Neither criterion demonstrates a physical interaction.

## 2. Reduction to two groups

Keep the binary sites, positive single-site occupations $n_i$ summing to one, diagonal singles and equalities within each of two connected groups L and R. Let their occupation sums be $a$ and $b=1-a$. Within a group G of weight $g$, the normalized lowering vectors of the parent proof coincide. Their equality excludes double occupation in that group and fixes the single-excitation amplitudes in proportion to $\sqrt{n_i}$. Its support lies in

$$
|0_G\rangle,\qquad |1_G\rangle=\sum_{i\in G}\sqrt{n_i/g}\,|1_i\rangle .
$$

Here the first vector is the vacuum and the second is a normalized superposition of the possible single occupations. The individual diagonals exclude coherence between those two group vectors in the group marginal, since its off-diagonal entry would give a nonzero off-diagonal entry at each occupied site. Thus each group density is $\operatorname{diag}(1-g,g)$. This reduction uses occupied subspaces of the original sites.

Write $\delta$ for the probability that both groups are occupied and $z=\rho_{10,01}$ for their exchange coherence. In order $00,01,10,11$, every admissible diagonal and exchange entry obey

$$
\operatorname{diag}\rho=(\delta,b-\delta,a-\delta,\delta),\qquad
0\le\delta\le\min(a,b),\qquad |z|^2\le(a-\delta)(b-\delta).
$$

The diagonal follows from the two marginals, and the bound follows from the central two-by-two minor. Every such pair of values occurs by taking only that off-diagonal entry and its adjoint. Other coherences need not vanish in the general case.

## 3. A sharp test for compulsory correlation

Let $N$ count occupied sites and $v$ denote its variance. The mean is one for every completion. The empty and doubly occupied sectors each have probability $\delta$, so $v=2\delta$. For any site $i$ in L and $j$ in R, let $X_i,X_j$ denote their occupation indicators. Within the doubly occupied sector, the joint probability is $n_i n_j/(ab)$. The occupation observables have no matrix elements between distinct group-number sectors. Consequently

$$
\operatorname{Cov}(X_i,X_j)=n_i n_j\left(\frac{v}{2ab}-1\right).
$$

For a prescribed feasible variance as the only extra constraint, **every cross pair has nonzero covariance if and only if $v\ne 2ab$**. At $v=2ab$ the product of the group states is allowed. Other states at this variance can have exchange coherence, so the variance alone cannot certify independence.

The trace distance to the product of the fixed group states has the sharp lower bound

$$
D(\rho,\rho_L\otimes\rho_R)\ge 2|\delta-ab|=|v-2ab|.
$$

Keeping just the four diagonal probabilities gives this bound by total variation. The diagonal joint state attains it. No physical dephasing step is assumed.

## 4. Correlation, coherence and phase give different answers

**Exact total.** If exactly one site must be occupied, $\delta=0$. Positivity eliminates the 00 and 11 rows and columns. The state with weights $a,b$ on $10,01$ and $z=0$ is a separable mixture across the groups, even though all cross covariances are negative. It retains the internal coherence of each occupied group. For any permitted $z$, the cross-site exchange entry divided by $\sqrt{n_i n_j}$ equals $z/\sqrt{ab}$. The original aligned equality on even one cross pair requires $z=+\sqrt{ab}$ in the chosen convention.

**Purity as an added condition.** In the exact-total sector the purity equals $a^2+b^2+2|z|^2$. Partial transpose has eigenvalues $a,b,|z|,-|z|$. Any nonzero $z$ therefore implies entanglement across the cut, since transposing one factor of a separable mixture preserves positivity. Purity one fixes the magnitude and leaves the relative phase open. Opposite signs give identical local data.

**Without an exact total.** If $a\ne b$, a pure joint state with the specified marginals pairs eigenvectors of matching eigenvalue in its Schmidt decomposition. Their nondegenerate weights force a superposition of 10 and 01 with magnitudes $\sqrt a,\sqrt b$. At $a=b=1/2$, the pure state $(|00\rangle+|11\rangle)/\sqrt2$ also works, with $z=0$. Thus one cannot use the unequal-weight argument at degeneracy. Global purity is a separate premise from preservation of distinguishability.

## 5. The actual cut in the 33-site control

Use the parent's $n_i=i^2/12529$, with sites 1 through 16 on the left. Then $a=8/67$, $b=59/67$ and $2ab=944/4489$, approximately 0.21029. The same 31 internal links and the same single-site densities admit all of these alternatives.

| Extra restriction | Implication for the 272 cross pairs | Exchange coherence |
|---|---|---|
| Mean one only | Simultaneous independence possible | Zero allowed |
| Exact total one | All negatively correlated | Zero allowed |
| Variance above 944/4489, within the feasible range | All positively correlated | Zero allowed |
| Exact total one and pure joint state | All negatively correlated | Magnitude fixed, phase free |

The distinction between mean and exact total is decisive. Ruling out the vacuum would also rule out double occupation here because the two probabilities agree. The given marginal and internal constraints allow both sectors. They supply no reason for excluding the vacuum.

## 6. Reproduction and scientific limits

These are unnumbered exploratory controls. Analytical reasoning preceded numerical checks. No preregistration or external verdict is claimed. Run with Python 3.12.16 and NumPy 2.3.5 for the first script. The second uses only the standard library.

~~~sh
python3 -B connection_checks.py
python3 -B check_cut_exact.py
~~~

[Matrix checks](connection_checks.py) and [output](connection_checks.txt) cover 533 four- and five-site examples. They reconstruct the allowed support, check partial traces, purity, phase controls and trace-distance formulas, and evaluate five analytic reductions for each cross pair at 33 sites. The 33-site calculation uses the proved reduction. It never builds a full 33-site density matrix. Seed 16122699, tolerance 1e−10, maximum residual 6.95e−16.

[Rational checks](check_cut_exact.py) and [output](check_cut_exact.txt) independently enumerate the diagonal probabilities of all 272 pairs at five feasible variances below, at and above the independent value. Both scripts reproduced byte for byte.

**Open question.** Can an independently justified informational principle rule out the product completion while retaining the same internal states? The exact-total example shows what an added global constraint can accomplish and leaves its origin unexplained. Even the strongest aligned state can remain unchanged.
