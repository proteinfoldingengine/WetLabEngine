# Can the reconstructed planes require their own preservation?

**R29 Supplement G · Research follow-up · 1 January 2027, Arizona**  
Aaron Spradlin directed the research. GPT developed the proofs and checks. [Scope](SCOPE.md) · [Symbolic checks](exact.py) · [Numerical reconstruction](check.py) · [Replay](REPLAY.txt)

**Answer.** A complementary report can leave every defining commutator intact. It still reconstructs the original planes. What fails is the equality between the reports and the objects reconstructed from those reports.

That equality has a strong consequence. Start with four arbitrary Hermitian matrices on a three-dimensional quantum system, summing to the identity. If each equals a common positive multiple of the squared commutator of differences of the other three, the tetrahedral plane family is the only solution up to coordinates and names. The geometry, ranks and coefficient follow from the equation. There is no proof that a physical reporting rule has to satisfy it.

A separate test asks whether a single operation can reverse the preference of an **existing** unknown record. A perfect reversal is impossible. Within the family below the sharp amplitude limit is one half. The raw commutators studied in [#830](https://github.com/proteinfoldingengine/WetLabEngine/pull/830) attain that limit.

## 1. What survives reversal?

Use the four sign vectors $s_i$ with entries $\pm1$ and product $+1$. Let $N_i=s_i s_i^T/3$ be the normal projector, $P_i=I-N_i$ the plane projector and $k=3/8$. The four original effects and the reflected effects are

$$
E_i=kP_i,\qquad F_i=I/2-E_i=I/8+kN_i.
$$

They are positive and each family sums to $I$. They give the following responses on the same two inputs.

| Response to label $i$ | Original $E_i$ | Reflected $F_i$ |
|---|---:|---:|
| On the plane state $P_i/2$ | $3/8$ | $1/8$ |
| On the normal state $N_i$ | $0$ | $1/2$ |
| Plane minus normal | $+3/8$ | $-3/8$ |

For a family $G$, let $C_i(G)=[G_j-G_l,G_j-G_m]$ with the three other indices taken in any order. Write $[A,B]=AB-BA$. Permuting the triple can change the sign, so compare the same order on both sides. For every coefficient list summing to zero, $\sum c_iF_i=-\sum c_iE_i$. Thus all contrast norms, all products of an even number of contrasts and all commutators of two contrasts survive unchanged. In particular,

$$
C_i(F)=C_i(E),\qquad
32C_i(F)^\dagger C_i(F)=32C_i(E)^\dagger C_i(E)=E_i.
$$

The second identity follows from the [previous reconstruction](https://github.com/proteinfoldingengine/WetLabEngine/blob/b44804674b0b7a700c2b0dfb5ae8c80d8b287f4e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/intrinsic-contrast/README.md), rescaled from $P_i$ to $E_i$. Thus the same reconstruction returns $E$ from either input. The reflected family obeys a *different* identity, $F_i=I/2-32C_i(F)^\dagger C_i(F)$.

Both are admissible reports of the same unread channel. The original maps are $L_i(X)=kP_iXP_i$. The reflected maps $T_i(X)=X/8+kN_iXN_i$ sum to the same map because $\sum N_i=4I/3$. This alternative preserves the pair probabilities at every separation, while changing higher probabilities as documented in [#829](https://github.com/proteinfoldingengine/WetLabEngine/pull/829). It does not preserve every signed relationship or the entire four-position law.

## 2. If each effect must be what the other three reconstruct

**Fixed-point theorem.** Let $G_1,\ldots,G_4$ be Hermitian $3\times3$ matrices with $\sum_i G_i=I$. Suppose a single $\lambda>0$ satisfies

$$
G_i=\lambda\,C_i(G)^\dagger C_i(G)\qquad\text{for every }i.
$$

Then $\lambda=32$ and, up to a common unitary transformation and relabeling, $G_i=3P_i/8$. Conversely these four effects satisfy the equation. Positivity follows from the right side. No realness, rank, original embedding, channel, measurement history or pair statistics are assumed. The common normalization and direct equality to the four reconstructions are premises.

### Proof

**Step 1. Expand four arbitrary matrices.** Use the four sign vectors $s$ as names. This is an invertible change of coordinates on the four labels, since $\sum s=0$ and $\sum ss^T=4I$. The three matrices $A_j=\frac14\sum_s s_jG_s$ are unrestricted Hermitian matrices at this step. They give

$$
G_s=I/4+s_1 A_1+s_2 A_2+s_3 A_3.
$$

Use cyclic indices and put $X_j=\mathrm{i}[A_{j+1},A_{j+2}]$. Direct expansion gives $\mathrm{i}C_s=\pm4\sum_j s_jX_j$. Write $\mu=16\lambda$ and $\{A,B\}=AB+BA$. Comparing the four coefficients after squaring, using $s_2s_3=s_1$ and its cyclic versions, yields

$$
\mu\sum_{j=1}^3 X_j^2=I/4,\qquad
A_j=\mu\{X_{j+1},X_{j+2}\}.
$$

**Step 2. Determine the three kernels.** Cyclicity of trace in the commutator definition implies $\operatorname{tr}(A_j X_l)=0$ when $j\ne l$. Substituting the anticommutators gives $\operatorname{tr}(X_j^2 X_l)=0$ for all $j\ne l$. Multiplying the sum-of-squares equation by each traceless $X_l$ and tracing now gives $\operatorname{tr} X_l^3=0$.

None of the $X_j$ vanishes. A zero would force the other two $A$ matrices to vanish and then all three commutators to vanish. Each $X_j$ is a nonzero traceless Hermitian matrix of size three. Its cubic trace is three times its determinant, so its spectrum is $r_j,-r_j,0$ for some $r_j>0$. With a unit kernel vector $u_j$,

$$
X_j^2=r_j^2(I-u_j u_j^\dagger).
$$

It follows that $\sum_j r_j^2 u_j u_j^\dagger$ is a positive scalar times $I$. The square matrix with columns $r_j u_j$ is therefore a scalar times a unitary. The three kernels are orthogonal, the radii equal a common $r$, and $\mu r^2=1/8$.

**Step 3. Determine the phases and scale.** In that kernel basis the mixed trace equations reduce to $-r^2(X_l)_{jj}=0$ for $j\ne l$. The remaining diagonal entries vanish by the kernel equations. Apart from Hermitian conjugates, the only nonzero entries are

$$
x=(X_1)_{23},\qquad y=(X_2)_{31},\qquad z=(X_3)_{12},\qquad
|x|=|y|=|z|=r.
$$

The anticommutators give $(A_1)_{23}=\mu\overline{yz}$ and its cyclic versions, with no other independent entries. The defining commutator for $X_1$ then reads $x=-\mathrm{i}\mu^2 x^2yz$. Hence $xyz=\mathrm{i}/\mu^2$ and $\mu^2r^3=1$. Combining this with $\mu r^2=1/8$ gives $r=1/64$, $\mu=512$ and $\lambda=32$.

The cyclic entries of $A_1,A_2,A_3$ have magnitude $1/8$ and product $-1/512$. A common diagonal unitary makes two entries negative real and the product forces the third to be negative real too. Thus $G_s$ has diagonal $1/4$ and the off-diagonal entries of $-ss^T/8$. This is exactly $(3/8)(I-ss^T/3)$. The identity in section 1 proves the converse.

**Interpretation.** The four effects regenerate one another with one common coefficient. This proves a classification of self-consistent families. It gives no necessity for choosing the direct equality over the reflected equality in section 1.

## 3. A static test of which relationships can be kept

For the original and reflected reports the normalized first outputs from $I/3$ are

$$
\rho_i=4E_i/3=P_i/2,\qquad
\sigma_i=4F_i/3=I/6+N_i/2=2I/3-\rho_i.
$$

There is a simple positivity test. The complementary line of the original state satisfies $I-2\rho_i=N_i$. If the reflected state is substituted **in that same linear relation**, one obtains

$$
I-2\sigma_i=2I/3-N_i,
$$

whose eigenvalue along the normal is $-1/3$. This is not a possible quantum state. The actual $N_i$ remains positive and reconstructible, and $\sigma_i$ itself is a valid full-rank state. The failure concerns substitution in the old relation. In fact, no new matrices need to be named to express the test. For any four states with mean $I/3$,

$$
I-2R_i=\frac34\sum_{j\ne i}R_j-\frac54 R_i.
$$

Thus the original and reflected families agree on every zero-sum contrast norm yet disagree on which linear combinations represent positive operators.

### Five pairwise constraints are sufficient to expose this choice

Let $R_i$ be any four Hermitian trace-one matrices averaging to $I/3$, with the original four roles fixed. For each pair $a,b$ the intersection of their original planes is spanned by $s_c-s_d$ for the two other indices. Both previous families satisfy

$$
(R_a-R_b)(s_c-s_d)=0.
$$

This is an operator equation on a vector, stronger than equality of two expectation values. It is a test of retaining specific original relations. It is not a postulate about all readouts.

**Exact linear result.** Any five of the six constraints already force the whole family to be

$$
R_i(t)=I/3+t(N_i-I/3)
$$

for a single real number $t$. No reality, alignment or rank is assumed at the outset.

To reproduce the rank argument, parameterize $R_i-I/3=\sum_{h=1}^3 (s_i)_h H_h$ with three free traceless Hermitian matrices. Each has two independent diagonal and six real off-diagonal coordinates. For each pair stack the real and imaginary components of the vector equation above. Exact row reduction in [exact.py](exact.py) gives the following nullities over the reals for all 64 subsets.

| Pair equations retained | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Subsets | 1 | 6 | 15 | 20 | 15 | 6 | 1 |
| Free real dimensions for every subset of that size | 24 | 19 | 14 | 9 | 4 | 1 | 1 |

The displayed family belongs to every nullspace, so dimension one proves sufficiency. With four constraints a small perturbation near $I/3$ in another allowed direction remains positive, so positivity alone does not remove the extra freedom.

The eigenvalues of $R_i(t)$ on the line and plane are $(1+2t)/3$ and $(1-t)/3$. States require $-1/2\le t\le1$. Requiring also that $I-2R_i(t)$ remain positive tightens the range to $-1/2\le t\le1/4$. The four cases below show what this restriction excludes.

| State family | $t$ | Contrast strength relative to the original | Least eigenvalue of $I-2R_i(t)$ |
|---|---:|---:|---:|
| Original | $-1/2$ | 1 | 0 |
| Full-strength reflection | $1/2$ | 1 | $-1/3$ |
| Strongest reversal keeping the positive relation | $1/4$ | $1/2$ | 0 |
| Uniform | 0 | 0 | $1/3$ |

Differences scale linearly with $t$. Retaining the norm of even one original pair difference therefore forces $|t|=1/2$. Of those two possibilities only the original preserves the old positive relation. In contrast, every nonzero $t$ reconstructs the same support planes. A commutator of two differences scales as $t^2$ and its squared magnitude as $t^4$. At half strength the unnormalized squared magnitude falls to **one sixteenth**. Renormalizing the support can conceal that loss.

The half-strength example can also be realized with the same unread channel. Mix $L_i$ and $T_i$ with weights $1/4$ and $3/4$ in each label. This gives $R_i(1/4)$ and changes the pair probabilities. The half-strength example does not preserve the full original statistical law.

## 4. Can one physical operation reverse an existing record?

This is a separate conditional question. A single unknown member of the ensemble is available on one qutrit. One common positive trace-preserving linear map $\Lambda$ must work on all four inputs, without a separate copy of the label. The proof allows nonunital maps. The attaining examples are completely positive.

There is a short obstruction to taking all four $\rho_i$ to the corresponding $\sigma_i$. Both ensembles have uniform mean, so a common linear map accomplishing the conversion must send $I$ to $I$. It would then send the positive $N_i=I-2\rho_i$ to $I-2\sigma_i$, with its negative eigenvalue. Here preservation of the positive relation follows from the proposed conversion itself. No separate demand for that relation has been imposed. The converse direction and the best possible approximation follow below.

**Conversion theorem.** An exact common conversion $R_i(t)\mapsto R_i(u)$ for all $i$ exists if and only if $u$ lies between $-t/2$ and $t$, including endpoints, for valid input states.

Put $z=\tfrac14\sum_i\operatorname{tr}(N_i\Lambda(N_i))$. Positivity and trace preservation give $0\le z\le1$. Since $\sum_i N_i=4I/3$, the mean normal weight after the map is

$$
\frac14\sum_i\operatorname{tr}\big[N_i\Lambda(R_i(t))\big]
=\frac{1-t}{3}+tz.
$$

The target mean is $(1+2u)/3$, giving $u=t(3z-1)/2$. The identity attains one endpoint. The other is attained by the [Werner–Holevo channel](https://arxiv.org/abs/quant-ph/0203003) in dimension three, also given explicitly [here](https://arxiv.org/abs/2310.15353),

$$
\Omega(X)=\frac{\operatorname{tr}(X)I-X^T}{2}
=32\sum_i C_i(E)X C_i(E)^\dagger .
$$

The second expression is the raw commutator construction of #830, checked on all nine matrix units. Transposition is taken in the real tetrahedral basis. Since $R_i(t)$ is real symmetric, $\Omega(R_i(t))=R_i(-t/2)$. Convex mixtures with the identity attain every intermediate value. This map is a conversion witness, distinct from the original unread channel $\Phi$.

**Sharp error at full strength.** Use trace distance $D(A,B)=\|A-B\|_1/2$. For either direction between $\rho_i$ and $\sigma_i$, each distance is at least the absolute discrepancy of the normal weight. The preceding average formula gives a mean error at least $1/6+z/2$, thus at least $1/6$. The worst-case error is no smaller. The map $\Omega$ has $z=0$ and gives trace distance exactly $1/6$ for each of the four inputs in either direction. Both optimal errors are therefore exactly **$1/6$**.

This bound concerns converting one pre-existing unknown state. Reconstructing matrices from a full family is a different mathematical task. Choosing the alternative instrument at the outset does not perform such a conversion. No physical operation is required by a stationary collection of relationships.

## Evidence and review status

The fixed-point proof is analytic. [exact.py](exact.py) checks its noncommuting coefficient expansion, complex cyclic products, positive scale solution and converse. It also checks all orderings, all 64 subsets of intersection constraints and the conversion formulas. [check.py](check.py) uses a different basis for the linear rank calculation, a cyclic commutator sum, the [original source](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py), 12 complex coordinate changes, and independent Kraus constructions. The numerical controls illustrate the proofs. The five-of-six threshold was found in the full subset check.

Use Python 3.12, SymPy 1.14 and NumPy 2.3 with assertions enabled. Place the pinned source alongside the scripts and compare output with [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
python3 check.py history_algebra.py
~~~

[Grok’s signed review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8296914512) reproduced and conditionally supported #830. This follow-up awaits separate independent review. No experimental result, physical initiation, adoption or scientific priority is claimed.
