# Testing a literal shared site in the 33-site model

[General result and definitions](README.md) · [Original two-group reduction](../CONNECTION.md) · [Conditioned lowering data](../necessity/CONDITIONAL.md)

## 1. A shared label and a shared action impose different conditions

Keep the ordinary binary sites and the original 31 normalized lowering equalities. They give connected components L and R of 16 and 17 sites. For a component G of occupation weight g the allowed support is the vacuum and a normalized one-occupation ray. The amplitudes on the sites are proportional to the site indices in the benchmark. The logical marginal is $\operatorname{diag}(1-g,g)$.

For three distinct sites A,S,B ask whether the actual constraints force $I(S:A\mid B)$, $I(S:B\mid A)$ and $I(A:B\mid S)$ all to be positive. This is invariant under changes of local basis. The identities of the physical sites and their quantum composition remain part of the model.

### Inside one component

A pair of sites with positive weights s and x in the same connected component has reduced state

$$
(1-s-x)|00\rangle\langle 00|+|\phi\rangle\langle\phi|,
\qquad |\phi\rangle=\sqrt{s}|10\rangle+\sqrt{x}|01\rangle .
$$

The displayed amplitudes use the original phase convention. The partial transpose has a principal minor of determinant $-sx$. Hence the pair is entangled by the [Peres criterion](https://arxiv.org/abs/quant-ph/9604005). If conditional mutual information between two systems vanished, their unconditional marginal would be a separable mixture of products, by [the equality theorem](https://arxiv.org/pdf/quant-ph/0304007#page=4). Applying this to each pair proves all three strict inequalities inside a component.

A direct check is available. If x, s and y are the three weights, the entropy of any subset in this triple is the binary entropy of its total weight. Hence

$$
I(A:B\mid S)=h(x+s)+h(y+s)-h(s)-h(x+y+s)
\ \ge\ \frac{4xy}{\ln 2}>0 .
$$

The lower bound follows by integrating $-h''(s+u+v)$ over $0\le u\le x$, $0\le v\le y$. Relabeling gives the other two bounds.

There is a stronger conditional-state statement for the diagonal site model. In Pauli axes, the matrix of connected correlations between S and its neighbor is

$$
T=\operatorname{diag}(2\sqrt{sx},2\sqrt{sx},-4sx).
$$

It is invertible. For a binary effect $E=e_0 I+\mathbf e\cdot\boldsymbol\sigma$ on S of expectation r, the trace distance between the two normalized conditional states of the neighbor is $\|T^{\mathsf T}\mathbf e\|/[2r(1-r)]$. This follows by expanding the two partial traces in Pauli coordinates. Every nonscalar binary effect thus defines different conditional states on each of two neighbors in the same component. This quantifies a static property over every direction without claiming a physical comparison takes place.

### Across components

Every nonempty subset of G with fraction $\eta>0$ of the single-ray weight inherits the following linear reduction from the logical two-dimensional support to the subset's vacuum and one-occupation ray.

$$
E_\eta\begin{pmatrix}r&v\\v^*&t\end{pmatrix}
=\begin{pmatrix}r+(1-\eta)t&\sqrt{\eta}v\\\sqrt{\eta}v^*&\eta t\end{pmatrix}.
$$

This follows by splitting the one-occupation ray into its retained and discarded parts. The map is injective on matrices. On two sides the tensor product of two such maps is injective too. Thus every cross-site pair is nonproduct exactly when the two logical groups are nonproduct. The linear inverse need not be a physical operation.

Each mixed triple contains one same-component entangled pair. If the logical groups are nonproduct, its two other pairs are nonproduct as well. Conditioning on a qubit with zero conditional mutual information would require either an isolated outer system or a fully separable mixture indexed by a classical bit. Both alternatives are excluded. All three quantities are therefore positive.

If the logical groups are independent, the mixed triple factorizes as one entangled pair times the isolated third site. Precisely one conditional mutual information is positive, the one between members of the entangled pair given the third. This product is a single counterexample simultaneously covering every mixed triple.

| Existing constraints | Triples | Number of positive conditional mutual informations forced per triple |
| --- | ---: | ---: |
| All three sites in L | 560 | 3 |
| All three sites in R | 680 | 3 |
| Sites in both groups | 4,216 | 1 |
| Total | 5,456 | 7,936 of 16,368 orientations |

The counts stay the same with the earlier 272 zero exchange overlaps. In particular, if S is a site of L, A is the rest of L and B is all of R, the same proof works with A's two-dimensional logical support. All three quantities are positive exactly when L and R are nonproduct. Choosing S from R gives the analogous result. These are tests on all 33 original sites, without an extra middle register.

## 2. The previous U and V can both be zero

Put $a=8/67$, $b=59/67$, $m=ab$ and use the ordinary order $00,01,10,11$. The family contains the product $\pi=\operatorname{diag}(m,b^2,a^2,m)$ and also

$$
\rho_z=\pi+z|00\rangle\langle 11|+z^*|11\rangle\langle 00|,
\qquad 0<|z|<m .
$$

Its eigenvalues are $m\pm|z|,b^2,a^2$. All complete group marginals, all site occupation probabilities and every joint occupation probability agree with the product. The earlier exchange entry w and the two conditional lowering magnitudes U and V vanish. Conditioning on the occupation of one group gives exactly the same opposite-group state for either value. Yet the nonzero two-lowering coherence makes the state nonproduct. Every triple now has all three conditional informations positive. The numerical test takes $z=m/2$ as an example. Taking z toward zero removes any universal positive floor for the additional cross-group effects.

The state is even separable across L and R. The phase-average decomposition in [the previous test](../joint/PROOF.md#3-exact-entanglement-test-for-the-original-groups) applies since $|z|\le m$. Positive conditional mutual information alone cannot certify entanglement across the group cut or a nonzero U or V. The two examples have different global spectra. Both can obey conservation while stationary.

## 3. What if both structures require exactly the same nonzero lowering?

This is a stronger variant. If two connected sets of lowering equalities include the same site action, transitivity joins the two sets. On the existing path one example uses sites 1 through 16 and 16 through 33 with site 16 in both. This adds the previously absent 16–17 equality. It is not implied by simply including 16 in both descriptions. Every possible cross equality joins the components. This variant cannot retain the old zero cross overlaps, since equality of two nonzero normalized actions gives overlap one.

The structural effect requires no specified excitation count. With arbitrary nonzero coefficients $c_i$, require $F_i/c_i$ to agree on the support along every connected edge. Applying another lowering $F_i$ gives $F_iF_j=0$ there by $F_i^2=0$. Equality propagates across the component, so any two occupied sites are excluded. Equating the vacuum outputs fixes all singleton amplitude ratios. Thus every state is supported on the vacuum and one ray, with a possible coherence between them. Vacuum alone is allowed if the equalities are permitted to be vacuous.

For every nonzero weight on the ray, every pair has a negative partial-transpose minor as above. A possible vacuum coherence does not alter that minor. All three conditional informations are consequently positive on every triple. Every conditioned lowering $N_iF_j$ with distinct indices still annihilates this support, so the corresponding conditional first moments are zero. In the original benchmark the weights sum to one, fixing the occupied ray entirely. The more general argument only needs nonzero participation and the inherited equality rule.

The new equality is an extra structural premise. Its conditional implications cannot explain why two disconnected structures must share that action or start interacting.
