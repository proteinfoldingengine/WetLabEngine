# The exact three-position rate identifies the original plane operations globally

**R29 Supplement G · Draft follow-up · 2 January 2027, Arizona**  
Aaron Spradlin directed the investigation. GPT developed the proof, certificates and code. [Scope](SCOPE.md) · [Integer verifier](verify.py) · [Second implementation](audit.py) · [Numerical controls](controls.py) · [Replay](REPLAY.txt)

**Result.** Keep the unread channel, uniform input and two labeled pair laws of [#838](https://github.com/proteinfoldingengine/WetLabEngine/pull/838). For a fixed four-label qutrit instrument, the probability $q$ of exactly two distinct labels in three successive positions satisfies

$$
\boxed{q\le\frac{131}{192}.}
$$

Equality holds exactly for the four original plane operations up to relabeling. This excludes every full-support rival, including distant alternatives with complex amplitudes and multiple Kraus matrices. No minimum commutator strength, excluded direction, alignment, self-consistency or optimization rule is imposed.

**Why it works.** Pair data fix the expected number of matching pairs among three positions. A constant triple accounts for three such matches. For every label separately, its constant triple has probability at least $9/256$. Equality requires that label to act as an original plane operation. An excess of repeats at one label cannot be offset by fewer repeats elsewhere.

**What remains open.** This identifies the operation given the exact rate. The supplied relationships still allow lower rates. A reported 68.23% is compatible with full support. Section 5 quantifies what rounding constrains. No result here compels a physical event or establishes that nature attains the upper bound.

## 1. Model and theorem

For the four sign vectors $s$ of coordinate product $+1$ in the [archived construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) let

$$
N_s=ss^T/3,\qquad P_s=I-N_s,\qquad L_s(X)=\frac38 P_s X P_s .
$$

Use one fixed four-label quantum instrument $\Psi_i$ on the original three-dimensional carrier with no extra persistent memory. Each map is completely positive. The initial state, unread channel and pair laws are

$$
\rho_* = I/3,\qquad \sum_i\Psi_i=\Phi=\sum_s L_s,\qquad
p(i,j;h)=\frac1{16}+\frac{4\mathbf1_{i=j}-1}{96}(5/6)^{h-1},\quad h=1,2.
$$

Here $h=1$ denotes adjacent positions and $h=2$ leaves the middle label unread. This model specifies probabilities without asserting that the positions occur physically. Write $G_i=\Psi_i(I)$, $F_i=24G_i$ and

$$
v_i=\tfrac13\Re((F_i)_{23},(F_i)_{31},(F_i)_{12})^T,\qquad
\delta_i=\min_s\|v_i+s\|^2 .
$$

The convention is $v_i=-y_i$ relative to [#838](https://github.com/proteinfoldingengine/WetLabEngine/blob/3438cefff9f7ab48bba7989e3b2a212f0cf9d483/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/exact-rate/README.md). Thus $\delta_i$ is the squared distance to the nearest native output coordinate. Equivalently, $\delta_i/18$ is the least weight of a native normal in the normalized conditional output $F_i/18$.

**Global stability theorem.** With full pair calibration,

$$
\boxed{\frac{131}{192}-q\ \ge\ \frac5{13824}\sum_i\delta_i.}
$$

The constant 5 is certified. Its optimality is unknown. A second certificate proves exact identification under weaker data, with $1/110592$ in place of $5/13824$. It requires the same model, channel and input, uniform label marginals and only the same-label probabilities at the two lags.

## 2. Reduction to one label

Let $M(b)$ be symmetric with zero diagonal and entries $(23,31,12)$ equal to $b$, extended complex-linearly. Set $K_0=I$, $K_j=M(e_j)$ for $j=1,2,3$. Each branch Choi matrix is positive and dominated by that of $\Phi$. Its range is contained in the span of the vectorized $P_s$, which is exactly the span of these four basis matrices. Consequently

$$
\mathcal A_i(X)=24\Psi_i(X)=\sum_{a,b=0}^3 (W_i)_{ab}K_a X K_b,\qquad
0\preceq W_i\preceq W_*=\sum_iW_i=\operatorname{diag}(16,4,4,4).
$$

Indeed $W_i$ is the sum of coefficient columns times their adjoints for any number of Kraus matrices of $\mathcal A_i$. The original columns are $(2,-s_1,-s_2,-s_3)^T$ since $3P_s=2I-M(s)$. Independence of the four basis matrices makes the total coefficient matrix unique. All Kraus matrices in this span are transpose symmetric, so the effect is $G_i^T$. Superscript $T$ denotes ordinary transpose and $\dagger$ denotes adjoint.

Let $M_H$ place a complex triple in positions $(23,31,12)$ and its conjugates in reverse positions, with zero diagonal. The trace $\operatorname{tr}F_i=18$ gives real triples $d_i,r_i$ with

$$
F_i=6I+\operatorname{diag}(d_i)+M_H(3v_i+\mathrm i r_i),\qquad\mathbf1^Td_i=0 .
$$

The channel eigenvalues on the real symmetric off-diagonal, traceless diagonal and imaginary skew subspaces are respectively $5/6,1/2,1/2$, by direct summation. In $3p(i,j;h)=\operatorname{tr}(G_j^T\Phi^{h-1}(G_i))$ the imaginary skew part contributes with negative sign. Hence

$$
p(i,j;h)=\frac1{16}+
(5/6)^{h-1}\frac{v_i^Tv_j}{96}+
(1/2)^{h-1}\frac{d_i^Td_j-2r_i^Tr_j}{1728}.
$$

Solving at the two separations gives $\|v_i\|^2=3$ and $\|d_i\|^2=2\|r_i\|^2$ from same-label pairs alone. With full pairs we also have $v_i^Tv_j=4\mathbf1_{i=j}-1$, so $\sum_i v_i v_i^T=4I$. The formula for normal weights follows from $\operatorname{tr}(N_s F_i)=6+2s^Tv_i$.

Define a scaled excess for each label,

$$
R_i=\operatorname{tr}(F_i^T\mathcal A_i(F_i))-1458
=24^3\left(3p(i,i,i)-\frac{27}{256}\right).
$$

The three pair agreement probabilities are $3/8,3/8,17/48$. A triple with exactly two distinct labels contributes one agreement. A constant triple contributes three. Thus

$$
q=\frac34+\frac{17}{48}-3\sum_i p(i,i,i),\qquad
\frac{131}{192}-q=\frac{\sum_i R_i}{24^3}.
$$

It suffices to prove $R_i\ge5\delta_i$ with full data, or $R_i\ge\delta_i/8$ with reduced data, and characterize zero.

### 2.1 Ordering without assuming alignment

For the label under test, order the absolute values of the three coordinates of $v$ by permuting axes. A diagonal sign conjugation of product $+1$ can make the first two nonnegative. The new coordinates satisfy

$$
v_1\ge v_2\ge |v_3|,\qquad \delta=6-2(v_1+v_2-v_3).
$$

The distance formula follows by comparing the four signs of product $-1$ with $v$. The closest choice is $(1,1,-1)^T$ and ties are allowed. Both basis changes preserve $\Phi$ and permute the native planes. The same change is applied to all labels during each test. No single basis needs to order all labels simultaneously.

### 2.2 An inequality from the other three labels

This step is needed only for the stronger bound. Write $W=W_i$, $P=W_*-W$ in coefficient space, $u=(0,1,1)^T$, $t=3v$ and

$$
H=\begin{pmatrix}0&u^T\\u&M(u)/2\end{pmatrix},\qquad
S=\operatorname{tr}(PHPH)+(u^T t)^2-72 .
$$

We have **$S\ge0$**. In fact $\operatorname{tr}(W_jH)=3u^Tv_j$ by the output formula. The matrix $H$ equals $fg^T+gf^T$ for $f=(1,1/2,0,0)^T$ and $g=(0,0,1,1)^T$. Thus $W_j^{1/2}H W_j^{1/2}$ has at most one strictly positive and one strictly negative eigenvalue. Its trace of the square is at least the square of its trace. In the expansion for $P=\sum_{j\ne i} W_j$, mixed terms $\operatorname{tr}(W_jH W_l H)=\|W_j^{1/2}H W_l^{1/2}\|_F^2$ are nonnegative. Consequently

$$
\operatorname{tr}(PHPH)\ge\sum_{j\ne i}(3u^Tv_j)^2
=36\|u\|^2-(u^T t)^2 .
$$

This uses only the existing channel and labeled pair data.

## 3. Two exact certificates for the global bound

This is a computer-assisted proof by polynomial identity and positive definite matrices. The integer files [single.txt](single.txt) and [joint.txt](joint.txt) are part of the proof. The following specification permits verification without the numerical solver.

### 3.1 Coordinates

Use 16 real variables in the order

$$
x=(L,b,v_1,v_2,v_3,d_1,d_2,h_1,h_2,h_3,r_1,r_2,r_3,z_1,z_2,z_3)^T.
$$

The first coordinate $L=1$ for the physical problem. Allowing variable $L$ makes the identity homogeneous. With $a=4L+2b$, $d_3=-d_1-d_2$, $t=3v$ and $w=(t-h)/2+\mathrm i z$, put

$$
W=\begin{pmatrix}a&w^\dagger\\w&(3L-a/2)I-\operatorname{diag}(d)+M_H(h-\mathrm i r)\end{pmatrix}.
$$

This is the general coefficient matrix with the stated trace normalization. Multiplication by the basis matrices in section 2 gives $F=\mathcal A(I)=6LI+\operatorname{diag}(d)+M_H(t+\mathrm i r)$. In particular, the sign of the imaginary contribution reverses between $W$ and $F$. Write

$$
\begin{aligned}
B&=D W D,\quad D=\operatorname{diag}(1/2,1,1,1),\quad \bar B=4LI-B,\\
E_1&=\|v\|^2-3L^2,\qquad E_2=\|d\|^2-2\|r\|^2,\\
\Delta&=6L-2(v_1+v_2-v_3),\\
S&=\operatorname{tr}(((LW_*-W)H)^2)+(u^Tt)^2-72L^2,\\
R&=\operatorname{tr}(F^T\mathcal A(F))-1458L^3 .
\end{aligned}
$$

Here $\bar B$ denotes the complement, not entrywise conjugation. At $L=1$, both $B,\bar B$ are positive semidefinite by channel domination, $E_1=E_2=0$ by calibration and $\Delta=\delta\ge0$ by ordering.

### 3.2 Nonnegative cubic forms

Use zero-based indices for $x$. The reference vector and four-vector are

$$
x^*=(1,0,1,1,-1,0,0,-1,-1,1,0,0,0,0,0,0)^T,\qquad p=(1,1,1,-1)^T .
$$

For $i=0,\ldots,15$ let $\omega_i=1$ for $i<10$ and $\mathrm i$ otherwise. For a Hermitian four-by-four pencil $C$, form the real symmetric matrix of size 64

$$
M_C[(i,j),(k,l)]=x_i x_k\Re(\overline{\omega_i}\omega_k C_{jl}).
$$

The row index is $4i+j$. If $C\succeq0$ then $M_C\succeq0$ because a real vector of coefficients $a_{ij}$ gives the quadratic form of $C$ on $y_j=\sum_i a_{ij}x_i\omega_i$.

Define two constant rectangular matrices by their columns in increasing index order. Let $e_m$ denote a standard basis column in dimension 64.

- $J_0$ has columns $e_{4i+j}-x_i^*p_j e_0$ for $4i+j=1,\ldots,63$.
- $J_1$ has columns $e_{4i+j}-x_i^* e_j$ for $4i+j=4,\ldots,63$.

Put $y=(x_i-Lx_i^*)_{i=1}^9$, $z'=(x_i)_{i=10}^{15}$, $x_R=(x_i)_{i=0}^9$ and $g=(L,v_1-v_2,v_2-v_3,v_2+v_3)$. With $\langle A,B\rangle=\operatorname{tr}(A^TB)$ the certificate identity is

$$
\begin{aligned}
R-cL^2\Delta={}&
 \langle Q_0,J_0^T M_B J_0\rangle+
 \langle Q_1,J_1^T M_{\bar B} J_1\rangle\\
 &+\sum_{j=0}^3 g_j(y^T U_j y+{z'}^T V_j z')\\
 &+\lambda\Delta S+
 (\alpha^T x_R) E_1+(\beta^T x_R) E_2 .
\end{aligned}
$$

| Certificate | $c$ | Common denominator | Numerator of $\lambda$ | Pair data |
|---|---:|---:|---:|---|
| [single.txt](single.txt) | $1/8$ | 24,000,000 | 0 | Same-label |
| [joint.txt](joint.txt) | $5$ | 768,000,000 | 247,628,844 | Full |

Each file gives the denominator on line one. Then come the upper triangular rows of the ten symmetric matrices $Q_0,Q_1,U_0,V_0,\ldots,U_3,V_3$ of orders $63,60,9,6,9,6,9,6,9,6$. The last three lines give $\lambda,\alpha,\beta$. Divide every entry after line one by the common denominator. No tolerance applies.

**Verification of the identity.** [verify.py](verify.py) constructs $R$ from the complex branch contraction itself, with integer real and imaginary parts. For each certificate it verifies all 183 positive leading principal minors across ten matrices by fraction-free elimination. After clearing denominators, the difference of the two sides is a homogeneous cubic in 16 variables. Its 816 coefficients vanish by evaluating at the following 816 points.

1. Each $e_i$ fixes the coefficient of $x_i^3$.
2. Each $e_i+e_j$ and $e_i-e_j$ for $i<j$ separates the two monomials with that support.
3. Each $e_i+e_j+e_k$ for $i<j<k$ fixes the remaining three-variable coefficient.

This tests a polynomial basis, with no restriction to physically admissible inputs. [audit.py](audit.py) checks the same identities by direct sparse symbolic expansion and a separate implementation of matrix positivity. Both use only Python integer arithmetic. Neither loads a solver or an estimated eigenvalue. Both exact checks succeeded for both certificates.

**Discovery.** The numerical search represented each allowed cubic as a linear combination of the matrix entries above and products of the two calibration equations with linear forms. The matrices were constrained to be positive semidefinite. Centering at the native point removed directions that must have zero contribution at equality. Ordering the three coordinates retained more information than a fully symmetrized relaxation. A primal-dual semidefinite search produced approximate matrices. We lowered the candidate constants to $1/8$ and $5$, rounded the coefficients and solved the remaining linear residuals over the rationals by elimination. Only the resulting integer identities are used in the proof. Prior unsuccessful numerical searches provide no evidence for uniqueness.

## 4. Equality and the prediction

At a calibrated point set $L=1$. Each $g_j$ is nonnegative. All ten matrices in each file are positive definite. The two matrix pairings are nonnegative as traces of products of positive semidefinite matrices. The last two equality terms vanish. The single-label certificate has $\lambda=0$. For the joint certificate section 2.2 gives $S\ge0$.

Therefore $R_i\ge c\delta_i$ for **each** label in the appropriate model. Summing proves the two bounds. If $R_i=0$, the unweighted scalar term $y^TU_0y+{z'}^TV_0z'$ must vanish, so $x=x^*$. Substitution gives $W=ww^T$ with $w=(2,1,1,-1)^T$ in the ordered basis. This is exactly the native branch for $s=(-1,-1,1)^T$. Undoing the basis change gives a native branch in the original coordinates.

At equality in the predicted rate every $R_i$ is zero. The four branches must be different because their output coordinates sum to zero and the four native signs have only one linear dependence, their zero sum. Each branch therefore occurs once. Conversely the native branches attain the stated fraction by direct evaluation.

In particular the exact rate forces the face-commutator strength $\sum_i\|[G_j-G_l,G_j-G_m]\|_F^2=3/32$, where $j,l,m$ are the other three labels. This follows by substituting $G_i=(3/8)P_s$. Each such output has rank two. The proof of identification does not depend on the earlier local theorem, the minimum-strength classification or a presumption of rank loss.

## 5. Precision and what the result does not select

A full-support example is $\Psi_s(X)=X/8+(3/8)N_s X N_s$. These operations sum to the original channel since $\sum_sN_s=4I/3$. They reverse the centered outputs, keep all pair probabilities and the strength, and give $q=113/192$. The identity term keeps any full-rank input full rank. Thus the calibrated data do not force the maximizing choice.

Two complex full-support rules from [#838](https://github.com/proteinfoldingengine/WetLabEngine/blob/3438cefff9f7ab48bba7989e3b2a212f0cf9d483/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/exact-rate/family.py) illustrate why the exact qualification matters.

| Rule | $100q$ | Rank after one label |
|---|---:|---:|
| Original planes | 68.22916667 | 2 |
| Complex mixture, weight $1/4$ | 68.22714936 | 3 |
| Complex mixture, weight $3/4$ | 68.22679446 | 3 |

All three round to **68.23%**. Full-support rules in that construction can approach the maximum arbitrarily closely. No positive gap in rate alone separates all full-support rules from the original planes.

**A quantitative implication of rounding.** Suppose the underlying theoretical probability rounds to 68.23% to two decimal places in percent units, with full pair calibration. Then

$$
0\le131/192-q\le131/192-0.68225=1/24000,
\qquad \rho=\sum_i\delta_i\le72/625<9/64.
$$

Consequently all four displacements are below $3/8$. The nearest native labels are distinct because the $v_i$ have pairwise distances $\sqrt8$. The [local bound of #838, section 2](https://github.com/proteinfoldingengine/WetLabEngine/blob/3438cefff9f7ab48bba7989e3b2a212f0cf9d483/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/exact-rate/README.md) now applies and sharpens this to

$$
\rho\le\frac{2048}{3}\frac1{24000}=\frac{32}{1125}.
$$

After relabeling, write $-v_i=Os_i$ with $O$ orthogonal. Since $\rho=4\|O-I\|_F^2<16$, the transformation cannot have an eigenvalue $-1$, so it is a rotation. Its angle $\theta$ obeys $\rho=32\sin^2(\theta/2)$ and each squared displacement is at most $12\sin^2(\theta/2)$. Thus

$$
\theta\le2\arcsin(1/\sqrt{1125})<3.42^\circ,\qquad
\operatorname{tr}(N_{s_i}F_i/18)\le\frac{2}{3375}.
$$

The angle describes the real off-diagonal output coordinates, not the angle between arbitrary quantum states. The line weight is at most about **0.0593%** in each corresponding conditional output. It can be strictly positive. These statements assume an exact probability in the rounding interval. A finite sample proportion would need a separate statistical uncertainty analysis.

## 6. Reproduction and limits

The first two commands are sufficient to check the algebraic certificates. The third adds controls from the [pinned archive](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py), supplied alongside the scripts. The code checks the archived source digest before use. Run with assertions enabled. The recorded replay used Python 3.12 and NumPy 2.3 for the numerical controls.

~~~sh
python3 verify.py
python3 audit.py
OPENBLAS_NUM_THREADS=1 python3 controls.py history_algebra.py
~~~

[REPLAY.txt](REPLAY.txt) contains the expected output. The direct controls compose the operations for 3,584 triples, covering all 24 label permutations of the original and reversed instruments and eight complex examples. A half mixture that preserves the channel violates the adjacent pair law. A deliberately altered multiplier fails the integer identity test. The proof of the global theorem is the positive decomposition and the exact identities, independent of those numerical examples.

The two verifiers check the same supplied certificate data by different algorithms in the same working environment. External review of this draft is separate. No claim of adoption, experimental validation, scientific priority, or a derivation of the supplied channel and instrument model from information alone is made.

