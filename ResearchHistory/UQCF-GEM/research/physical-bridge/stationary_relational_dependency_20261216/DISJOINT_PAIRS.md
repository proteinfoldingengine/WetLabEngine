# Two pair purities can require entanglement on entirely different sites

UQCF-GEM · December 17, 2026 (Arizona) · Conditional test supporting [CONSISTENCY.md](CONSISTENCY.md)

**Question.** Can a small amount of information about existing pairs force a further relationship involving none of their sites? Yes, in the specified example. Neither input by itself forces that relationship. The two numbers are chosen inputs in a robustness test. They are not predicted by the 31 equalities, and no actual determination of purity by a participant is assumed.

## 1. Statement

Keep the 33 sites, diagonal single-site densities and the 31 within-group equalities of the [parent study](CONSEQUENCE.md). Allow every compatible density, including arbitrary exchange coherence. Suppose two pair purities, $\operatorname{Tr}(\rho_{ij}^2)$, lie within $10^{-8}$ of the following centers. No pair addresses are supplied to the inference.

| Purity center, rounded | Candidate pairs from that number | Only joint assignment |
|---|---|---|
| 0.9398801286936495 | (8,18), (10,17) | (10,17) |
| 0.9118033610443026 | (7,23), (16,18) | (16,18) |

The exact centers are defined below. Renaming the sites consistently renames the answers. The unequal inherited single-site weights identify the sites.

**Every nonempty selection of left sites other than 10 and 16, taken together with sites 19–33, must be genuinely multipartite entangled.** There are $2^{14}-1=16{,}383$ such subsets. The smallest in this collection have 16 sites. None uses any of the four source sites. All individual cross-group pairs, including both sources, are separable. The result does not classify every other possible subset.

## 2. Reduction and feasibility

Let $a=8/67$, $b=59/67$, $u=ab$. Write the logical density in order $00,01,10,11$. Its diagonal is $(d,b-d,a-d,d)$. In row order, the six upper entries are $L,M,z,w,-M,-L$, with $Z=|z|$. These relations follow from the diagonal group marginals. In particular $0\le d\le a$,

$$
Z^2\le d^2,\quad |w|^2\le(b-d)(a-d),\quad |L|^2,|M|^2\le d(a-d).
$$

A left site i and right site j retain fractions $g=i^2/1496$, $k=j^2/11033$. Their pair diagonal is $(1-ga-kb+gkd,kb-gkd,ga-gkd,gkd)$. Their upper entries are $g\sqrt{k}L,k\sqrt{g}M,\sqrt{gk}z,\sqrt{gk}w,-k\sqrt{g}M,-g\sqrt{k}L$. Define

$$
B=(1-ga-kb)^2+(ga)^2+(kb)^2,\quad
H(d)=d(1-2ga-2kb)+2gkd^2.
$$

Squaring and summing the entries gives the normalized purity statistic

$$
S=\frac{\operatorname{Tr}(\rho_{ij}^2)-B}{2gk}
=H(d)+Z^2+|w|^2+2g|L|^2+2k|M|^2 .
$$

For the example take $d_0=119/1000$, $Z_0=85/1000$. The centers are exactly $B+2gk[H(d_0)+Z_0^2]$ at (10,17) and (16,18), respectively. The density with these values, real $z=Z_0$ and $L=M=w=0$ is strictly positive on the four-dimensional logical support. The chosen coherence differs from 0.050 in the earlier study. Only the two purity windows are retained for the deduction. Both d and Z are free variables.

## 3. Finding the pair identities

An internal pair has fixed purity $(1-n_i-n_j)^2+(n_i+n_j)^2$ where $n_i=i^2/12529$. None meets either window. For cross pairs the above bounds give

$$
0\le S\le u-2k(b-a)d+2(1-g)(1-k)d^2
\le\max\{u,H(a)+a^2\}.
$$

The lower bound uses $1-2ga-2kb>0$ for every single cross pair. Convexity in d gives the upper endpoints. Applying these inequalities to all 528 possible addresses leaves the four candidates in the table. Each alternative address in the middle column other than the joint answer is individually attainable at its center with $d=Z=L=M=0$, $|w|^2=S\le u$.

For a proposed joint assignment let $S_1,S_2$ now denote the two normalized centers, and $E_i=10^{-8}/(2g_i k_i)$ their normalized errors. Subtract the two formulas. The common coherence terms cancel. The remaining terms obey

$$
|S_1-S_2|\le E_1+E_2+
2a(a|g_1-g_2|+b|k_1-k_2|)+2a^2|g_1 k_1-g_2 k_2|.
$$

This uses $\big| |L|^2-ad \big|\le ad$ and $\big| |M|^2-bd \big|\le bd$. Three of the four assignments violate this necessary bound. The fourth is feasible by construction. The [rational script](consistency_exact.py) evaluates all inequalities using the exact centers.

## 4. The forced disjoint relationship

For the remaining addresses $g_1<g_2$ and $k_1<k_2$. Write $F(d)=H_1(d)-H_2(d)$. The actual normalized difference is at most $F(d)$ because the two residual squared amplitudes have negative coefficients. The center difference equals $F(d_0)$. The derivative on $[0,a]$ is bounded below by

$$
f=2[(g_2-g_1)a+(k_2-k_1)b]-4a(g_2 k_2-g_1 k_1)>0.
$$

Consequently $d\ge d_{\min}=d_0-(E_1+E_2)/f>0.11886687$. With the first statistic and the positivity bounds,

$$
Z^2\ge S_1-E_1-H_1(a)-(b-d_{\min})(a-d_{\min})
     -2(g_1+k_1)a(a-d_{\min})>0.00642356 .
$$

Let $k_* = 1-(17^2+18^2)/11033$ denote the fraction of R on sites 19–33. For every positive left fraction g,

$$
(b-gd)(a-k_*d)\le b(a-k_*d_{\min})<0.00628784<Z^2 .
$$

By the [parent partial-transpose and support proof](CONSEQUENCE.md#3-a-consequence-on-the-original-sites-alone), the retained left and right portions are entangled, and every such subset has genuine multipartite entanglement. The parent proof uses positivity of all site weights and at most one excitation within each group. It applies equally to unequal subsets. Individual site pairs remain separable by the same scaled partial transpose test as in the parent, here using $|L|,|M|<0.009$, $|w|<0.021$ and $Z\le a$. The exact script checks strict diagonal dominance on every one of the 272 pairs. A positive partial transpose suffices for two-qubit separability by the [Horodecki criterion](https://arxiv.org/abs/quant-ph/9605038).

## 5. Why both numbers matter

For either center separately set $d=u$, $L=M=0$ and $z=w=t$, with $t^2=(S_i-H_i(u))/2$. Each solution satisfies $0<t<u$, even allowing the stated error window. At $t=u$ the density is the equal mixture of product projectors onto

$$
(\sqrt b|0\rangle\pm\sqrt a|1\rangle)
\otimes(\sqrt a|0\rangle\pm\sqrt b|1\rangle)
$$

with matching signs. Mixing it with the independent product gives every intermediate t. Such a state is separable across L and R, as are all its reductions across that division. Thus neither number alone forces collective cross-group entanglement. Both already carry some cross-group information. This is not a derivation of the initial connection from separate groups.

The input and target site lists are disjoint, but their original within-group equalities link them. The argument uses one state on the original sites. It supplies neither a preparation, a source of these numerical values nor an operation that uses the consequence.
