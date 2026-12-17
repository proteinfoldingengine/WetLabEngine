# What can two relationships sharing a system require of a third?

UQCF-GEM · December 16, 2026 (Arizona) · Mathematical supplement to [CONSEQUENCE.md](CONSEQUENCE.md)

**Scope.** These are feasibility questions on specified tensor factors. They do not claim that the 33-site state contains a third logical group, that partners have to exist, or that the relations are established by a process. The sites-only result in the main note needs none of these additional factors.

## 1. A positive third relationship, with a full-rank control

Let $a=8/67$, $b=1-a$, $u=ab$. Take three qubits with individual states $\alpha=\operatorname{diag}(b,a)$ on A and $\beta=\operatorname{diag}(a,b)$ on each of B and C. The same A belongs to both pairs. Require the following two numbers on **each** of AB and AC,

$$
d=\rho_{00,00}=\rho_{11,11}=0.11935,\qquad
Z=|\rho_{00,11}|=0.081 .
$$

The marginal states give the other diagonal entries $b-d$ and $y=a-d$. No relation on BC is stipulated. The two numbers illustrate a strict inequality and are supplied. They differ from the earlier 33-site example.

**Result.** Every admissible completion has $D(\rho_{BC},\beta\otimes\beta)>0.002$ in half trace norm. The lower bound is conservative. Correlation is necessary. A diagonal BC completion shows that entanglement of BC is unnecessary.

**Proof.** Choose local basis phases of B and C independently so the two entries are real positive. Their product marginal and the distance from it are unchanged. On BC write

$$
t_0=|11\rangle,\quad t_1=(|01\rangle+|10\rangle)/\sqrt2,\quad
t_2=|00\rangle,\quad s=(|01\rangle-|10\rangle)/\sqrt2 .
$$

Let $q_{ij}$ be the diagonal weight of $|i,t_j\rangle$ with $i$ the value of A. The sum of the two $00,11$ entries is $\sqrt2$ times the sum of the matrix entries between $|0,t_1\rangle$ and $|1,t_0\rangle$, and between $|0,t_2\rangle$ and $|1,t_1\rangle$. The antisymmetric terms cancel. Positivity gives

$$
\sqrt2 Z\le \sqrt{q_{01}q_{10}}+\sqrt{q_{02}q_{11}}.
$$

The weight of A equal to 1 is $a$, so $q_{10}\le a$. Summing the two weights for A equal to 1 and its partner equal to 0 gives $2y$, hence $q_{11}\le2y$. Write $T=D(\rho_{BC},\beta\otimes\beta)$. The expectation of a projector differs by at most $T$ between these states, by the positive and negative parts of their difference. The product weights on $t_1,t_2$ are $u,a^2$. Thus $q_{01}\le u+T$ and $q_{02}\le a^2+T$. We obtain

$$
Z\le\sqrt{a(u+T)/2}+\sqrt{y(a^2+T)}.
$$

At $T=0.002$ the right side is about $0.08090792$, strictly below $0.081$. The right side is increasing. This is a compatibility bound with no assumption that a projector is enacted.

### Nonempty family and matched controls

In the column order $t_0,t_1,t_2,s$, take the following diagonal weights. Add only the entry $\sqrt2 Z$ between $|0,t_1\rangle$ and $|1,t_0\rangle$ and its adjoint.

| A | $t_0$ | $t_1$ | $t_2$ | $s$ |
|---|---:|---:|---:|---:|
| 0 | $b-7d/4$ | $5d/4$ | $d/4$ | $d/4$ |
| 1 | $a-3y/2$ | $y/2$ | $y/2$ | $y/2$ |

All diagonal weights are positive and $(5d/4)(a-3y/2)>2Z^2$. The matrix is positive definite. Both pairs have the required numbers and the singles are diagonal. The following controls use the same conventions.

- **BC can be classical.** Keep row 1 and the coherence. Set row 0 to the difference between $(1-2a+r,a-r,r,a-r)$ and row 1, with $r=0.001$. The directions $t_1$ and $s$ have equal total weights, so BC is diagonal in the computational basis. The relevant determinant is positive since $(a-r-y/2)(a-3y/2)>2Z^2$. The BC distance is $2|a^2-r|$.
- **Weight alone.** Use the same formula with $r=a^2$ and set the coherence to zero. BC is exactly $\beta\otimes\beta$.
- **Weaker coherence.** At $r=a^2$, restore the coherence with $Z=0.050$. This is possible both at the new $d$ and at the original $d=0.119$. In both cases $Z^2>(b-d)(a-d)$, so AB and AC are each entangled while BC remains independent. This falsifies any general inference from two entangled pairs to a correlated third.
- **Coherence alone.** Set $v=a^2/4$. Start with rows $(b^2-a+v,u-v,a^2,u)$ and $(a-v,v,0,0)$. Use both off-diagonal entries in the proof at the positive geometric means of their respective diagonal weights. They occupy disjoint blocks. Then BC is the product and $Z_{\max}^{\rm example}=[\sqrt{(u-v)(a-v)}+a\sqrt v]/\sqrt2>0.081$. The convex combination with fraction $0.081/Z_{\max}^{\rm example}$ of this witness and the rest $\alpha\otimes\beta\otimes\beta$ is positive definite. It attains the required Z while retaining independence of BC.
- **Only one shared link.** An admissible AB marginal tensored with $\beta_C$ also has independent BC. Supplying the second relationship with the very same A matters.

All mixtures are state descriptions. No physical preparation protocol is postulated. The [arithmetic control](consequence_exact.py) checks strict inequalities by rational comparison. The [matrix control](consequence_checks.py) constructs all six full-rank examples and compares reductions under 13 phase conventions apiece.

## 2. A limit on how many such relationships can coexist

Return to the original $d=0.119$, $Z=0.050$. As a separate compatibility question let K hypothetical partners $B_i$ all have marginal $\beta$, with the same A of marginal $\alpha$. Require just these two values on each $AB_i$ and no relations among the partners. Other entries need not coincide. This is related to the established theory of [shareability](https://doi.org/10.1088/1751-8113/47/42/424004). Here the constraints concern two numbers rather than every entry of the pair.

**The maximum is 42 partners** under these inputs. This counts total partners in this particular extension problem. It has no interpretation as the number of sites in the original model or as a universal physical constant.

### Necessity without assuming a symmetric state

Let $x=b-d$, $y=a-d$. Choose independent basis phases as before. Decompose according to the number $\ell$ of zeros among the partners. Write $P_\ell$ and $Q_\ell$ for weights with A equal to 0 and 1 respectively. Then $\sum P=b$, $\sum Q=a$, $\sum\ell P_\ell=Kd$, and $\sum\ell Q_\ell=Ky$. The sum of the partner matrices $|0\rangle\langle1|$ takes sector $\ell-1$ into sector $\ell$. Its norm is at most $\sqrt{\ell(K+1-\ell)}$ by its maximum column and row sums. The same bound holds with an identity on an auxiliary index used to factor a positive matrix. Applying Cauchy–Schwarz to the sector vectors of a square root gives

$$
KZ\le\sum_{\ell=1}^{K}\sqrt{(K+1-\ell)P_\ell\,\ell Q_{\ell-1}}
\le\sqrt{(Kx+b)(Ky+a)} .
$$

Thus $Z^2\le(x+b/K)(y+a/K)$. At 43 partners the right side is about $0.002486844$, below $0.0025$, and decreases for larger K. At 42 it is about $0.002540134$.

### A 42-partner witness

Use normalized equal superpositions $D_\ell$ of all K-bit strings with $\ell$ zeros. For $K=42$ take

$$
c=\frac{Ky+a}{Kx+b},\qquad \mu=\frac{Kd}{b},\qquad
h=\frac{b+a/c}{(K+1)b}.
$$

Let $r_{21}=\frac{21}{20}[22(1-h)-(\mu-1)]$ and $r_{22}=\frac{22}{21}[(\mu-1)-21(1-h)]$, with $r_1=1-r_{21}-r_{22}$. The three weights are positive, about $0.772981,0.091705,0.135314$ in order $1,21,22$. Their mean index is $\mu$ and their mean reciprocal index is $h$.

For these three indices set $P_\ell=b r_\ell$ and $Q_{\ell-1}=c(K+1-\ell)P_\ell/\ell$, with the remaining weights zero. The four required sums follow directly. In each pair of directions $|0,D_\ell\rangle, |1,D_{\ell-1}\rangle$ use a two-by-two block with these diagonals and off-diagonal

$$
\frac{Z}{\sqrt{(x+b/K)(y+a/K)}}\sqrt{P_\ell Q_{\ell-1}} .
$$

Each block is positive. The one-partner cross entry from the Dicke vectors is $\sqrt{\ell(K+1-\ell)}/K$, by counting common strings on the other K−1 sites. Before the common coherence scaling the sum attains the Cauchy bound. After scaling each pair has precisely Z. This proves feasibility without materializing a 43-qubit matrix. Restriction gives all smaller counts. The exact script checks the sums and squared combinatorial identities. The numerical script also uses explicit registers up to seven partners.

Each numerical condition separately allows a separable pair state by the [parent proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/e28ba1cde55cf2fccd1497e54e7d2a3da8b0d585/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/joint/PROOF.md#3-exact-entanglement-test-for-the-original-groups). A separable decomposition $\sum_i w_i\alpha_i\otimes\beta_i$ admits $\sum_i w_i\alpha_i\otimes\beta_i^{\otimes K}$ for every K. The finite cap uses both values. The number comes from the quantitative constraints, not from the bare statement that entanglement exists.
