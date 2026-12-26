# Where the orientation fails

The [archived v15.81 report](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/source-component-interference/RESULTS.md) records one exit among 240 central settings. The determinant on edge 01 was positive at strength 0.4 and negative at 0.8. That report left the location open. Its [v15.82 follow-up](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/polar-boundary-obstruction/RESULTS.md) located the crossing in the preregistered interval $1/5\le q=\exp(-2u)\le9/20$ using the stored complex matrix. The original authors cautioned that uniqueness outside this interval was untested. Using the separately reconstructed input below, this retrospective calculation isolates **exactly one zero on the entire nonnegative strength axis** for this edge on the candidate 46, $\lambda=-1$ path. It occurs near $u=0.7582174003$.

## What was reconstructed

[The numerical check](exit38.py) regenerates the twelve states with the [independent selector](null38.py) and applies two successive mixtures of unitary conjugations. It checks every central setting from five cross coefficients and four depths. Only edge 01 of candidate 46 at $\lambda=-1$ and depth 8 has negative orientation. Each of the 720 endpoint blocks exceeds the minimum singular-value cutoff. This is a domain check on the centers only. It does not remeasure all hidden probes or recertify the original workflow.

The exact calculation specifies its input as the [36 rational coefficients](candidate46.json) of the generated Pauli expansion, after adding the fixed pair baseline and **before** summing dense matrices. They are the exact binary values of the generated coefficients. An initial attempt to use already rounded dense entries failed an exact trace-one check. No normalization was fitted. The coefficient construction fixes the identity coefficient at one as in the original specification. Thus the exact claim is about this explicit reconstruction, with no assertion of bitwise equality to every stored density matrix.

## Why there is just one crossing

Use the [same channel notation](channel38.md). At $\lambda=-1$ only $V=(P-Q)/\sqrt2$ acts. Put $z=(1-\exp(-2u))/2$. The state is

$$
\rho(z)=(1-z)\rho+zV\rho V^\dagger,\qquad 0\le z<1/2.
$$

The independent dense check verifies all eight leading principal minors of $\rho-I/40$ are positive in exact arithmetic. The input and its unitary conjugate both exceed $I/40$, so every mixture does as well. This guarantees positivity even at the crossing.

Let $a(z),b(z)$ be the one-site Bloch vectors and $M(z)$ the raw pair matrix. Each is affine in $z$. The connected matrix $C(z)=M(z)-a(z)b(z)^T$ has a quadratic coefficient of rank at most one. In its determinant, terms using two quadratic columns vanish. Thus $p(z)=\det C(z)$ has degree at most four.

[The first calculation](exit38.json) uses five exact determinant evaluations to recover the degree-four Bernstein coefficients on $0\le 2z\le1$. They are strictly decreasing, with the first positive and the last negative. Indeed the derivative with respect to $2z$ is four times a weighted average of successive differences, with nonnegative cubic Bernstein weights summing to one. The determinant therefore has exactly one zero. Opposite endpoint signs isolate it within

$$
\frac{3432705955973}{8796093022208}< z_* <
\frac{1716352977987}{4398046511104}.
$$

[The second calculation](verify38.py) constructs the dense output symbolically, verifies the polynomial identity and counts the roots on both the full interval and the bracket. Both counts equal one. The [decimal conversion](verify38.txt) uses $u=-\log(1-2z)/2$ and is approximate. The rational bracket in $z$ is exact.

For nonsingular $C$, the sign of its determinant equals the sign of its polar factor's determinant. At zero determinant the unique full orthogonal factor ceases to be defined. On the far side it is a reflection or other improper orthogonal transformation. This is **a limit of the orientation convention**, even though the density operator remains strictly positive. The singular-value cutoff of the historical test can reject a neighborhood of the zero. The crossing itself is not the first cutoff violation. This says nothing about the other paths between their sampled points or why a transformation should begin.

[Back to the recovery record](README.md)
