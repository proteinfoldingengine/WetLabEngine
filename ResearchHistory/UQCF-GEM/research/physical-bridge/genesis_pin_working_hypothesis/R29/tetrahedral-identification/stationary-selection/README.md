# Does the stationary geometry select 68.23%?

**Follow-up to [R29 Supplement G](../README.md) · 1 January 2027, Arizona.** Aaron Spradlin directed the research. GPT carried out this analysis. [Verification scope](SCOPE.md) · [Replay](REPLAY.txt) · [Grok’s review of the preceding work](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8295822033). These extensions have separate evidence and await independent review.

**No.** The four planes determine their normals. They leave open whether each label favors input in the corresponding plane or along its normal. Even the full symmetry of the tetrahedron, every two-position distribution, and the rank of the matrix of static overlaps leave this choice open.

The prediction concerns the probability $q$ that **exactly two of three labels agree**. All entries below are theoretical. Each model has the same uniform stationary state, unread channel, plane geometry and two-position probabilities at every separation.

| Model | Rank after the first label | Rank of the static Gram matrix | $q$ |
|---|---:|---:|---:|
| Plane operation | 2 | 6 | $131/192$ = 68.22917% |
| Real alternative | 3 | 4 | $113/192$ = 58.85417% |
| Real alternative with the original Gram rank | 3 | 6 | $229/384$ = 59.63542% |

Two further results change how to interpret the earlier test.

1. **If each output respects its own plane and normal**, a strict gap separates the two possibilities. Every full-support model in that class has a rate between approximately 58.85417% and 60.06826%. The only other possibility is the original plane instrument. Section 2 gives exact endpoints.
2. **If that condition is omitted**, complex full-support refinements can approach the plane model arbitrarily closely while preserving all pair data exactly. One gives 68.22669%. It agrees with the displayed 68.23% after rounding. This does not establish equality to the exact fraction $131/192$.

## 1. What counts as the same geometry?

Use the four sign vectors $v_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$, normals $n_i=v_i/\sqrt3$, and complementary projectors $N_i=n_i n_i^T$, $P_i=I-N_i$. The original three-level quantum system starts in $\rho_*=I/3$. Put $k=3/8$. The plane instrument and its unread channel are

$$
L_i(X)=kP_iXP_i,\qquad
\Phi(X)=\sum_i L_i(X)=X/2+k\sum_i N_iXN_i.
$$

Each comparison uses these very same matrices. We distinguish their geometric relationships from a rule for assigning weights to them. If one stipulates that the reported effect is $kP_i$, then the missing direction is already stipulated. If one stipulates the exact G2 compression $P_bP_aP_b$ and its pairing, the desired table follows by substitution. The question is whether those stipulations are forced.

### Counterexample using only static intersections

For unequal $a,b$, let $U_{ab}$ project onto the intersection of the two original planes. G2 uses $C_{aa}=P_a$, $C_{ab}=(P_b+8U_{ab})/9$. Keep the same roles, pairing and uniform state. Instead form

$$
C'_{aa}=(7I+87N_a)/54,\qquad
C'_{ab}=(-10I+57N_a+69N_b+24U_{ab})/108\quad(a\ne b).
$$

For either choice $H=C,C'$ take

$$
p(a,b,c,d)=k^4\operatorname{tr}(\rho_* H_{ab}H_{dc}).
$$

Both are positive, normalized laws. This definition involves only static matrices. There is no outcome history, interaction sequence, external reference, phase or extra carrier. The constants exhibit a second permitted weighting. They are not proposed as new physical laws.

The matrix indexed by $ab,dc$ is a Gram matrix of rank six in both cases. It has ten zero eigenvalues. Its remaining eigenvalues, with multiplicities one, three and two respectively, are

| Weighting | One | Three | Two |
|---|---:|---:|---:|
| Original | $13/192$ | $7/384$ | $1/192$ |
| Alternative | $13/192$ | $179/9216$ | $1/3072$ |

Thus rank and multiplicities coincide. The spectra and complete four-position probabilities differ. Both respect label permutations, tetrahedral rotations and reflections, and reversal. The geometry determines the available intersections but permits both weightings.

### Why the alternative also works as a quantum instrument

Consider the two real self-adjoint completely positive maps below for each label,

$$
T_i(X)=k(X/3+N_iXN_i),\qquad
R_i(X)=k\left[\frac{X}{24}+\frac12(N_i+I/2)X(N_i+I/2)
+\frac18\sum_jN_j X N_j\right].
$$

Since $\sum_i N_i=4I/3$, each family sums to exactly $\Phi$. Both have identical effect and output on $I$,

$$
F_i=T_i(I)=R_i(I)=I/8+3N_i/8=I/2-kP_i.
$$

For every positive input $X$, $T_i(X)\succeq X/8$ and $R_i(X)\succeq X/64$. Consequently each finite conditional output from $I/3$ is strictly positive. Even the hidden factors of $R_i$ can all be chosen positive definite. In its brackets replace $X/24$ by $X/96$ and every $N_j$ in the last sum by $N_j+I/12$. Expansion gives the identical map. This requires no added persistent memory. The complex one-operator rival of G3 remains available if one operator per label is required.

For $R_i$, direct expansion gives $R_b(F_a)/k^2=C'_{ab}$. For unequal indices use $N_aN_b+N_bN_a=N_a+N_b+(8/9)(U_{ab}-I)$. For $T_i$, the corresponding static matrices are $I/9+N_a/3+(\operatorname{tr}(N_aN_b)+1/3)N_b$. Self-adjointness converts the four-position probabilities into the displayed Gram pairing. The rank-six example shares the original rank even though its conditional states occupy three dimensions.

Put $B_i=kP_i-I/4$. The unnormalized outputs on $I$ are $I/4+B_i$ or $I/4-B_i$. Because the $B_i$ are traceless and $\Phi(B_i)=5B_i/6$, the signs cancel in every two-position law,

$$
p(a,b;h)=\frac1{16}+\frac13(5/6)^{h-1}\operatorname{tr}(B_aB_b),\qquad h\ge1.
$$

The repeated probabilities $p(iii)$ are $9/256,11/256,65/1536$ respectively in the order of the opening table. To obtain $q$, add the three pair agreements and subtract three times the probability that all labels agree,

$$
q=3/8+3/8+17/48-3\sum_i p(iii).
$$

This disproves necessity even with strong geometric and statistical restrictions. No assumption about a physical first event is needed for the counterexample.

## 2. A sharp separation if the outputs respect the existing planes

**Additional premise for this section only.** Take an arbitrary fixed four-label instrument $\Psi_i$ on this qutrit, with $\sum_i\Psi_i=\Phi$, initial state $I/3$, no extra memory, and the exact pair laws at separations one and two. Allow several complex Kraus operators per label. Match the labels bijectively to the original four normals, and require

$$
[F_i,N_i]=0,\qquad F_i=\Psi_i(I).
$$

In words, each first output has no coherence between its designated normal and its plane. Full symmetry under the tetrahedral permutations implies this condition, since the permutations fixing a normal have no common fixed vector in its plane. We do not otherwise assume symmetry or real outputs.

**Conclusion.** Exactly the following values of $q$ occur,

$$
\boxed{\displaystyle q\in
\left[\frac{113}{192},\frac{91+4\sqrt{37}}{192}\right]
\ \cup\ \left\{\frac{131}{192}\right\}.}
$$

The interval contains only full-support instruments. The isolated point forces the original plane operations. The open gap is about **8.161 percentage points**. This result assumes exact calibration. A rate in the gap would contradict the joint premises.

### Why there are just two choices of first outputs

Write $\Psi_i(X)=\sum_\ell A_{i\ell}X A_{i\ell}^\dagger$. The range argument of [G1](../README.md) puts every Kraus matrix in the complex span of the $P_i$, hence each is transpose-symmetric with equal diagonals. In particular the effect is $F_i^T$. The pair marginals imply $\operatorname{tr}F_i=3/4$. Decompose

$$
F_i=I/4+O_i+D_i+\mathrm{i}A_i,
$$

where $O_i$ is real symmetric with zero diagonal, $D_i$ is real traceless diagonal and $A_i$ is real skew-symmetric. Here $A_i$ without a second subscript denotes a skew part only. The last two subspaces have channel eigenvalue $1/2$, while $O_i$ has eigenvalue $5/6$. Substitution into $3p(a,b;h)=\operatorname{tr}(F_b^T\Phi^{h-1}(F_a))$ at $h=1,2$ yields

$$
\operatorname{Gram}(O)=\operatorname{Gram}(B),\qquad
\operatorname{Gram}(D)=\operatorname{Gram}(A)
$$

using real Frobenius products. The minus sign on the skew contribution follows from transposition in the probability formula.

Commutation gives $A_i n_i=0$. Thus the axial vector of each skew matrix is $\lambda_i n_i$. Since $\sum_i F_i=I$, these vectors sum to zero. The sole relation among the four signed normals is their sum, so all coefficients coincide. A nonzero common coefficient gives a Gram matrix of rank three, impossible for the diagonal terms in their two-dimensional traceless space. Hence both $A_i$ and $D_i$ vanish.

In coordinates with signs changed by $\operatorname{diag}(v_i)$, the remaining $O_i$ is symmetric, zero on the diagonal, and has equal row sums because $(1,1,1)$ is an eigenvector. Its three off-diagonal entries must be equal. The norm and cross products now force $O_i=B_i$ for all labels or $O_i=-B_i$ for all labels.

In the first case $F_i=kP_i$. Each $A_{i\ell}$ must kill $n_i$ because $F_i=\sum_\ell A_{i\ell}A_{i\ell}^\dagger$ and the matrices are symmetric. A symmetric equal-diagonal matrix killing that vector is proportional to $P_i$ by the same row-sum argument. The total weight is $k$, giving the original operations.

### Why the other choice cannot exceed 60.06826%

For the other sign $F_i=I/8+kN_i$. Let $S_1,S_2,S_3$ be symmetric matrices with ones in the off-diagonal pair $23,31,12$ respectively and zero elsewhere. In each label's signed coordinates write

$$
\sqrt{24}\,\operatorname{diag}(v_i) A_{i\ell}\operatorname{diag}(v_i)
=dI+\sum_j x_j S_j,\quad m=(x_1+x_2+x_3)/3,\quad y=x-m\mathbf1 .
$$

Sum below over all labels and hidden operators, and define $u=\sum\|y\|^2$. In the basis $I,S_1,S_2,S_3$, equality of channel Choi matrices fixes the diagonal coefficient sums. The original coefficients are $2,-1,-1,-1$ in each signed frame. Sign changes preserve squared magnitudes. Hence

$$
\sum|d|^2=16,\qquad \sum\|x\|^2=12,\qquad \sum|m|^2=4-u/3.
$$

Acting on $\mathbf1$ gives $(d+2m)\mathbf1-y$. The total normal weight is $\sum_i n_i^T F_i n_i=2$. Thus

$$
48=\sum\big(|d+2m|^2+\|y\|^2/3\big),\qquad
\operatorname{Re}\sum\bar d\,m=4+u/4.
$$

Cauchy–Schwarz gives $(4+u/4)^2\le16(4-u/3)$, so $0\le u\le(32\sqrt{37}-176)/3$.

Finally, $3p(iii)=\operatorname{tr}(F_i\Psi_i(F_i))$. In a real eigenbasis of $F_i$, the weights $\sum_\ell |(A_{i\ell})_{ab}|^2$ are symmetric and have row sums equal to its eigenvalues. The difference from $\operatorname{tr}F_i^3$ is the sum over unordered pairs of the weight times the squared eigenvalue gap. Only the normal-to-plane terms contribute. Their total weight for label $i$ is $\sum_\ell\|y_{i\ell}\|^2/72$, and the gap is $3/8$. Therefore

$$
p(iii)=11/256-\sum_\ell\|y_{i\ell}\|^2/1536,\qquad
q=113/192+u/512.
$$

**Attainment.** In each signed frame take the same positive coefficient matrix for $d,x_1,x_2,x_3$,

$$
G=\begin{pmatrix}
4&b&b&b\\ b&1&t&t\\ b&t&1&t\\ b&t&t&1
\end{pmatrix},\qquad b=1+u/16,\quad t=1-u/8 .
$$

For basis matrices $H=(I,S_1,S_2,S_3)$ this gives the map $\sum_{ab} G_{ab} H_a X H_b/24$ in that frame. The two transverse eigenvalues are $1-t$ and the remaining block has determinant $4(1+2t)-3b^2=-(3u^2+352u-2304)/256$. Positivity holds throughout exactly the stated range. Transform back by the signs. The cross terms cancel upon summing labels, giving the original channel. The outputs have diagonal $1/4$ and signed off-diagonals $(2b+t)/24=1/8$. At $u=0$ and $u=4$ these maps are $T_i$ and $R_i$ from section 1.

**What one additional relationship would decide.** Within this class, the response of label $i$ on the normalized plane $P_i/2$ is either $3/8$ or $1/8$. The uniform response is $1/4$. Knowing only whether the first response exceeds the uniform one would decide the branch. Equivalently, on the normal $N_i$ the responses are zero and $1/2$. These are possible diagnostic comparisons using already specified matrices. The sign of the response is extra information, and assuming it would select the answer.

**A test for this class only.** In the ideal two-way comparison, use 768 independent triples, resetting to $I/3$ before each. Predict the plane operation when at least 494 triples have exactly two equal labels. The model error for the plane law is 0.954%. The largest error over the entire aligned full-support interval is 0.857%, attained at its upper endpoint by monotonicity of the binomial upper tail. For 512 trials, a threshold of 329 instead gives 2.487% and 2.876%. These thresholds minimize the larger of the two errors among deterministic upper-tail count rules for the stated sample sizes. The previous G4 calculation compared only two fixed instruments. This follow-up design was developed after the scope record. Its calculations assume independent resets and the exact class premises. These are theoretical errors conditional on the stated models. Check calibration and alignment separately and allow both proposed explanations to fail.

## 3. Why the separation needs its stated premise

This exploratory extension was developed after the [verification scope](SCOPE.md). It strengthens the nearby-instrument control of Supplement G by preserving the exact pair laws even as the full-support alternatives approach the original law.

**Construction.** Let $s$ range over $-v_i$ and let $M(z)$ be the Hermitian zero-diagonal matrix with entries $z_1,z_2,z_3$ at $23,31,12$. Set $K=(2I,S_1,S_2,S_3)/\sqrt6$. These four Kraus operators realize $\Phi$. For each label choose a Hermitian coefficient block $B_s$ and put

$$
\Psi_s(X)=\sum_{ab}(B_s)_{ab}K_a X K_b^\dagger .
$$

If the blocks are positive and sum to identity these are completely positive refinements. For real parameter $e$ define $Zx=(1,1,0)\times x$ and $R=(I+eZ/2)(I-eZ/2)^{-1}$. The latter is orthogonal. For $s=(a,b,c)^T$ define

$$
t=Rs,\quad z=3Zs/10,\quad D_1=\operatorname{diag}(s)z,\quad
D=D_1 e-e^2c(1,1,-2)^T/12 .
$$

For any traceless vector $d$ put

$$
U(d)=(d_1-d_2+\sqrt3d_3,\ d_2-d_1+\sqrt3d_3,\ 0)^T/\sqrt8.
$$

Define $w_s=2s\times U(D_1)/3$, $\bar w=\sum_s w_s/4$, $\psi_s=w_s-s(s^T\bar w)$ and

$$
h=-s/4+ez/2+e^2(a/2-b/6,\ b/2-a/6,\ c/4)^T,
\qquad v=3t/16-h/4+\mathrm{i}e\psi_s/2 .
$$

Use the following block, with $\alpha=1/4-e^2c/24$,

$$
B_s=\begin{pmatrix}\alpha & v^\dagger\\v&C\end{pmatrix},
\qquad C=(1/4+e^2c/12)I+\operatorname{diag}(D)+M(h+\mathrm{i}U(D)).
$$

The sign identities $\sum s=0$ and $\sum ss^T=4I$ give $\sum B_s=I_4$. At zero these blocks are projectors onto $(1,s)^T/2$, recovering the plane operations. For sufficiently small nonzero $e$ every block is positive definite. Specifically $\alpha>0$ near zero and $C-vv^\dagger/\alpha=e^2 L_s+O(e^3)$. Expansion gives the leading principal minors of $L_s$ below.

| $c$ | First | Second | Third |
|---|---:|---:|---:|
| $-1$ | $-13/600+2\sqrt3/25$ | $-7/120+\sqrt3/25$ | $-143/9600+11\sqrt3/1200$ |
| $+1$ | $19/60+2\sqrt3/25$ | $23/240+\sqrt3/25$ | $-1181/115200+29\sqrt3/2400$ |

Each is strictly positive. The Schur complement criterion proves positivity in a punctured neighborhood of zero. Since each block dominates a positive multiple of $I_4$, every map dominates a positive multiple of $\Phi$ on positive inputs. All finite outputs from the uniform state have full support.

The first output is

$$
F_s=I/4+M(t)/8-[\operatorname{diag}(D)+M(\mathrm{i}U(D))]/6 .
$$

In the transposed trace pairing of section 2, the two terms inside the brackets cancel in all mutual products because $2U(d)^TU(d')=d^T d'$ on traceless vectors. Their mutual pairing with every real off-diagonal part vanishes. They both transform under $\Phi$ with factor $1/2$, so this cancellation persists at every separation. Orthogonality of $R$ preserves all other pair coefficients exactly. These outputs need not commute with the supplied normals.

**Consequence.** Every fixed finite probability table tends continuously to the plane table. Exact expansion gives

$$
131/192-q(e)=(1189/4800)e^2+O(e^4).
$$

At $e=1/100$ we also checked strict positivity and failure of alignment directly using exact arithmetic. The full-support prediction is $q=0.682266899446887\ldots$, compared with $0.682291666666667\ldots$ for the plane law. Both round to **68.23%**. The example does not settle whether the exact unrounded scalar $131/192$ alone can be attained at full rank without alignment. It does show why a fixed experimental resolution is insufficient in the larger class, even with perfect pair calibration. It preserves neither the full four-position law nor the plane alignment premise of section 2.

## 4. Verification and interpretation

- [verify.py](verify.py) checks rational static weights, spectra, all 24 relabelings, the six pair marginals, all nine operator units, the analytic coefficient family, and controls outside its allowed interval.
- [unaligned.py](unaligned.py) expands the complex construction symbolically, checks its Schur coefficients, all pair identities and the exact deviation of $q$.
- [crosscheck.py](crosscheck.py) uses the [archived history_algebra.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) for the original instrument. It independently propagates the real rivals, matches the digest of all 341 triples of weights and diagonalizes the complex coefficient blocks to check pair probabilities through separation eight and triple frequencies at four parameter values.

Reproduce with Python 3.12, SymPy 1.14 and NumPy 2.3, with assertions enabled. Place the pinned source beside the scripts and compare output with [REPLAY.txt](REPLAY.txt).

~~~sh
python3 verify.py
python3 unaligned.py
python3 crosscheck.py history_algebra.py
~~~

The counterexample concerns what the geometry requires. The conditional interval concerns what calibrated implementations permit. The earlier [Grok verdict](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8295822033) covers Supplement G only. No physical execution, experiment, new physical law or priority claim follows here.
