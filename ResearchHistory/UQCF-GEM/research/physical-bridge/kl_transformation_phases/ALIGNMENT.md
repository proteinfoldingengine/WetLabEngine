# When can the prior joint matrix sense the sign?

Use [the previous two records](https://github.com/proteinfoldingengine/WetLabEngine/blob/e1d5a2120cc0fe31e9733bc62197815cd969452d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_record_identity/README.md). This section treats the **formal unit-modulus adjacency matrix** C, not the normalized isometry of the channel proof. Physical availability of $K=CC^\dagger-C^\dagger C$ remains open.

## Reduction

Group charts by total withdrawal count $|x|+|y|$. K preserves that count because each product raises and lowers once. At count two the exchange-invariant sector has three normalized orbit sums. B is the orbit of (0,2), T of (1,1) and S of (1,−1). The tested records are $(S\pm T)/\sqrt2$. Each is invariant under the two inherited permutations.

For each $j\in\{T,S\}$ let $u_j$ be the edge phase from the count-one orbit into j, and $w_j$ the phase from j into its corresponding count-three orbit. Set the edge phases leading to B and from B to the two count-three orbits to one by rephasing the count-one and count-three bases. These changes leave the two tested inputs fixed. Other grades never enter this calculation. The two loop factors are $z_j=u_j w_j$ and the alignment is $q=u_T\overline{u_S}$. The latter can change while both loop factors stay fixed.

On the invariant subspaces the column into count two is $(1,\sqrt2 u_T,\sqrt2 u_S)^\top$. The two rows leaving count two are $(1,\sqrt2 w_T,0)$ and $(1,0,\sqrt2 w_S)$. These numbers follow from counting predecessors in each orbit and normalizing the sums. Multiplication gives

$$
K_2=\begin{pmatrix}
-1 & a & b \\
\overline a & 0 & 2q \\
\overline b & 2\overline q & 0
\end{pmatrix},
\quad
a=\sqrt2\,\overline u_T(1-z_T),\quad b=\sqrt2\,\overline u_S(1-z_S).
$$

The plus-minus differences in the first and second moments are

$$
\Delta_1=4\operatorname{Re}q,\qquad
\Delta_2=4\operatorname{Re}\left[q(1-\overline z_T)(1-z_S)\right].
$$

Together they decide equality of the two spectral distributions. Indeed a Hermitian matrix on this sector has at most three distinct eigenvalues, and every spectral projector on it is a polynomial of degree at most two. The zeroth moments are both one.

## What does the chart leave open?

If either loop is one or the two are equal, $q=i$ makes both differences zero. If the two loop factors are distinct and neither is one, $(1-\overline z_T)(1-z_S)$ is nonreal. To see it, write $z_j=e^{i\theta_j}$ with angles strictly between zero and $2\pi$. The product is a positive real number times $e^{i(\theta_S-\theta_T)/2}$. Vanishing first difference requires $q=\pm i$, making the second nonzero. Thus **some statistical sensitivity survives every alignment** in this case. Reversing q by flipping both incident phases at T exchanges the predictions of the signs at fixed loop factors. Their absolute identification remains uncalibrated.

For example, $z_T=i,z_S=-i,q=i$ gives zero first difference and second difference −8. This is partial statistical separation, not perfect single-shot discrimination. The special input alignment, equal magnitudes and coherent matrix interpretation are supplied. No quantum principle in the stock incidence rule chooses these loop factors.

[Full 25-state calculation](alignment.py) · [256 discrete and 200 seeded checks](alignment.txt)
