# Does a distinction have to agree with its own reconstruction?

**R29 Supplement G · Research follow-up · 1 January 2027, Arizona**  
Aaron Spradlin directed the research. GPT developed the mathematics and tests. [Scope](SCOPE.md) · [Exact checks](exact.py) · [Numerical checks](check.py) · [Replay](REPLAY.txt)

**No.** A reporting rule can reverse every signed distinction and still reconstruct exactly the original planes. Two rules with the same underlying channel and the same pair probabilities give **68.23%** and **58.85%** for seeing exactly two different labels in three positions. Reconstructibility alone cannot choose between them.

**What follows without assuming the answer?** For real three-dimensional matrices, whenever the four squared commutators can be normalized by one common factor, the reconstructed family automatically agrees with its own reconstruction. This is an equality for the **output**. The input can disagree with it.

For the original channel with the original pair calibration, we derive a sharp lower bound even for complex reports. Its equality case forces the same repeatability. If the input and its reconstruction at the original scale both meet that calibration, exactly two input orientations remain, up to names. Only one agrees with the reconstructed output. The other is a valid alternative.

## 1. Separate the original distinction from the reconstruction

Use the four sign vectors $s$ of length three with coordinate product $+1$. Write $N_s=ss^T/3$, $P_s=I-N_s$ and $k=3/8$. For four Hermitian matrices $G_i$ on the same three-dimensional carrier define

$$
C_i(G)=[G_j-G_l,G_j-G_m],\qquad K_i(G)=C_i(G)^\dagger C_i(G),
$$

where $j,l,m$ are the other labels and $[X,Y]=XY-YX$. Their ordering can change only the sign of $C_i$. The reconstruction $\mathcal R_i(G)=K_i(G)/c$ is defined here only when $\sum_i K_i(G)=cI$ with $c>0$. The original coefficient is $1/c=32$. Existence of a nonzero contrast alone does not guarantee any such normalization.

[The preceding investigation](https://github.com/proteinfoldingengine/WetLabEngine/pull/833) classified solutions **assuming** $G_i=\lambda K_i(G)$ for one positive $\lambda$. We do not assume that equation here. Consider

$$
E_s=kP_s,\qquad F_s=I/2-E_s=I/8+kN_s.
$$

Both are positive families summing to $I$. For any coefficients summing to zero, the corresponding linear combination of $F$ is the negative of that of $E$. Hence every contrast norm survives. Both factors in each commutator change sign. Direct multiplication gives

$$
C_i(F)=C_i(E),\qquad \mathcal R(F)=E=\mathcal R(E),\qquad F\ne E.
$$

The individual reports differ even in rank. On $P_s/2$ versus $N_s$, the difference in probability for label $s$ is $+3/8$ for $E$ and $-3/8$ for $F$. The same reconstructed geometry is compatible with opposite signed responses.

This ambiguity occurs within the original model. The two branch families

$$
L_s(X)=kP_sXP_s,\qquad T_s(X)=X/8+kN_sXN_s
$$

sum to the same unread map $\Phi$ since $\sum N_s=4I/3$. From $I/3$ their pair probabilities at separation $h\ge1$ are

$$
p(i,j;h)=\frac1{16}+
\begin{cases}
1/32 & i=j,\\
-1/96 & i\ne j
\end{cases}
\left(\frac56\right)^{h-1}.
$$

Indeed the centered outputs lie in the $5/6$ eigenspace of $\Phi$ and reverse together in the two factors. Summing the three-position weights with exactly two distinct labels gives $131/192$ for $L$ and $113/192$ for $T$, a difference of $3/32$. These conditional model probabilities reproduce [#829](https://github.com/proteinfoldingengine/WetLabEngine/pull/829). The pair and three-position checks are diagnostics. The algebraic counterexample requires no sequence of events.

**What about a single signed contrast?** With the reference planes already available, every real linear combination $X$ of their differences obeys

$$
X=\frac98\sum_s [P_s,[P_s,X]] .
$$

Expand the right-hand sum before multiplying by $9/8$. It is $(16/3)(X-\Phi(X))=(8/9)X$. Replacing any $P_s$ by $I-P_s$ in its double commutator changes nothing. This identity recovers a supplied signed $X$ and equally recovers $-X$ if that is what was supplied. It cannot select a sign. It is a different identity from reconstructing a family from the other labels.

## 2. A real reconstruction repeats automatically

**Theorem.** Let four matrices be real symmetric in some common orthonormal basis. If $\sum K_i=cI$ with $c>0$, then $\mathcal R(G)$ consists of $3/8$ times the four plane projectors of a regular tetrahedron. In particular

$$
\boxed{\mathcal R(\mathcal R(G))=\mathcal R(G).}
$$

No positivity, starting rank, pair calibration or tetrahedral form of the input is required here.

**Proof.** Order the faces by increasing labels and give their commutators alternating signs. Then $\sum_i C_i=0$, since each pair commutator cancels between two faces. Every real skew matrix in three dimensions acts by $v\mapsto w_i\times v$. Thus $K_i=\lVert w_i\rVert^2 I-w_iw_i^T$. With $W$ the matrix of the four columns $w_i$, tracing the normalization gives $\sum_i\lVert w_i\rVert^2=3c/2$, so

$$
WW^T=(c/2)I,\qquad W\mathbf 1=0,\qquad
W^TW=(c/2)(I_4-\mathbf 1\mathbf 1^T/4).
$$

The last equality holds because the rows span the three-dimensional space perpendicular to $\mathbf 1$ and are orthogonal with equal squared length $c/2$. Each column has squared length $3c/8$. The normalized columns have pairwise dot product $-1/3$. They are the four tetrahedral normals up to an orthogonal change of coordinates. Consequently $K_i/c$ is $3/8$ times the projector perpendicular to the corresponding normal. Section 1 gives the result on these planes by common conjugation. This also works in complex coordinates whenever one basis makes all inputs real.

**Normalization can fail.** Write $M(x)$ for the real symmetric zero-diagonal matrix with entries $(23,31,12)$ equal to $(x_1,x_2,x_3)$. The four matrices $I/4+M(s_1,s_2,2s_3)/16$ are strictly positive by diagonal dominance and sum to $I$. Each $K_i$ has rank two, yet their sum is $(64/16^4)\operatorname{diag}(5,5,8)$. No common scalar works.

## 3. A sharp bound in the original channel, allowing complex reports

This section asks a more restrictive question than bare existence. Fix the original $\Phi$, initial $I/3$, and a four-label instrument $\Psi_i$ with $\sum_i\Psi_i=\Phi$ and the full pair laws of section 1 at $h=1,2$. Call this **calibration**. Write $G_i=\Psi_i(I)$ for the unnormalized outputs. The effects are $G_i^T$, so all statements about commutator squares also transfer by transpose. For the two original examples, effects and outputs coincide.

**Theorem.** Calibration implies

$$
\boxed{\sum_i\operatorname{tr}K_i(G)\ \ge\ 3/32.}
$$

Equality holds exactly when the centered outputs are real with zero diagonal in the archived basis. At equality $\sum_i K_i=I/32$ and the reconstructed family repeats automatically. Thus even requiring just the correct **total trace** of the original $32K_i$ suffices for repeatability in this class. This is weaker than prescribing all four matrices.

### 3.1 What the pair laws fix

Every branch Kraus matrix belongs to the complex span of the $P_s$. Indeed the positive Choi matrices of the branches sum to the Choi matrix of $\Phi$, so their ranges lie in its range, spanned by the vectorized $P_s$. These matrices are transpose symmetric. Hence $\Psi_i^*(I)=G_i^T$ and

$$
3p(i,j;h)=\operatorname{tr}(G_j^T\Phi^{h-1}(G_i)).
$$

Each trace is $3/4$ by the one-label marginals. Decompose $G_i-I/4$ into its real symmetric off-diagonal part, traceless real diagonal part and imaginary skew part. Direct substitution in $\Phi$ gives eigenvalues $5/6,1/2,1/2$ on these three spaces. In the transposed pairing the imaginary component contributes with a minus sign. Solving the two equations at $h=1,2$ fixes the Gram matrix of the first components to that of $-M(s)/8$ and makes the other two Frobenius Gram matrices equal. This is the decomposition used in [#830](https://github.com/proteinfoldingengine/WetLabEngine/pull/830).

Since the $s$ span three dimensions and their only relation is their zero sum, there are a real orthogonal $U$ and real three-by-three matrices $D,A$ such that

$$
G_s=I/4-H(Us)/8,\qquad
H(x)=M(x)+\operatorname{diag}(Dx)+\mathrm i[Ax]_\times,\qquad
\mathbf1^TD=0,\quad D^TD=2A^TA.
$$

Here $[v]_\times w=v\times w$. The factor two is the squared norm of a unit axial skew matrix. In particular $D$ has rank at most two, and $D,A$ share a real unit null vector $b$.

### 3.2 Proof of the bound

Set $H_j=H(e_j)$ and $T_\ell=[H_{\ell+1},H_{\ell+2}]$ using cyclic indices. Each face cross product of two sign-vector differences is $\pm4s$ for its omitted sign vector $s$. Orthogonal $U$ preserves this relation up to orientation. By bilinearity, $C_s$ is therefore $\pm\sum_\ell (Us)_\ell T_\ell/16$. As $\sum_s ss^T=4I$,

$$
32\sum_s\operatorname{tr} K_s=\frac12\sum_\ell\lVert T_\ell\rVert_F^2.
$$

For clarity the remaining calculation uses **rows**. Put $u_\ell=D_{\ell+2,:}-D_{\ell+1,:}$ and define matrices $V,W$ by rows $u_\ell\times e_\ell$ and $u_\ell\times A_{\ell,:}$. Write $B=\operatorname{cof}(A)$ for the cofactor matrix, and $Y=A^T-\operatorname{tr}(A)I+W$.

Expanding the three brackets, the real skew axes are the columns of $I+V-B$, and the off-diagonal coordinates $(23,31,12)$ of the imaginary parts are the columns of $Y$. For example, the real skew axis coordinate 1 comes from the $(3,2)$ entry. Its three terms are $e_1$, $u_1\times e_1$ and $-A_{2,:}\times A_{3,:}$. The imaginary $(2,3)$ entry across the brackets has linear part $( -A_{22}-A_{33}, A_{21}, A_{31})$ and bilinear part $u_1\times A_{1,:}$. Cyclic substitution completes the expansion. Since $V$ has zero diagonal, the half-sum is

$$
3+\lVert V-B\rVert_F^2-2\operatorname{tr}B+\lVert Y\rVert_F^2+d,
$$

where $d\ge0$ is half the total squared norm of the imaginary diagonals.

Let $Q=I-bb^T$. Both factors in each row cross product defining $W$ are perpendicular to $b$, so $WQ=0$. Then

$$
\lVert Y\rVert_F^2\ge\lVert YQ\rVert_F^2
=\lVert QA\rVert_F^2\ge2|\operatorname{tr}B|.
$$

To see the equality and last inequality, choose coordinates with $b=e_3$ **only in this norm calculation**. Simultaneous orthogonal conjugation preserves these norms and the trace of the cofactor matrix. The last column of $A$ vanishes and $QA$ has just the top two-by-two block $Z$. The squared norm of $(A^T-\operatorname{tr}(A)I)Q$ is that of $Z^T-\operatorname{tr}(Z)I_2$, equal to $\lVert Z\rVert_F^2$. Also $\operatorname{tr}B=\det Z$ and $\lVert Z\rVert_F^2\ge 2|\det Z|$.

This proves the bound. Equality requires $V=B$, so $\operatorname{tr}B=0$. The expansion now forces $Y=0$, hence $QA=0$. Thus $A$ has rank at most one, giving $B=V=0$. Each $u_\ell$ is parallel to $e_\ell$ and the three sum to zero, so all vanish. The rows of $D$ are identical and its column sums vanish. Therefore $D=0$ and $A=0$ by the Gram relation. Conversely $D=A=0$ attains equality. The real cross-product formula then gives

$$
32K_s(G)=\frac38\left(I-\frac{(Us)(Us)^T}{3}\right)=U E_s U^T.
$$

### 3.3 Exactly two orientations if both descriptions are calibrated

Suppose $G$ is calibrated and the matrices $32K_s(G)$ are themselves calibrated outputs for the same unread map, possibly from a different instrument. No matching of reports to their own reconstructions is assumed. Their trace sum is three. The equality case just proved applies. The reconstructed outputs are real, so by the pair decomposition in 3.1 their centered diagonal parts vanish. The last display forces every coordinate of every $Us$ to be $\pm1$. Each $Us$ is therefore an original sign vector or its negative. Preservation of mutual dot products $-1$ makes the four signs common after a permutation of the four lines. Thus, up to the same label permutation,

$$
(G,32K(G))=(E,E)\quad\text{or}\quad(F,E).
$$

Section 1 realizes both. The classification concerns output matrices. Several instruments can have the same outputs. Even requiring **both** descriptions to be physically admissible at the original scale leaves the reversed response available.

### 3.4 Why the trace condition is substantive

Here is an explicit instrument passing the calibration while exceeding the lower bound by $1/1152$. Let $B_0=I$, $B_j=M(e_j)$ for $1\le j\le3$, and $J_s=\operatorname{diag}(1,s_1,s_2,s_3)$. Define

$$
R=\begin{pmatrix}16&5&5&5\\5&4&2&2\\5&2&4&2\\5&2&2&4\end{pmatrix},\qquad
\Delta=\begin{pmatrix}0&0&0&0\\0&1&\mathrm i&0\\0&-\mathrm i&-1&0\\0&0&0&0\end{pmatrix}.
$$

Use coefficient matrices $R_s=(J_s R J_s+s_3\Delta)/96$ and branches $\Psi_s(X)=\sum_{a,b=0}^3 (R_s)_{ab}B_a X B_b$. All leading principal minors of each $R_s$ are positive, checked in exact arithmetic. Hence the branches are completely positive. Summing cancels the perturbation and recovers $\Phi$. Direct multiplication gives $G_s=F_s+s_3Z/96$ where

$$
Z=\operatorname{diag}(-1,1,0)+\mathrm i[e_3]_\times.
$$

Here $\Phi(Z)=Z/2$, $\operatorname{tr}(Z^T Z)=0$ and $\operatorname{tr}(F_i^T Z)=0$ for every $i$. All pair probabilities therefore remain unchanged at every separation. Yet $\sum_s\operatorname{tr}K_s=109/1152>3/32$ and $\sum_s K_s$ is nonscalar. Even this calibrated, physical example has no common normalization.

## 4. In the larger complex class, reconstruction can cycle

Drop the fixed channel and sequential calibration. Extend $M(z)$ to complex triples by placing the entries in positions $(23,31,12)$ and their conjugates in the reverse positions. For $u=e^{\mathrm i\theta}$ consider

$$
G_s(\theta)=I/4-M(us)/8.
$$

The four effects sum to $I$. Conjugation by $\operatorname{diag}(s)$ reduces the spectral calculation to the all-plus circulant matrix. The eigenvalues are $(1-\cos(\theta+2\pi j/3))/4$ for $j=0,1,2$, so the effects are positive. Their trace products are $9/32$ on the diagonal and $5/32$ off it. Every difference for distinct labels has spectrum $0,\pm\sqrt2/4$. These are exactly the static pair data of the original example.

The cyclic entries of $\mathrm i C_s$ are $\pm(-\mathrm i\bar u^2/16)s$ with a common ordering sign, and its diagonal vanishes. Squaring yields the exact phase law

$$
\boxed{32K_s(G(\theta))=G_s(4\theta).}
$$

Thus the original normalization works for every phase. At $\theta=0$ the family is $E$. At $\theta=\pi$ it is $F$. Even $F$ is itself the reconstruction of another valid family, at $\theta=\pi/4$. Merely being reconstructible from *some* family cannot select $E$.

At $\theta=2\pi/7$ the successive phases in units of $2\pi/7$ are $1,4,2,1$. Every matrix is full rank. The determinants $(1-\cos(3\theta))/256$ at the first three phases are distinct, so neither a change of basis nor a permutation removes this cycle. For every $n\ge3$, take $\theta=2\pi/(4^n-1)$. Multiplication by four returns after $n$ steps. Earlier determinant coincidence would require $4^n-1$ to divide $3(4^d\pm1)$ for some $1\le d<n$, impossible since each of these positive numbers is smaller than the modulus. No determinant vanishes because four is coprime to that modulus and the modulus exceeds three.

These iterations compare algebraic expressions. They do not describe motion, a clock or an interaction. The full-rank cycle is **outside** the calibration of section 3. For its non-real matrices the transposed pairing $\operatorname{tr}(G_s^T G_s)=9/32-3\sin^2(\theta)/16$ falls short of the required $9/32$. Static trace products alone cannot stand in for that test.

## 5. A three-way test on existing lines

How could the two responses in section 3.3 be distinguished operationally? Consider an equally likely list of $m$ input states and decode the observed label optimally. The success rate is $S_G=m^{-1}\sum_i\max_j\operatorname{tr}(G_i\rho_j)$ for measurement effects $G_i$. No prior correspondence between labels and guesses is required.

For **two** inputs the rate equals $1/2$ plus one quarter of the sum of absolute probability differences. Reversal preserves it for every pair. For **three** inputs fix a plane $P_a$ and use the three pure states on its intersection lines with $P_j$ for $j\ne a$. Each is the normalized projector onto $s_a\times s_j$. Under $E$ the two incident labels have probability $3/8$ each and the others $1/8$ each. Under $F$ these values exchange. The results for all four choices of $a$ are

| Equally likely input states | Success with $E$ | Success with $F$ |
|---|---:|---:|
| Three intersections in one plane | $1/2$ | $5/12$ |
| The three normals $N_j$ with $j\ne a$ | $4/9$ | $5/9$ |

The first advantage of **$1/12$** is sharp in that direction. For any three states write $x_{ij}=\operatorname{tr}(N_i\rho_j)$. Then $\sum_{ij}x_{ij}=4$ and

$$
S_E-S_F=\frac18\left(\sum_i\operatorname{median}_j x_{ij}-\frac43\right)\le\frac1{12},
$$

since each median is at most half the corresponding sum of three nonnegative values. The other native triple favors the reverse response. The geometry supplies both tests. Requiring success on a selected test would add an operational condition.

**A sufficiency result outside the calibrated class.** Suppose any four-effect measurement has the same binary success as $E$ for every equally likely pair. Matching $E$ on even one of the three-intersection tests then forces the effects to be $E$ up to names.

To prove it, map traceless Hermitian inputs $X$ to the four outcome differences $\operatorname{tr}(E_i X)$. This map is onto the zero-sum subspace of $\mathbb R^4$ since the centered effects span three independent dimensions. By homogeneity, binary equality means equality of the two maps' $\ell_1$ norms on all $X$ (small multiples of $X$ are differences of states). Their kernels coincide, so the second map factors through the first by a linear isometry of that subspace.

Its unit ball has vertices $(e_i-e_j)/2$ for $i\ne j$, since any zero-sum vector can be decomposed by pairing its positive and negative masses. The three roots $e_i-e_4$ for $i=1,2,3$ must map to distinct roots whose pairwise differences are roots. These share a head or share a tail. Hence the isometry is a permutation with one common sign. The measured effects are $\alpha_i I\pm E_{\pi(i)}$. For the plus sign, positivity on each missing line gives $\alpha_i\ge0$ and their sum is zero. For the minus sign, the offsets sum to two and the best success on the intersection triple is $5/12$ independent of their distribution. Only the plus sign can give $1/2$.

## 6. Scope and reproduction

The main implication is one-way. Valid real reconstruction enforces consistency of what it returns. Even the stricter calibrated comparison leaves a physically admissible opposite input. Neither the existence of information nor these algebraic identities compel a report or initiate an event. The strongest remaining question is whether an already specified relationship distinguishes the two orientations without choosing which decision task must be preserved.

The trace bound, its physical strictness example and the two-orientation classification were developed after recording the [exploratory scope](SCOPE.md). The proofs are analytic. The symbolic checks include the full bracket expansion, a physical instrument above the bound, the Laurent identities for every ordering, and the decision examples. Numerical controls use the [pinned original projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) and a separate cyclic calculation of each face. The random residual tests concern the linear calibration equations. Physical realizability for those random matrices is not assumed.

With Python 3.12, SymPy 1.14 and NumPy 2.3, place the pinned source alongside the scripts and run with assertions enabled. Compare standard output with [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
python3 check.py history_algebra.py
~~~

Draft for independent review. No experimental verification, external endorsement, priority or change to the adopted manuscript is claimed.
