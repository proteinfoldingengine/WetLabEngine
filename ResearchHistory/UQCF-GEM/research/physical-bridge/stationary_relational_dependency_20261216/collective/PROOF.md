# Collective compatibility, occupation and entanglement depth

[Summary](README.md) · [Previous assignment calculation](../total/SITES.md) · [Earlier two-group criterion](../joint/README.md)

## 1. Assumptions and the total-count distribution

For each possible assignment let L and R be two groups with weights $a=8/67$, $b=59/67$, respectively. Each group G has a two-dimensional space spanned by its vacuum and one normalized ray $W_G=\sum_{i\in G} c_i|i\rangle$ with every coefficient nonzero. Here $|i\rangle$ means just one occupation at i. The squared coefficient equals the one-site weight $n_i=i^2/12529$ divided by the weight of its group. The allowed joint densities have logical marginals $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$. No specific state, phase or partition is selected. The [previous enumeration](../total/SITES.md) gives 6,585 assignments with $3\le |L|\le16$ when the original sizes and site embedding are withheld.

In logical order 00,01,10,11 the diagonal has the form $(d,b-d,a-d,d)$ with $0\le d\le a$. Thus the sum N of the physical single-site occupation projectors has probabilities

$$
P_0=P_2=d,\qquad P_1=1-2d\ge 51/67,\qquad P_{N\ge3}=0.
$$

Both endpoints are attained by diagonal logical states. This is also the earlier invariant $p=2d$ written as a count. For independent sites the generating polynomial is $\prod_i(1-n_i+n_i x)$. Its coefficient at x is 0.3782325924 to ten places. The trace distance is at least the absolute probability difference for any event, so the common lower bound is 0.3829614374 to ten places. This comparison uses the product of 33 individual states, which differs from a product of two internally correlated groups.

**Control.** Start with the 16 even indices and include all 272 assignments obtained by exchanging one even with one odd site. Recompute the group weight h by summing the same site probabilities, and the internal ray by normalizing on that group. Put $d=(1-P_1^{\rm independent})/2$. Every control has $\min(h,1-h)>d$, so the diagonal law $(d,1-h-d,h-d,d)$ is physical and attains the independent one-count probability. Every cross pair is a mixture of product states, every within-group pair is entangled, and any pair can be separated somewhere in this set. This changes the original logical marginals. It tests whether the pair count alone explains the gap.

## 2. Exact depth theorem

In a given assignment every pure vector in any ensemble decomposition of an allowed density lies in the same four-dimensional support. This follows from positivity by testing vectors orthogonal to the support.

Consider a pure vector from that support which factors across a physical cut. If the cut splits a group G, a nonzero excitation probability in G would give positive occupation probability on both sides of the cut because every coefficient of $W_G$ is nonzero. Factorization would give positive probability for two simultaneous occupations in G. This contradicts its support. Thus a split group must be in its vacuum, which also makes the two logical groups independent in that vector. If neither group is split, the only nontrivial cut separates L from R and again the logical vector is product.

Consequently a mixture of pure states each factoring across some cut, even if the cuts differ, always induces a separable two-qubit logical density. Conversely any separable logical density gives a mixture across the L versus R cut. This proves that logical entanglement is equivalent to genuine 33-site entanglement in this encoding.

For the separable logical case the larger group size is an upper bound on entanglement depth. It is also a lower bound. Its positive weight requires at least one vector in any decomposition to have nonzero occupation there. That vector cannot split the larger group between independent blocks by the argument above. Thus the depth is exactly the larger group size. The lower bound of 17 is attained at the logical product for the 16 and 17 assignment. This argument works with any two group sizes and any nonzero internal coefficients and group weights.

## 3. A sharp constraint expressed in aggregate quantities

Write $w=\rho_{01,10}$ and $z=\rho_{00,11}$. With $F_i=|0\rangle\langle1|_i$ define

$$
E=\sum_{i<j}|\langle F_i^\dagger F_j\rangle|^2-\frac{308912}{839443},
\qquad
L_2=\sum_{i<j}|\langle F_i F_j\rangle|^2 .
$$

In the original benchmark $E=|w|^2$ by the [exchange sum](../total/SITES.md). A same-group double lowering vanishes. A cross double lowering has magnitude $|c_i c_j z|$, so $L_2=|z|^2$ by normalization. Both sums are independent of the assignment and of local phase conventions. Equivalently they are squared moduli of the two indicated entries in the logical marginal eigenbases. These are nonlinear state properties. They do not presume an apparatus that estimates them.

Put $f=(a-d)(b-d)$. Positivity of the two principal blocks requires $E\le f$ and $L_2\le d^2$. The partial transpose exchanges the two off-diagonal magnitudes, so a separable logical state additionally needs $E\le d^2$ and $L_2\le f$. Conversely set every other off-diagonal entry to zero and use real entries $\sqrt{E},\sqrt{L_2}$ in the two blocks. Under all four inequalities both the state and its partial transpose are positive. The [two-qubit separability theorem](https://arxiv.org/abs/quant-ph/9605038) guarantees a separable completion. By section 2 the following is exact for the stated aggregate data.

$$
\text{Every compatible state has depth 33}
\quad\Longleftrightarrow\quad
\max(E,L_2)>\min(d^2,f).
$$

The inputs must themselves be feasible. Below or at the threshold at least one separable logical completion exists. Other completions could be entangled. As d increases, the allowed exchange magnitude decreases and the permitted double-lowering magnitude increases. This supplies a further constraint without choosing which pairs contribute. The optional zero-exchange version fixes $E=0$.

## 4. Same count, different global entanglement, no forced named pair

At $d=a$, the 10 diagonal is zero. Positivity kills its row and column. The diagonal marginals then force all remaining entries outside the diagonal and the 00–11 coherence to vanish. Thus $0\le |z|\le a$, with zero exchange. At $z=0$ the state is separable across the groups. At any $|z|>0$ the partial-transpose minor is $-|z|^2$. Only the two off-diagonal entries change, giving eigenvalues $\pm |z|$ of the nonzero difference block and trace distance $|z|$.

For a cross pair let $x=i^2/1496$ and $y=j^2/11033$ be its conditional site shares. The diagonal probabilities for 10, 01 and 11 are $x(a-ay)$, $y(b-ax)$ and $axy$. The only possible coherence is between 00 and 11 with magnitude $\sqrt{xy}|z|$. Its partial transpose is positive precisely when

$$
(a-ay)(b-ax)\ge |z|^2.
$$

Since $x\le1$ and $y\le1089/11033$, the left side exceeds $a^2$ even at these simultaneous upper bounds. Thus every cross pair is separable. The code checks the worst pair in every assignment. All 528 named pairs occur across a cut in some assignment, while each individual assignment retains its within-group entanglement. No mixing of assignments is used in this inference.
