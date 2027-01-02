# What would force the upper rate without an optimization rule?

**R29 Supplement G · Research draft · 2 January 2027, Arizona**  
Aaron Spradlin directed the investigation. GPT developed the proofs and verification code. [Scope](SCOPE.md) · [Exact phase tests](exact.py) · [Reflection identities](reflection.py) · [Real rank test](real_cost.py) · [Archive controls](controls.py) · [Replay](REPLAY.txt)

**The existing calibration does not force attainment.** The [upper-bound argument in #845](https://github.com/proteinfoldingengine/WetLabEngine/blob/dc4d79129c71320555c805d29ec8a800bb7b943b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/distant-rate/README.md) asks which operation could give exactly $131/192$. Here we ask why that value should occur at all. A different phase between two subspaces of the same minimal quantum record leaves every pair probability unchanged and gives $113/192$. It keeps all three qutrit directions available.

**A conditional selection theorem.** The rate $131/192$ does follow without any extremum principle if both of the following hold.

1. Each label has a single Kraus amplitude, so there is no unresolved choice of amplitudes within a label.
2. Joining any three-label block to the reverse of another gives a positive semidefinite matrix of probabilities. This is a necessary condition for representing the joined probabilities as ordinary inner products of the same static records on both sides.

Neither condition follows from calibration, even given the other. The proof in §3 uses no preferred orientation, missing direction, minimum commutator strength, tetrahedral covariance or prescribed three-position rate. It is independent of the general upper-bound proof. Section 5 quantifies how far the first condition can be relaxed under a separate reality condition.

## 1. The information being held fixed

Use the [archived qutrit construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py). Write $s$ for the four sign triples with product $+1$. Let $M(v)$ be symmetric with zero diagonal and entries $(23,31,12)$ equal to $v$. Write $N_s=ss^T/3$, $P_s=I-N_s$, so $M(s)=3N_s-I$. The original maps are $L_s(X)=3P_sXP_s/8$.

Calibration means a single fixed four-label completely positive instrument on this qutrit, no additional persistent memory, and

$$
\rho_*=I/3,\qquad \sum_s\Psi_s=\Phi=\sum_s L_s,\qquad
p(a,b;h)=\frac1{16}+\frac{4\mathbf1_{a=b}-1}{96}(5/6)^{h-1},\quad h=1,2.
$$

For a word $u$, let $\Psi_u$ apply its labels in written order, $B_u=\Psi_u(I)$ and $p(u)=\operatorname{tr}(B_u)/3$. A gap $h$ leaves $h-1$ intervening labels unread. These are algebraic weights on ordered positions. No physical event or previously realized sequence is inferred. Write $G_s=B_s$. The statistic $q$ is the probability of exactly two distinct labels in three consecutive positions.

The original probabilities use one amplitude for each label and admit a static overlap representation. Whether every alternative must have both properties is a distinct question. Supplying the four labeled effects $3P_s/8$ themselves would already specify which directions are missing.

## 2. Three calibrated phases in the same record space

Let $J$ be the four-by-four matrix with all entries $1/4$. The unitary $D(z)=J+z(I_4-J)$ for $|z|=1$ commutes with every permutation of the labels. In fact any matrix commuting with all permutations has constant diagonal and constant off-diagonal entries, so these are all such unitaries up to a common phase. Apply it to the list of native amplitudes, keeping the four label coordinates fixed. The result is

$$
A_s(z)=\frac{2I-zM(s)}{\sqrt{24}}
=\frac{(2+z)P_s+2(1-z)N_s}{\sqrt{24}},\qquad
\Psi_s(X)=A_s(z)X A_s(z)^\dagger .
$$

Unitary mixing preserves the unread map. This describes alternative labeled decompositions, with no need to enact a phase rotation in time. Rotating both the record and the meaning of its labels together would only change coordinates.

**What can a stationary description tell apart?** Form the normalized vector $\Omega_z=\sum_s |s\rangle\otimes\operatorname{vec}(A_s(z))/\sqrt3$. Its two reductions across this split are the normalized Choi matrix of $\Phi$ and

$$
\rho_{\rm rec}=\tfrac23 J+\tfrac19(I_4-J).
$$

Both are independent of $z$. In particular $J=(9\rho_{\rm rec}-I_4)/5$ comes from the existing record spectrum. The rank is four, the minimum for a pure dilation of this channel. For the three phases below each pair of different joint vectors has squared overlap $|2/3+\bar z z'/3|^2=1/3$. The full joint correlations differ. Equality of the reductions does not mean that one fixed joint vector with a fixed readout gives two answers.

The effect and output coincide for each of these normal matrices, with

$$
G_s=I/4+(1-4\Re z)M(s)/24.
$$

Since $\Phi(M(s))=5M(s)/6$, all pair data agree precisely when $(1-4\Re z)^2=9$. On the unit circle this is equivalent to $z^3=1$. No particular nonreal phase was inserted as a selection rule. The three roots exhaust this phase family. We do not assume that every efficient instrument belongs to it.

| Phase | Eigenvalues of the normalized conditional state $4G_s/3$ | $p(sss)$ | $q$ |
|---|---|---:|---:|
| $1$ | $1/2,1/2,0$ | $9/256$ | $131/192$ |
| $e^{2\pi i/3}$ or $e^{-2\pi i/3}$ | $2/3,1/6,1/6$ | $11/256$ | $113/192$ |

Here $3p(sss)=\operatorname{tr}(G_s^3)$ by commutation. Counting the three possible pair agreements gives $q=3/8+3/8+17/48-3\sum_s p(sss)$. In the nonreal cases every $A_s$ is invertible. Every finite product therefore keeps full support from $I/3$. This does not imply norm preservation.

All three cases have the same purity $1/2$ after any first label. The centered outputs change only by an overall sign. For the other three labels $a,b,c$ define $C_s=[G_a-G_b,G_a-G_c]$. Both sign changes cancel, so all three cases have the very same $C_s$, $32C_s^\dagger C_s=3P_s/8$ and $\sum_s\|C_s\|_F^2=3/32$. Even the reconstruction at its original scale leaves the choice open.

## 3. A selection theorem from six-position overlaps

For length-$n$ words $u,v$ let $v^R$ denote reversal and define the real matrix

$$
\mathcal H_n[u,v]=p(uv^R).
$$

Reflection positivity at depth $n$ means $\mathcal H_n\succeq0$. In plain terms, if a real score is assigned to every block, the mean product of the first block's score and the reversed second block's score must be nonnegative for **every** score. Individual probabilities being positive does not guarantee this. A representation by static inner products of the same block vectors implies it immediately. A positive matrix alone need not realize prescribed positive operators on the qutrit.

**Theorem.** Within calibration the following are equivalent.

* The operations are the native planes up to label names.
* Every label has Choi rank one (efficiency) and $\mathcal H_3\succeq0$.

The second statement therefore forces $q=131/192$. Six positions suffice for the general theorem. We do not claim that six are necessary.

### 3.1 Why the reflected form has a sign

Every Kraus matrix belongs to the span of the native planes. Indeed each positive branch Choi matrix is dominated by the total, whose range is the vectorized span of these planes. This is exactly the span of $I,M(e_1),M(e_2),M(e_3)$, so every amplitude is transpose symmetric. Transposing a product reverses the corresponding word while preserving its Frobenius norm. Thus $p(u)=p(u^R)$ for **every** calibrated instrument, including refinements after summation. Also $\Psi_s^*(I)=G_s^T$ and

$$
\mathcal H_n[u,v]=\tfrac13\operatorname{tr}(B_u B_v^T).
$$

For native real amplitudes this is an ordinary positive Gram matrix, proving the forward implication. For general complex amplitudes, the ordinary transpose is essential. The imaginary skew part of a Hermitian matrix contributes a negative squared norm.

### 3.2 Coordinates of every efficient instrument

Write its four amplitudes as $(a_s I+M(b_s))/\sqrt{24}$. In this basis the coefficient columns $(a_s,b_s)^T$ have outer products summing to $\operatorname{diag}(16,4,4,4)$, by comparison with the native columns $(2,-s)^T$. Dividing the first entry by 4 and the last three by 2 gives four orthonormal columns. Thus

$$
|a_s|^2/16+\|b_s\|^2/4=1,\qquad
3|a_s|^2+2\|b_s\|^2=18
$$

where the second equality uses the uniform marginal. Fix each harmless amplitude phase so that $a_s=2$. Then $b_s^\dagger b_t=4\mathbf1_{s=t}-1=s^Tt$. Consequently $b_s=Us$ for a single unitary $U=X+\mathrm iY$ with $X,Y$ real.

For each $s$ write $b=x+\mathrm i y=Us$. With cyclic indices $(i,j,k)$ put

$$
d_i=1-|b_i|^2,\qquad h_i+\mathrm i w_i=b_k\bar b_j,\qquad c=h-2x .
$$

Each of these real triples sums to zero **over labels**, by $\sum_s b_sb_s^\dagger=4I$ and $\sum_s b_s=0$. Thus they are linear functions $Ds,Hs,Ws,Cs$, respectively, since the four signs have just their sum as a linear dependency. Set $O=(4X+H)/3$. The diagonal of $24G_s$ is $6\mathbf1+d$, and its cyclic off-diagonal is $3Os+\mathrm i w$.

The channel acts by $5/6$ on real off-diagonals and $1/2$ on traceless diagonals and imaginary skew parts. This follows by expanding $\sum_s L_s$. In $3p(s,t;h)=\operatorname{tr}(G_t^T\Phi^{h-1}(G_s))$, the two lags separate these two factors. Comparing their coefficients to calibration gives

$$
O^TO=I,\qquad D^TD=2W^TW.
$$

Indeed the real off-diagonal coefficient in $p$ is $(Os)^T(Ot)/96$, and the other coefficient is $s^T(D^TD-2W^TW)t/1728$. Also $U M(s)U^\dagger=b_sb_s^\dagger-I$ has diagonal $-d$ and cyclic off-diagonal $h-\mathrm i w$. Preservation of the Frobenius inner product on this span gives $D^TD+2H^TH+2W^TW=2I$. Hence

$$
H^TH+D^TD=I,\qquad X^TX+Y^TY=I. \tag{1}
$$

### 3.3 Positivity forces one common linear dependence

Let $\mathcal V_n$ be the real span of $B_u$ at length $n$. These spaces are nested by summing over the first label, since $\Phi(I)=I$. The second contains $I$, $G_s$ and $\Phi(G_s)$. Separating the two channel eigenvalues as above and using orthogonality of $O$ shows that it contains every $M(v)$ for real $v$.

Assume $\mathcal H_3\succeq0$. On $\mathcal V_3$ the form $\operatorname{tr}(B B^T)$ is nonnegative. Remove the scalar and real off-diagonal parts from any member, staying inside the span. Its remaining traceless diagonal $f$ and cyclic imaginary entries $r$ obey $\|f\|^2-2\|r\|^2\ge0$. If two such residuals have the same diagonal their difference must vanish. Linearity gives one common map $r=Lf$, extended to all of $\mathbb R^3$ with $L\mathbf1=0$. In particular $W=LD$.

For each amplitude numerator $K=2I+M(b)$, the matrix $KM(e_i)K^\dagger$ lies in $\mathcal V_3$. Let $\Pi=I-\mathbf1\mathbf1^T/3$. Direct multiplication gives its residual

$$
f=2c_i\Pi e_i,\qquad (r_i,r_j,r_k)=(0,-w_k-2y_k,-w_j+2y_j). \tag{2}
$$

These identities between residuals extend linearly from sign labels to any vector $n$ in place of $s$. If $Cn=0$, all three residual diagonals vanish. The three choices of $i$ then give both signs of each $2(Yn)_j$, so $Yn=0$. But $X=O/2-C/6$ gives $Xn=On/2$, contradicting (1) unless $n=0$. Thus $C$ is invertible.

Each $c_i$ is therefore nonzero for at least one label. Equation (2) forces every $L_{ii}=0$. Since $L\mathbf1=0$, write $(Lf)_i=\lambda_i(f_j-f_k)/2$. Comparing the other two entries of (2) gives

$$
Ws=\tfrac12(Cs)\times\lambda,\qquad Y=\tfrac14 M(\lambda)C. \tag{3}
$$

### 3.4 The imaginary part is impossible

If $\lambda\ne0$, (3) and invertibility of $C$ give $\operatorname{rank}W=\operatorname{rank}D=2$. The image of $D$ is the whole traceless plane. Since $W=LD$ and $D^TD=2W^TW$, we have $L^TL=\Pi/2$. Comparing entry $jk$ gives $-\lambda_i^2/4=-1/6$, so all three $\lambda_i^2=2/3$.

Substitute $X=O/2-C/6$ and $H=O+2C/3$ into (1) and eliminate $O^TC+C^TO$. The result is

$$
\tfrac34 I=\tfrac18 D^TD+\tfrac1{12}C^TC+Y^TY.
$$

By (3) and $D^TD=2W^TW$ the right side is $C^T\operatorname{diag}(1/12+(\lambda_j^2+\lambda_k^2)/8)_i C=C^TC/4$. Hence $C^TC=3I$. But then $D^TD=C^T(\|\lambda\|^2 I-\lambda\lambda^T)C/2$ has eigenvalues $3,3,0$, contradicting $D^TD\preceq I$ from (1).

Thus $\lambda=0$ and $Y=W=D=0$. Each $b$ is a real sign triple. Since $h=(\prod b_i)b$ and $\|4b+h\|^2=27$, its sign product is $-1$. The four $b$ are distinct, so the amplitudes are exactly the native planes up to a permutation. This completes the proof.

## 4. How to separate the two conditions

The nonreal phases in §2 are efficient. Their equal mixture at each label is the real operation $F_s(X)=X/8+3N_s X N_s/8$ of [#829](https://github.com/proteinfoldingengine/WetLabEngine/pull/829). It has Choi rank two per label, admits ordinary Gram matrices at every depth and gives $113/192$. More generally put

$$
\Psi_s^{(t)}(X)=F_s(X)+\frac{\mathrm i\sqrt3\,t}{8}[N_s,X],\qquad -1\le t\le1.
$$

These are the mixtures with weights $(1+t)/2,(1-t)/2$ of the two conjugate alternatives, starting with $z=e^{-2\pi\mathrm i/3}$. The same map is used at every position. Conjugating the entire calculation replaces $t$ by $-t$ and preserves every word probability. All outputs and effects equal $(I+3N_s)/8$. Even the complete three-position law is independent of $t$, since one interior commutator between real symmetric matrices contributes zero trace against the final effect.

**Four positions distinguish the magnitude.** Expanding the two interior maps gives

$$
p_t(abcd)-p_0(abcd)=-\frac{9t^2}{4096}
\operatorname{tr}([N_d,N_c][N_b,N_a]).
$$

Summing over all 12 ordered choices of distinct A and B gives

$$
p_t(\mathrm{ABAB})=\frac{197+24t^2}{4608},\qquad
p_t(\mathrm{ABBA})=\frac{201-24t^2}{4608}.
$$

The first changes by $1/192$ between the equal mixture and either efficient alternative. This distinguishes models within the lower-rate family. It is separate from distinguishing $113/192$ from $131/192$, for which three positions suffice.

A direct positivity witness uses any three distinct labels $0,1,2$ and the coordinate vectors of ordered pairs. For $x=e_{01}-e_{10}+e_{12}-e_{21}+e_{20}-e_{02}$ the preceding four-position law yields

$$
x^T\mathcal H_2 x=-t^2/96.
$$

The value at zero vanishes by substitution of $F$. Thus each $t\ne0$ violates reflection positivity at depth two and hence at depth three by nesting. Ordinary reversal symmetry survives.

**Completeness for the specified reversed outputs at the lower rate.** Fix $G_s=(I+3N_s)/8$. For any compatible Kraus list $A_{sr}$ the effect equals $G_s$, so

$$
\operatorname{tr}(G_s^3)-\operatorname{tr}(G_s\Psi_s(G_s))
=\tfrac12\sum_r\|[G_s,A_{sr}]\|_F^2 .
$$

Combining this with the pair count gives $q\ge113/192$. Equality requires every amplitude to commute with its $N_s$. In the symmetric equal-diagonal span, this means $A_{sr}=(a_{sr} I+c_{sr}M(s))/\sqrt{24}$, since commutation with $M(s)$ requires the off-diagonal vector to be parallel to $s$. The channel sum gives $\sum_s(\sum_r|c_{sr}|^2)ss^T=4I$. Comparing the trace and three off-diagonals gives $\sum_r|c_{sr}|^2=1$ for each label. The marginals give $\sum_r|a_{sr}|^2=4$. The cross block of the channel sum makes $\alpha_s=\sum_r c_{sr}\bar a_{sr}$ constant, since $\sum_s\alpha_s s=0$. The output fixes $\Re\alpha_s=1$ and positivity gives $|\alpha_s|\le2$. Thus $\alpha_s=1+\mathrm i\sqrt3\,t$ and the displayed family exhausts this case. No symmetry assumption is needed. This argument does not assert a universal lower bound under unrestricted calibration.

## 5. How many amplitudes are needed if the operations respect conjugation?

Here impose a separate restriction $\Psi_s(\bar X)=\overline{\Psi_s(X)}$ for each label in the original real basis. This is stronger than word reversal. It means each branch Choi matrix is real and can be factored with real columns. Define $m$ as the sum of the four Choi ranks. It counts the fewest Kraus amplitudes with separate label slots. Equivalently it is the minimum environment dimension for an isometric dilation with mutually orthogonal projective label sectors, by taking a basis in each sector or constructing that dilation from minimal lists. It does not count persistent memory or require a general measurement on the unread environment to be projective.

**Sharp threshold under this restriction.** If $m\le6$, the plane rule is forced. A full-support real alternative exists with $m=7$. The complex alternatives of §2 already work at $m=4$ when the restriction is removed.

Write $W_s$ for the real sum of outer products of the coefficient columns $(a,b)^T$ of $(aI+M(b))/\sqrt{24}$. As in §3 their total is $W_*=\operatorname{diag}(16,4,4,4)$. Real outputs have no imaginary part, so the two lag equations force uniform diagonals and $G_s=I/4+M(v_s)/8$ with $v_s^Tv_t=4\mathbf1_{s=t}-1$. Thus each coefficient matrix has form

$$
W=\begin{pmatrix}6-2w&z^T\\ z&wI+M(h)\end{pmatrix},
\qquad 2z+h=3v.
$$

In a rank-one branch take $a=\sqrt{6-2w}$ and $b=\sqrt w\,\epsilon$ for a sign triple $\epsilon$. Domination by $W_*$ gives $(6-2w)/16+3w/4\le1$, hence $0<w\le1$. The contrast length gives

$$
2\sqrt{w(6-2w)}+(\prod\epsilon_i)w=3 .
$$

Squaring leaves $w=1$ for negative product and $w=1/3$ for positive product. These are the native plane or the single amplitude $(I+N_s)/\sqrt8$ with column $(4,s)^T/\sqrt3$ and $v=s$.

One plane forces the others. Change signs to put that plane at $\mathbf1$. The total after its removal kills $(1,-2,-2,-2)^T$. Each remaining positive term kills this vector too, giving $z=2B\mathbf1$ and $6-2w=4\mathbf1^TB\mathbf1$ for $B=wI+M(h)$. The pair Gram gives $\mathbf1^Tv=1$, so $3=6-2w+((6-2w)/4-3w)/2$. Hence $w=1$, $\sum h_i=-1$, $z=-2h$ and $v=-h$. Positivity gives $|h_i|\le1$ and the norm forces equality throughout. The determinant of $B$ forces positive sign product for $h$, yielding another plane.

Without planes, $m\le6$ requires at least two rank-one branches. Three are impossible because their columns whitened by $W_*^{-1/2}$ have Gram diagonal $7/12$ and off-diagonal $1/4$, with eigenvalue $13/12>1$. This leaves ranks $(1,1,2,2)$. By tetrahedral relabeling fix the two single columns at $(1,1,1),(1,-1,-1)$. The pair Gram then fixes the remaining contrasts to $s=(-1,1,-1)$ and $t=(-1,-1,1)$ in some order, by their two projections and length. Put $A=2W_s$ and

$$
P=2(W_s+W_t)=\tfrac13
\begin{pmatrix}32&-16&0&0\\-16&20&0&0\\0&0&20&-4\\0&0&-4&20\end{pmatrix}\succ0 .
$$

If both residual terms have rank two, $P^{-1/2}AP^{-1/2}$ and its complement each have rank two, so the former is a projection. Write $x=w-5/3$, $y=h_1+1/3$, $v=h_2-h_3$ in the formula for $W_s$, and $E=AP^{-1}A-A$. With indices starting at zero the trace gives $0=\operatorname{tr}(P^{-1}A)-2=x/2-y/8$. Substitute $y=4x$. Direct multiplication yields

$$
0=E_{02}-E_{03}=x(39v-90)/8,\qquad
0=E_{12}-E_{13}=x(60v-72)/32 .
$$

Thus $x=y=0$. But now $0=E_{11}-4E_{00}=3v$ and $0=E_{11}+2E_{01}=(v-1)(v-2)/2$, a contradiction.

For attainment at seven keep the first two single columns, use $F_s$ from §4 and take the remainder

$$
W_t=\tfrac13\begin{pmatrix}4&-5&-3&3\\-5&7&3&-3\\-3&3&7&1\\3&-3&1&7\end{pmatrix}.
$$

Its leading principal minors are $4/3,1/3,4/9,0$, proving positivity and rank three by the Schur complement. All four outputs are the reversed positive definite ones, giving all the pair laws and preserving full support from every positive definite input. The ranks are $1,1,2,3$ and direct expansion gives $q=343/576$.

## 6. Interpretation and replay

There is a precise distinction between what the original construction **has** and what the shared data **require**. In the archived model each label has one amplitude and the reflected block weights are static overlaps. Section 3 proves these properties together suffice to select the original model. Sections 2 and 4 show that even preserving either property together with all pair laws, commutators and the reconstructed planes leaves a lower-rate choice. Imposing both on all alternatives would add information. No step establishes a physical first event, an empirical rate, a general principle of maximization or a priority claim.

A narrower open question is whether positivity for the four-position matrix $\mathcal H_2$ already suffices with efficiency and calibration. The short witness in §4 handles the phase family. The general argument in §3 uses $\mathcal V_3$ to include the responses to all three independent off-diagonal matrices. Reducing that depth requires a separate argument.

Use Python 3.12, SymPy 1.14 and NumPy 2.3 with assertions enabled. Place the [pinned history_algebra.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) beside the scripts. Its SHA-256 is checked before import. Compare combined standard output to [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
python3 reflection.py
python3 real_cost.py
OPENBLAS_NUM_THREADS=1 python3 controls.py history_algebra.py
~~~

The symbolic scripts check the examples, response indices, norm elimination, rank calculations and every word through length four for the mixtures. The numerical script propagates 4,096 length-six words per model, checks both presentations of the reflected matrix and tests pairs through lag 12. A fifth, nonnormal numerical control tests the code outside the three scalar phases. It is not used for an exact existence or classification claim. These checks supplement the proofs. This work is exploratory and awaits independent review. The adopted R29 text is unchanged.
