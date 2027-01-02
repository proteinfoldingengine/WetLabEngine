# How much can the three-position prediction change at fixed stationary outputs?

**R29 Supplement G · Draft follow-up · 1 January 2027, Arizona**  
Aaron Spradlin directed the investigation. GPT developed the proofs and verification code. [Scope](SCOPE.md) · [Algebra](exact.py) · [Construction](family.py) · [Enumeration](check.py) · [Replay](REPLAY.txt)

The target is the probability $q_0=131/192$ of exactly two distinct labels among three successive positions. We ask whether a rule that keeps all quantum directions available can match this fraction exactly. No commutator minimum or missing direction is assumed.

**A nearby competitor cannot match it.** Section 2 gives an explicit neighborhood. Even outside it, any competing exact match must exceed the minimum strength $T_0=3/32$ by a positive amount bounded away from zero, using the earlier minimum theorem. The size of that strength threshold and the existence of a distant match remain open.

**The full stationary outputs still leave a range of predictions.** We find the sharp limiting range of the loss in $q$ per unit increase in $T$. For calibrated instruments approaching the original planes, the set of accumulation points is exactly

$$
\boxed{\frac{q_0-q}{T-T_0}\ \longrightarrow\ c,\qquad
c\in\left[\frac{21}{4}-\frac{3\sqrt3}{8},\ \frac{51}{8}\right]
=[4.60048\ldots,6.375].}
$$

This describes limits over all approaches. An individual sequence need not converge. A single path of stationary outputs realizes the entire interval by varying the operations at those same outputs. The endpoints are limiting slopes. At a finite offset, higher-order terms also contribute.

| Rule | Rank after one label | $T$ | $100q$ |
|---|---:|---:|---:|
| Original planes | 2 | 0.093750000000 | 68.22916667 |
| Section 5, weight $1/4$ | 3 | 0.093754002027 | 68.22714936 |
| Section 5, weight $3/4$ | 3 | 0.093754002027 | 68.22679446 |

The two new examples have exactly the same four outputs and effects. All three rows have the same unread channel and labeled pair probabilities at every separation. All round to **68.23%**. The two new rates differ in exact arithmetic. Every finite word from the uniform input leaves full rank in both examples.

The extra quantity in the leading prediction is the weight each operation returns to its original excluded line when fed that line. Section 3 defines this quantity as a contraction of the existing maps. Its evaluation does not posit an actual preparation or an interaction. None of the results selects a physical process.

## 1. Model and notation

Use the [archived planes](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py). A native sign $s$ has entries $\pm1$ of product $+1$. Put $n_s=s/\sqrt3$, $N_s=n_sn_s^T$, $P_s=I-N_s$, $k=3/8$. The original operations are $L_s(X)=kP_sXP_s$. Calibration means one fixed four-label qutrit instrument $\Psi_i$ with arbitrary complex Kraus multiplicities and no additional persistent memory. We fix

$$
\rho_*=I/3,\qquad \sum_i\Psi_i=\Phi=\sum_s L_s,\qquad
p(i,j;h)=\frac1{16}+\frac{4\mathbf1_{i=j}-1}{96}(5/6)^{h-1}
\quad (h=1,2).
$$

Here $h=1$ is adjacent. Write $G_i=\Psi_i(I)$ and $F_i=24G_i$. The strength is $T=\sum_i\|[G_j-G_l,G_j-G_m]\|_F^2$ where $j,l,m$ are the three other labels. We use ordinary transpose $T$ as a superscript and $\dagger$ for adjoint.

For real $y$ let $M(y)$ be symmetric with diagonal zero and entries $(23,31,12)$ equal to $y$. Its complex-linear extension describes Kraus matrices. The notation $[u]_\times v=u\times v$ fixes the skew sign. As in [#837](https://github.com/proteinfoldingengine/WetLabEngine/pull/837), the range of each positive branch Choi matrix is contained in the range for $\Phi$. Thus the Kraus matrices have the form $B_{ir}/\sqrt{24}$ with $B_{ir}=d_{ir}I+M(b_{ir})$. Comparison with the native columns $(2,-s)^T$ gives

$$
\sum_{ir} c_{ir} c_{ir}^\dagger=\operatorname{diag}(16,4,4,4),\qquad c_{ir}=(d_{ir},b_{ir,1},b_{ir,2},b_{ir,3})^T
$$

where each term denotes the coefficient column times its conjugate row. The Kraus matrices are transpose symmetric so the effect is $G_i^T$. The marginal fixes $\operatorname{tr}F_i=18$. Expand

$$
F_i=6I-3M(y_i)+\operatorname{diag}d_i+\mathrm i[\eta_i]_\times,
\qquad \mathbf1^T d_i=0.
$$

The vector $d_i$ here is distinct from the scalar coefficient $d_{ir}$. The channel acts by $5/6$ on the real off-diagonal subspace and $1/2$ on the traceless diagonal and imaginary skew subspaces. In $3p(i,j;h)=\operatorname{tr}(G_j^T\Phi^{h-1}(G_i))$ the imaginary skew contribution has negative sign. Solving the two separations yields

$$
y_i^T y_j=4\mathbf1_{i=j}-1,\qquad d_i^T d_j=2\eta_i^T\eta_j .
$$

Each family sums to zero. The same equations give every pair lag. Labeling the tetrahedron by $s$ gives $y_s=Os$ for some orthogonal $O$. In section 2 the nearest native labels are automatically distinct if all four distances are at most $3/8$, since the $y_i$ have mutual distance $\sqrt8$.

Summing the three pair agreement probabilities counts a constant triple three times and an exactly-two triple once. Hence

$$
q=\frac34+\frac{17}{48}-\sum_i\operatorname{tr}(G_i^T\Psi_i(G_i)).
$$

The native sum is $8k^3$. This gives $q_0$. The four face brackets give $T_0$.

## 2. An explicit region where the exact rate identifies the operations

Set $\rho_s=\|Os-s\|^2=n_s^TF_sn_s$ and $\rho=\sum_s\rho_s=4\|O-I\|_F^2$. If $\sqrt{\rho_s}\le3/8$ for all four labels then

$$
\boxed{q_0-q\ge\frac{3}{2048}\rho.}
$$

At $\rho=0$ the operations equal $L_s$. This covers, in particular, frame rotations through at most $2\arcsin(\sqrt3/16)$, about $12.43$ degrees. Equivalently any other rule with $q\ge q_0$ must have at least one label for which **every** native line has weight above $1/128$ in the normalized one-label output $F_i/18$. The weight test concerns just those four lines.

### 2.1 A single label

Conjugate by $\operatorname{diag}(s)$ to make its reference sign $\mathbf1$. The transformed off-diagonal coordinate is $y=\operatorname{diag}(s)Os$. Use the orthonormal basis

$$
f=(2,-1,-1)^T/\sqrt6,\quad g=(0,1,-1)^T/\sqrt2,\quad n=\mathbf1/\sqrt3.
$$

Put $N=nn^T$, $P=I-N$, $\mathcal A=\Psi_s/k$, $G=\mathcal A(I)=F_s/9$ in these coordinates. Calibration gives $\operatorname{tr}G=\operatorname{tr}(G^TG)=2$. Write

$$
\Delta=G-P=\begin{pmatrix}B&c\\c^\dagger&\sigma\end{pmatrix},
\qquad \sigma=\rho_s/9\le1/64.
$$

For $U(x)=\begin{pmatrix}x_1&-x_2\\-x_2&-x_1\end{pmatrix}$, changing basis in the equal-diagonal symmetric span gives the following form for each Kraus matrix of $\mathcal A$,

$$
A_j=a_jP+Q_j,\qquad
Q_j=\begin{pmatrix}-\sqrt2U(x_j)&x_j\\x_j^T&b_j\end{pmatrix},\qquad Q_j\perp P.
$$

Let $t=\sum\|x_j\|^2$, $u=\sum|b_j|^2$. Multiplication and the trace give $t+u=\sigma$, $\sum\|Q_j\|_F^2=6t+u\le6\sigma$ and $\sum|a_j|^2=1-3t-u/2\ge0.95$.

Write $r,\ell$ for the $f,g$ components of $-M(y)n/3$ and $\operatorname{diag}(d_s)n/9$ in the sign-adjusted coordinates. Direct substitution gives

$$
\|r\|^2=\sigma/3-\sigma^2/4,\quad
\Re c=r+\ell,\qquad
\Re B=-\sigma I_2/2+U(-\sqrt2r+\ell/\sqrt2).
$$

Define $m=\Re\sum\bar a_jx_j$, $w=\Re\sum\bar b_jx_j$ and $p=\sum_j(|x_{j1}|^2-|x_{j2}|^2,-2\Re(x_{j1}\bar x_{j2}))^T$. The same real blocks computed from $\sum A_j A_j^\dagger$ give

$$
r+\ell=m-\sqrt2p+w,\qquad
-\sqrt2r+\ell/\sqrt2=-2\sqrt2m+p/2.
$$

Eliminating $m$ gives $\ell=-2r/5-7p/(5\sqrt2)+4w/5$. Because $\|p\|\le t$ and $\|w\|\le\sqrt{tu}$, the correction to $-2r/5$ is at most $1.14\sigma$ by the maximum eigenvalue of the quadratic form $7t/(5\sqrt2)+4\sqrt{tu}/5$ in $(\sqrt t,\sqrt u)$. Hence $\|\ell\|\le0.38\sqrt\sigma$ and $\|\Re c\|\le0.49\sqrt\sigma$.

Write $f_0=|\Im B_{12}|\le3t/2$ by the displayed blocks. Equal residual Gram matrices give $\|\Im c\|^2+f_0^2=3\|\ell\|^2/2$. Thus for $e=\operatorname{tr}\Delta^2$ and $x=\operatorname{tr}(B^TB)$,

$$
e=2\sigma+6\|\ell\|^2\le2.87\sigma,\qquad
x=e/2+\sigma-\sigma^2-2\|\Re c\|^2-2f_0^2
\ge e/2+0.433\sigma\ge0.65e.
$$

### 2.2 Constant triples

The map is symmetric for the transposed bilinear pairing by symmetry of every Kraus matrix. Using $I-G=N-\Delta$ and calibration,

$$
D_s=\operatorname{tr}(G^T\mathcal A(G))-2
=\operatorname{tr}((N-\Delta)^T\mathcal A(N-\Delta)).
$$

The $NN$ term is $u$. Mixed terms cost at most $2\sigma\|\Delta\|_{\rm op}\le2\sigma\sqrt{2e/3}\le0.347\sigma$, since $\operatorname{tr}\mathcal A(N)=\sigma$ and $\Delta$ is traceless Hermitian. For the $\Delta\Delta$ term the pure $a_jP$ contribution is at least $0.95x$. Pure $Q_j$ terms are bounded below by $-3\sigma e$ since every product of two eigenvalues of $\Delta$ is at least $-e/2$.

The cross terms involving both $P$ and $Q_j$ cost at most $2\sqrt{6\sigma}\sqrt{(e^2-x^2)/2}$. Indeed $\|\Delta^T P\Delta\|_F^2\le\operatorname{tr}\Delta^4=e^2/2$ by Schatten Hölder and the traceless three-dimensional identity. Removing its projection onto $P$ subtracts $x^2/2$ from the squared norm. Use $Q_j\perp P$ and Cauchy–Schwarz over $j$. The combined last two costs are at most

$$
[2\sqrt{3\sigma(1-0.65^2)}+3\sigma]e\le0.377e.
$$

Consequently $D_s\ge0.95(e/2+0.433\sigma)-0.377e-0.347\sigma\ge\sigma/4$. Summing $k^3D_s$ proves the claim. If $\sigma=0$, every $Q_j=0$, which fixes the corresponding operation. No assumption about how the Kraus matrices vary was used.

## 3. What the stationary outputs leave undetermined

We now allow any sequence with $\rho>0$ tending to zero. All error bounds come from finite-dimensional norm estimates, including for nondifferentiable approaches. Define

$$
a=24\sum_s\operatorname{tr}(N_s\Psi_s(N_s))
=\sum_{s,j}|n_s^T B_{sj} n_s|^2=9\sum_s u_s.
$$

This is a property of the maps independent of their Kraus representation. The matrices $G_s$ specify their values on $I$. The quantity $a$ also depends on their values on $N_s$.

### 3.1 Rate expansion

The block identities give $\ell=-2r/5+O(\sigma)$, $\Re c=3r/5+O(\sigma)$, $f_0=O(\sigma)$ and $x=48\sigma/25+O(\sigma^{3/2})$. The previous estimates, retaining the $NN$ term, yield $D_s=u+x+O(\sigma^{3/2})$. Therefore

$$
q_0-q=\frac9{800}\rho+\frac3{512}a+O(\rho^{3/2}).
$$

Also $\|c\|^2=\sigma/5+O(\sigma^{3/2})$. Since $c=\sum a_j\bar x_j+O(\sigma)$ by block multiplication, Cauchy–Schwarz gives $t\ge\sigma/5+O(\sigma^{3/2})$ and hence $a\le4\rho/5+O(\rho^{3/2})$.

### 3.2 Strength expansion

Use the [reconstruction coordinates](https://github.com/proteinfoldingengine/WetLabEngine/blob/85f03e310ad9d3f89f1ae904abf4394df339d41d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/reconstruction-cycles/README.md) $D Os=-d_s/3$ and $A Os=-\eta_s/3$. These linear maps exist because each family sums to zero and the tetrahedron spans. Then $\mathbf1^TD=0$, $D^TD=2A^TA$. Put $H(v)=M(v)+\operatorname{diag}(Dv)+\mathrm i[Av]_\times$. Consequently $G_s=I/4-H(Os)/8$.

Write $O=I+[\omega]_\times+O(\rho)$, using the skew part of $O-I$ and orthogonality. Section 2 gives

$$
d_s=-\frac65\operatorname{diag}(s)(O-I)s+O(\rho),\qquad s^T\eta_s=O(\rho).
$$

For the first equation use $r=(\operatorname{diag}(s)Os)_\perp/(3\sqrt3)$ and $\ell=d_s/(9\sqrt3)$ in plane coordinates. For the second use the imaginary plane entry $f_0$. Thus

$$
D=-\frac25[\mathbf1]_\times\operatorname{diag}(\omega)+O(\rho),\qquad
\|D\|_F^2=2\|A\|_F^2=\rho/25+O(\rho^{3/2}).
$$

Here $\rho=8\|\omega\|^2+O(\rho^{3/2})$. All four $s^TAs=O(\rho)$, so the trace and symmetric off-diagonal part of $A$ are $O(\rho)$ by summing against the four sign characters.

The cross product of two edge vectors of a face is $\pm4$ times the missing sign. The identity $\sum ss^T=4I$ thus gives $32T=\tfrac12\sum_{j<l}\|[H(e_j),H(e_l)]\|_F^2$. Expanding the three brackets through degree two in $D,A$ gives

$$
32T=3+\|D\|_F^2+3\sum_j D_{jj}^2+2\|A\|_F^2+
6\|\operatorname{offdiag}(\operatorname{sym}A)\|_F^2+O(\rho^{3/2}).
$$

[exact.py](exact.py) directly checks the zero linear term and this quadratic polynomial for arbitrary real $A$ and every $D$ with zero column sums. We obtain

$$
\boxed{T-T_0=\rho/400+O(\rho^{3/2}),\qquad
\frac{q_0-q}{T-T_0}=\frac92+\frac{75}{32}\frac a\rho+O(\sqrt\rho).}
$$

## 4. Why the lower slope exceeds $9/2$

The four operations must add to the **same** unread channel. This limits how small $a$ can be. Pass to any convergent subsequence of the bounded triples $(D,A,\omega)/\sqrt\rho$ and write their limits as $\widehat D,\widehat A,\widehat\omega$. We have

$$
\widehat A=\operatorname{diag}(h)+[b]_\times,\quad \mathbf1^Th=0,\qquad
\widehat A^T\widehat A=\widehat D^T\widehat D/2,\qquad
\|\widehat A\|_F^2=1/50.
$$

### 4.1 The imaginary coefficients cannot cancel separately

In each label mix Kraus indices unitarily so only the first has a nonzero $a_j$ in section 2. Before dividing by $\sqrt{24}$ and back in original coordinates, its matrix is $3P_s+O(\sqrt\rho)$ after choosing phase. The remaining matrices have total squared norm $O(\rho)$. Adjust the first phase to make its identity coefficient real positive, still $2+O(\sqrt\rho)$. Write the imaginary part of its off-diagonal coefficient vector as $\sqrt\rho\,z_s+o(\sqrt\rho)$, passing to a further subsequence if needed.

The identity-to-off-diagonal entries of the total coefficient matrix in section 1 force $\sum_s z_s=0$. The imaginary part of $F_s$ to first order gives

$$
-3\widehat A s=s\times z_s .
$$

Indeed $[M(z_s),3P_s]=[s\times z_s]_\times$. Hence $z_s=s\times\widehat A s+\lambda_s s$. Since $\sum s\times\widehat A s=8b$, we have $\sum\lambda_s s=-8b$. The frame identity gives $\sum\lambda_s^2\ge16\|b\|^2$. Also $n_s^TM(z_s)n_s=2\lambda_s$, so retaining only the imaginary contribution of those four first Kraus matrices gives

$$
\liminf a/\rho\ge 4\sum_s\lambda_s^2\ge64\|b\|^2
$$

along this subsequence.

### 4.2 A sharp constraint on the skew part

Let $H=\|h\|^2$, $K=\|b\|^2$, $X=\sum h_i^2 b_i^2$ and $Y=\sum_{i<j} b_i^2b_j^2$. In $J=\widehat A^T\widehat A$ we have $4J_{ij}^2=J_{ii}J_{jj}$ for $i\ne j$, by the explicit first-order $\widehat D$ in section 3. Summing these identities and expanding gives

$$
(H+2K)^2/4+13X=8HK+3Y.
$$

Tracelessness gives $h_i^2+h_j^2\ge H/3$ for each pair, so $KX\ge HY/3$. If $K\ge H$ the next bound is immediate. Otherwise $3Y\le9X$ and $(H+2K)^2/4\le8HK$. Solving the quadratic gives

$$
\frac K{H+2K}\ge\frac{2-\sqrt3}{8}.
$$

Since $H+2K=1/50$, every limiting value of $a/\rho$ is at least $4(2-\sqrt3)/25$. Together with section 3 this proves both slope bounds. The next construction attains both limits.

## 5. Every slope at the same stationary outputs

This construction extends the [complex example in #829](https://github.com/proteinfoldingengine/WetLabEngine/blob/389c994c3847bef1cca9e735d35a81d6561bb623/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/stationary-selection/unaligned.py). Here only, use $s=(a,b,c)^T$ of product **negative** one, the negative of the native label. Its plane is unchanged. Write $M_H(v)$ for the Hermitian matrix with zero diagonal, forward entries $(23,31,12)=v$ and conjugates in the reverse positions. This distinguishes it from the complex-linear $M$.

Use the basis $K_0=2I$, $K_j=M(e_j)$ for $j=1,2,3$. A positive coefficient matrix $B_s$ specifies

$$
\Psi_s(X)=\frac16\sum_{ij}(B_s)_{ij} K_i X K_j.
$$

At the origin $B_s=vv^T/4$ with $v=(1,s_1,s_2,s_3)^T$. Summing the four gives $I_4$ and thus the prescribed channel. Define

$$
Z=[(1,1,0)^T]_\times,\qquad R(x)=(I+x Z/2)(I-x Z/2)^{-1},\qquad
U(d)=\frac1{\sqrt8}(d_1-d_2+\sqrt3d_3,d_2-d_1+\sqrt3d_3,0)^T .
$$

This $U$ acts on real zero-sum triples and $2\|U(d)\|^2=\|d\|^2$. Let

$$
n=-129/500+2\sqrt3/25,\qquad
o=-129\sqrt6/1000+21\sqrt2/100,\qquad
\beta=20o/(3\sqrt2).
$$

For the small parameter $\epsilon>0$ set

$$
z_s=3Zs/10,\quad d_1=\operatorname{diag}(s)z_s,\quad
d_2=nc(1,1,-2)^T,\quad d=\epsilon d_1+\epsilon^2d_2,
\qquad w_s=\tfrac23s\times U(d_1),\quad \bar w=\tfrac14\sum_s w_s.
$$

Use either column of constants to construct a formal endpoint matrix $B_{s,i}$.

| Constant | Endpoint 0 | Endpoint 1 |
|---|---:|---:|
| $h$ | $1599/1400+36\sqrt3/175$ | $81/200$ |
| $j$ | $-2691/7000+24\sqrt3/175$ | $27/1000-3\sqrt3/25$ |
| $l$ | $543/700+54\sqrt3/175$ | $9/100$ |
| $m$ | $-216/875-8\sqrt3/175$ | $-21/250+\sqrt3/25$ |
| $r$ | $-3\sqrt2/20+99\sqrt6/1000$ | $-9\sqrt2/200+27\sqrt6/500$ |
| $t$ | $-9\sqrt2/100+69\sqrt6/1000$ | $-39\sqrt2/200+57\sqrt6/500$ |
| $\lambda$ | $0$ | $-3\sqrt6/20+7\sqrt2/20$ |

Suppress the endpoint index and set

$$
\begin{aligned}
u&=w_s-s(s^T\bar w)+\lambda s,\qquad \alpha=1/4+mc\epsilon^2,\\
H&=-s/4+\epsilon z_s/2+\epsilon^2(ah+bj,bh+aj,cl)^T,\\
v&=3R(\epsilon)s/16-H/4+\mathrm i\epsilon u/2+
\mathrm i\epsilon^2(rc,-rc,t(a-b))^T,\\
C&=(3/4-2\alpha)I+\operatorname{diag}(d)+M_H(H+\mathrm i R(\beta\epsilon)U(d)),\\
B_{s,i}&=\begin{pmatrix}\alpha&v^\dagger\\v&C\end{pmatrix}.
\end{aligned}
$$

For both columns $\sum_s B_{s,i}=I_4$. In particular $\sum_s u=0$ by the frame identity. Substitution gives the same outputs **exactly** for both columns and every mixture,

$$
G_s=I/4+M(R(\epsilon)s)/8-
\big(\operatorname{diag}(d)+M_H(\mathrm i R(\beta\epsilon)U(d))\big)/6 .
$$

The real frame rotates orthogonally. The diagonal and imaginary residuals have equal Gram matrices by polarization of the identity for $U$. This verifies all pair data. The sign convention means $\rho=16\epsilon^2+O(\epsilon^4)$.

### 5.1 Positive mixtures

The formal endpoints alone might fail positivity at nonzero $\epsilon$. Take $B_s=(1-\theta)B_{s,0}+\theta B_{s,1}$. Write $C=C_0+\epsilon C_1+\epsilon^2 C_2+\cdots$, $v=s/4+\epsilon g/2+\epsilon^2 v_2+\cdots$ where $g=z_s+\mathrm i u$. At each endpoint the Schur complement of $\alpha$ has vanishing constant and linear terms. Its quadratic term is

$$
L_i=C_2-gg^\dagger-sv_2^\dagger-v_2s^T+mc\,ss^T .
$$

With columns $W=(s,(a,-b,0)^T,(a,b,-2c)^T)$, direct substitution gives diagonal $W^T L_i W$ with entries below. [family.py](family.py) checks all eight matrices and signs exactly.

| Sign | Endpoint 0 | Endpoint 1 |
|---|---|---|
| $c=-1$ | $(0,18/25+48\sqrt3/175,-18/25+72\sqrt3/35)$ | $(-153/25+81\sqrt3/20,0,0)$ |
| $c=+1$ | $(0,354/175+24\sqrt3/25,342/35)$ | $(36/25+9\sqrt3/20,0,0)$ |

The mixture's quadratic term is $(1-\theta)L_0+\theta L_1+\theta(1-\theta)(g_1-g_0)(g_1-g_0)^\dagger$. Its least eigenvalue is at least a fixed positive constant times $\min(\theta,1-\theta)$ since the first two kernels are complementary. Higher terms cost $O(\epsilon^3)$ uniformly in the weight since $\alpha$ stays bounded away from zero. Thus every fixed interior weight works for sufficiently small $\epsilon$, as do $\theta=\sqrt\epsilon$ and $1-\sqrt\epsilon$. The coefficient matrices are then positive definite. Their Kraus spans contain $I$, so each branch maps positive definite inputs to positive definite outputs. This gives full support for every finite word.

### 5.2 Evaluating the range

For either formal endpoint $n_s^TK_jn_s$ gives the four-vector $v_*=(2,-2s/3)^T$. The contribution to $a$ is $4v_*^T B_{s,i}v_*$. Completing the square in the scalar pivot $\alpha$ shows the coefficient of $\epsilon^2$ is

$$
\frac{16}{9}\left((s^T u)^2+s^TL_i s\right).
$$

Summing and dividing by 16 gives the two limiting values $4(2-\sqrt3)/25$ and $4/5$ of $a/\rho$. Since $a$ is linear and the $G_s$ are exactly fixed at each $\epsilon$, both $a$ and $q$ interpolate affinely in the weight, while $T$ is constant in that weight. Using the moving weights from section 5.1 attains the two limiting slopes with admissible operations. Fixed weights attain every interior limiting slope.

The tabulated finite examples use $\epsilon=1/100$. Exact leading principal minors establish positivity of the **mixed** matrices at that point. [Replay](REPLAY.txt) records both rates and a numerical enumeration independent of the symbolic constant-triple calculation.

## 6. What follows away from the original geometry

This section additionally uses the [minimum-strength identification and gap in #836](https://github.com/proteinfoldingengine/WetLabEngine/blob/d8715c692d994f31d7bcdd622cb42ab8798a0d43/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/minimum-prediction/README.md). At $T=T_0$ either the operations are native up to relabeling or $q\le87/128<q_0$. Sections 2–5 above do not require that gap.

The calibrated class is compact in the four branch Choi matrices. Each is positive, bounded by the fixed channel Choi matrix, and the calibration equalities are closed. Both $T$ and $q$ are continuous. If competitors with $q\ge q_0$ had $T$ approaching $T_0$, a subsequence would converge to a native rule by #836. That enters the neighborhood of section 2, a contradiction. Thus there is some $\delta>0$ with no such competitor for $T_0\le T<T_0+\delta$.

There is also a sharp statement about the **best possible** prediction over the whole calibrated class at small positive excess $x$. Define $q_{\max}(T_0+x)$ by maximizing over instruments at this exact strength. Then

$$
\boxed{q_{\max}(T_0+x)=q_0-
\left(\frac{21}{4}-\frac{3\sqrt3}{8}\right)x+o(x)
\quad (x\downarrow0).}
$$

Indeed section 5 gives an analytic output path with $T-T_0=\epsilon^2/25+O(\epsilon^3)$, strictly increasing for all sufficiently small positive $\epsilon$. It realizes every sufficiently small $x$ with the lower limiting loss. A maximizer exists by compactness. Every subsequential limit of these maximizers at zero has $T=T_0$ and $q\ge q_0$, hence is native by #836. After relabeling the universal lower slope bound applies, proving the expansion. Maximization here describes an envelope of allowed predictions. There is no postulate that a physical system maximizes it.

**Open question.** Could a distant calibrated instrument at higher strength equal or exceed $131/192$? The remaining region must have at least one branch with $n_s^TF_i n_s>9/64$ for all four native signs. The shared channel and the cross-label residual Gram constraints both matter in the proof of the sharp lower slope. An exclusion based on optimizing each label independently would need its own justification. Exploratory numerical searches gave no certified global bound or counterexample.

## 7. Verification and scope

Use Python 3.12, SymPy 1.14 and NumPy 2.3 with assertions enabled. Place the archived history_algebra.py linked in section 1 alongside the scripts. Its SHA-256 is checked before import. Compare standard output to [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
python3 family.py
OPENBLAS_NUM_THREADS=1 python3 check.py history_algebra.py
~~~

The algebra checks cover the block formulas, constants, strength expansion, phase constraint, coefficient construction, leading Schur terms and finite examples. The numerical control rebuilds Kraus matrices and checks all matrix units of the channel, all pairs through eight separations and all 64 triples in each of 20 full-support models, plus the native control. The reported discrepancy compares finite offsets with a limiting formula. Its convergence is a diagnostic. The proof of the limit is analytic.

This is exploratory model-specific research. The original channel, fixed-instrument description, initial state and pair constraints are supplied. No independent endorsement of this draft, novelty priority, physical initiation or experimental verification is claimed.

