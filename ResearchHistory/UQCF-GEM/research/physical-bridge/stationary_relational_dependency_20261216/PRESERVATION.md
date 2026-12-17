# Does preserving informational relationships force a connection?

UQCF-GEM · December 16, 2026 (Arizona) · Exploratory mathematics on the research branch

[Revision 26](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9108c2cc33abbe2e89a2192ae70d948b1f80a6e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md) · [Parent calculation](CONNECTION.md) · [Prior reasoning and test plan](PRESERVATION_QUESTION.md) · [Numerical checks](preservation_checks.py) · [Exact checks](preservation_exact.py)

**Preservation alone allows independence.** There is a stronger conditional result. If two alternatives have identical states within each group, requiring them to be sufficiently different together forces correlations in both. At their largest possible trace distance the unequal groups in this model must jointly have exactly one excitation and pure states with opposite relative phases. Neither definite occupancy nor purity was imposed in obtaining that bound. The missing premise is why such alternatives, or a required separation between them, must exist.

## 1. What follows without any occupation model?

Take two finite-dimensional tensor factors and any allowed group densities $\alpha$ and $\beta$. Suppose all supplied conditions refer to one group at a time. Then $\pi=\alpha\otimes\beta$ satisfies every condition, including any internal coherences. All connected correlations between the groups vanish in $\pi$. This construction uses ordinary quantum composition. A restricted joint state space would require its own justification.

There are two further obstructions. Work on $S=\operatorname{supp}\alpha\otimes\operatorname{supp}\beta$. Every compatible state lives on $S$ by positivity, and $\pi$ is strictly positive there.

1. **Sharp values.** A Hermitian observable $G$ with variance zero in $\pi$ satisfies $\|(G-cI)\sqrt\pi\|_2^2=0$, with $c=\operatorname{Tr}(\pi G)$ and Hilbert–Schmidt norm $\|\cdot\|_2$. Hence $G$ acts as $cI$ on all of $S$. No proper subspace of $S$ can be mandatory. Constraints determining $S$ itself are already accounted for.
2. **Fixed averages.** With all allowed mixed extensions included, every Hermitian $X$ on $S$ with both partial traces zero gives two compatible states $\pi\pm\epsilon X$ for sufficiently small $\epsilon>0$. Thus an observable whose expectation is constant over the entire family is orthogonal to all such $X$. Expanding in the identity and traceless Hermitian bases of the two factors shows its compression to $S$ is $A\otimes I+I\otimes B$. All terms with two traceless factors must vanish. In finite dimensions this rules out an additional irreducibly joint linear equality. It allows nonlinear bounds, all of which must admit $\pi$.

If preservation means that all admissible states and every distinction between them must be retained, the unchanged family already does so. The identity on that family preserves every distance, every overlap and the product. Requiring preservation of an existing distribution of a conserved quantity also leaves its value unspecified. No physical operation, elapsed time or measurement enters these arguments.

A [related thread calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7792318008) uses entropy conservation to rule out reversible production of correlations from the product with both full group states fixed. The static argument here requires no starting state or reversible process.

## 2. The same 33-site model

Use the [two-group reduction](CONNECTION.md#2-reduction-to-two-groups) for the broken path. The 31 within-group equalities and fixed positive one-site weights $n_i=i^2/12529$ leave a two-dimensional support per group. In each group, 0 means vacant, and 1 denotes the one-excitation superposition fixed by its internal relationships. On the cut after site 16,

$$
\alpha=\operatorname{diag}(b,a),\qquad \beta=\operatorname{diag}(a,b),\qquad
a=8/67,\quad b=59/67.
$$

These are inherited weights. Section 1 needs no weights. Here $a+b=1$ fixes the **mean** total to one. In basis $00,01,10,11$ the independent state has diagonal $(ab,b^2,a^2,ab)$, minimum eigenvalue $64/4489$ and total-number variance $944/4489$. It is even invariant under independent phase rotations of the group occupations. The four-dimensional support leaves nine real parameters free after fixing the marginals.

## 3. What if a distinction invisible within either group has to be preserved?

Now add a different premise. Consider two joint states $\rho_+$ and $\rho_-$ with these same marginals and a specified trace distance $d=\|\rho_+-\rho_-\|_1/2$. The two signs index possible descriptions. There is no ordering, storage system or readout in the proof. The metric is a choice of how to quantify distinguishability. The existence of a particular pair at a particular distance is extra information.

Put $u=ab$ and $t=2\sqrt u$. The following maxima hold for all $0<a\le b$, $a+b=1$. The decimal column uses the 33-site cut. The rows impose different restrictions. Their order can change with the weights.

| Allowed alternatives | Largest $d$ | At the cut | What exceeding this value implies |
|---|---:|---:|---|
| Both separable across the groups | $4u$ | 0.420584 | At least one is entangled |
| At least one independent | $\sqrt u+u$ | 0.429408 | Both are correlated |
| At least one separable | $\sqrt u+2u$ | 0.534554 | Both are entangled |
| All compatible states | $2\sqrt u$ | 0.648524 | No such pair exists |

Separable states can carry classical correlations. Independence means equality to the single compatible product $\pi$. In particular even two perfectly distinguishable alternatives, $d=1$, are impossible with these unequal marginals in this model. If a premise demanded them, the premises would be inconsistent.

### A direct proof of the unrestricted bound

Take $r=b-a>0$, $Z=\operatorname{diag}(1,-1)$, $K=(Z\otimes I-I\otimes Z)/2$. Then $K^2$ projects onto exact total one. Set $h=\operatorname{Tr}[K^2(\rho_++\rho_-)]/2$. The common mean of $K$ is $r$, so $r\le h\le1$. With $\Delta=\rho_+-\rho_-$, choose $H=\operatorname{sign}(\Delta)$ with sign $+1$ on its kernel. Thus $H^2=I$ and $\operatorname{Tr}(H\Delta)=2d$.

The [two-qubit spin flip](https://arxiv.org/pdf/quant-ph/9709029) sends a Hermitian matrix $M$ to $(Y\otimes Y)M^*(Y\otimes Y)$, where $Y$ is the Pauli matrix and the star here means entrywise conjugation. It changes the sign of each single Pauli factor. Both partial traces of $\Delta$ vanish, so it has only two-body Pauli terms. The spin flip fixes $\Delta$ and its spectral sign $H$. It reverses $K$. Thus $KH+HK$ is odd and contains only single-factor terms. Its two expectations agree.

Expand the following average of squared operators. The anticommutator terms cancel exactly.

$$
0\le \frac12\sum_{s=\pm1}\operatorname{Tr}\!\left[\rho_s
\left(I-\frac r h K-sdH\right)^2\right]
=1-\frac{r^2}{h}-d^2.
$$

It follows that $d^2\le 1-r^2/h\le 1-r^2=4ab$. The mean probability outside the exact-one sector is bounded above by $1-r^2/(1-d^2)$. This gives a quantitative constraint near the maximum as well.

**Equality.** If $d=t$, then $h=1$. Positivity confines each state to the $01,10$ sector. Its diagonal is $(b,a)$, and its complex off-diagonal has modulus at most $\sqrt{ab}$. The distance is the absolute difference of the two off-diagonals. Only opposite values of maximum modulus work. The states are precisely the projectors $P_\pm$ onto

$$
|\psi_\pm\rangle=\sqrt b\,|01\rangle\ \pm e^{i\theta}\sqrt a\,|10\rangle .
$$

Their common phase convention remains free. The local information supplies no preference between the signs. For $a=b=1/2$ the distance bound follows from $d\le1$, but orthogonal $(|00\rangle\pm|11\rangle)/\sqrt2$ attain it wholly outside that sector. Unequal weights are essential to the equality argument.

**Every smaller distance.** For $0\le d<t$, the states $(1-d/t)\pi+(d/t)P_\pm$ have distance $d$ and full rank on $S$. Both have number variance $(1-d/t)2ab$. Correlation can therefore be compulsory while the total still fluctuates. The distinction between preserving an existing distance and maximizing it is decisive.

## 4. Proofs of the other three thresholds

For Pauli matrices $\sigma_i$ define the real connected correlation matrix $C_{ij}(\rho)=\operatorname{Tr}[(\rho-\pi)(\sigma_i\otimes\sigma_j)]$. Denote the largest singular value by $\|\cdot\|_{\rm op}$ and their sum by $\|\cdot\|_*$. If $T=C(\rho_+)-C(\rho_-)$, then

$$
d=\max\left\{\frac{\|T\|_{\rm op}}2,\frac{\|T\|_*}4\right\}.
$$

Indeed the vanishing partial traces give $\Delta=\sum T_{ij}\sigma_i\otimes\sigma_j/4$. A signed singular-value decomposition uses proper rotations on both sides, equivalent to local basis changes. The three diagonal Pauli products commute. Their joint eigenvalue triples have entries $\pm1$ with product $-1$. Taking half the sum of the absolute eigenvalues gives the displayed maximum.

**General state.** Any extension of $\alpha$ is algebraically the image of $P_+$ at $\theta=0$ by a channel on the second factor alone, by [Watrous, Proposition 2.29](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.2.pdf). Since the right marginal is the same, that channel fixes $\beta$. This is a representation of a matrix. No physical channel is posited. Its affine action on Bloch vectors has linear part $M$ with $\|M\|_{\rm op}\le1$, since opposite unit vectors must both map inside the unit ball. Translation cancels from the connected matrix. Consequently

$$
C(\rho)=\operatorname{diag}(t,t,-t^2) M^{\mathsf{T}},\qquad
\|C(\rho)\|_{\rm op}\le t,\qquad \|C(\rho)\|_*\le 2t+t^2.
$$

**Separable state.** In a convex decomposition into products let $x,y$ be the local Bloch vectors. Then $C=\mathbb E[(x-\bar x)(y-\bar y)^{\mathsf{T}}]$. The sum of singular values of each outer product is the product of the vector lengths. The triangle inequality and Cauchy–Schwarz give $\|C\|_*\le\sqrt{(1-|\bar x|^2)(1-|\bar y|^2)}=t^2$. See also [covariance criteria for separability](https://arxiv.org/abs/0803.0757).

**Combination and attainment.** Apply the norm bounds separately to the two terms of $T$. With one product $C=0$ on that side, giving $d\le t/2+t^2/4$. With one separable state the two bounds each give $d\le(t+t^2)/2$. With two separable states $d\le t^2$. To see equality define $v_s=\sqrt b|0\rangle+s\sqrt a|1\rangle$ and $w_s=s\sqrt a|0\rangle+\sqrt b|1\rangle$. Let $Q_\pm$ be the equal mixture over $s=\pm1$ of the projectors onto $v_s\otimes w_{\pm s}$. Then $C(Q_\pm)=\operatorname{diag}(\pm t^2,0,0)$. The three examples are $(P_+,\pi)$, $(P_+,Q_-)$ and $(Q_+,Q_-)$ with phase zero. Convex interpolation with the restricted endpoint supplies every smaller distance while retaining the stated restriction. For the two-separable case the interpolation is also separable.

## 5. Why every cross pair matters in this model

A single site $i$ in the left group retains fraction $g=n_i/a>0$ of its logical excitation. Tracing out the other sites sends the traceless Pauli basis $X,Y,Z$ to $\sqrt g X,\sqrt g Y,g Z$, respectively, by the two group vectors in the [parent](CONNECTION.md). The analogous right fraction is $k=n_j/b>0$. The linear map $B\mapsto[(1+\sqrt g)B+(1-\sqrt g)ZBZ]/2$ then scales all three resulting directions uniformly by $g$ relative to their inputs. This convex average of two unitary conjugations contracts trace norm. Use the corresponding average on the right as well.

For any two compatible descriptions, only traceless products occur in their difference. Thus

$$
D(\rho_{+,ij},\rho_{-,ij})\ \ge\ gk\,D(\rho_+,\rho_-).
$$

The bound is attained for diagonal differences. Taking one state to be $\pi$ proves that **any** nonproduct completion has a nonproduct reduction on **every** cross pair. For the two maximizers the pair distances equal $2\sqrt{n_i n_j}$. Nonzero distances are properties of the reduced density matrices. This proves neither access by a physical participant nor a signal or interaction. No copy of the full distance is assumed.

## 6. Reproduction and scope

The three parent scripts at [35f0e1f](https://github.com/proteinfoldingengine/WetLabEngine/commit/35f0e1f1421499f7c9d800dc0d678744020e68fa) reproduced their recorded output. The [exploratory plan](PRESERVATION_QUESTION.md) disclosed the central analytical predictions before the new numerical checks. The additional one-separable bound and rational rank verification are supporting analyses. This work is unnumbered, pending independent scientific review. No new physical law, external certification or novelty claim follows.

Run with Python 3.12.16 and NumPy 2.3.5. The second script uses only the standard library.

~~~sh
python3 -B preservation_checks.py
python3 -B preservation_exact.py
~~~

- [Matrix output](preservation_checks.txt) covers 1,280 complex state pairs at five weight choices, 33 phases and 33 mixture weights per choice, the balanced exception, 96 direct five-site partial traces and four differences on each of 272 cross pairs by reduction. Seed 16122700, tolerance 1e−10, largest absolute residual 2.67e−13.
- [Exact output](preservation_exact.txt) checks the seven independent marginal constraints, the product eigenvalue and variance, and rank nine on the complexified space of differences for every cross pair. Both scripts reproduced byte for byte. Larger-system checks use the proved two-group representation.

**Next test.** Look for an existing pair of alternatives in the underlying informational data that agrees within both groups and whose required joint distinction can be established independently of the desired connection. Above $\sqrt{ab}+ab$ both members must be correlated. The current internal constraints allow independence. A requirement to realize the maximum would add a selection principle to Revision 26.
