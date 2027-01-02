# Can one excluded direction determine the 68.23% prediction?

**R29 Supplement G · Draft follow-up · 1 January 2027, Arizona**  
Aaron Spradlin directed this investigation. GPT developed the mathematics and verification scripts. [Scope](SCOPE.md) · [Exact algebra](exact.py) · [Numerical controls](check.py) · [Replay](REPLAY.txt)

**Yes, conditional on an exact exclusion in the calibrated model.** If even one label has zero weight on any one quantum direction, all four operations must be the original plane operations up to names. Both the strength $T=3/32$ and the prediction $q=131/192$ then follow. The proof removes the minimum-strength premise of [#836](https://github.com/proteinfoldingengine/WetLabEngine/pull/836). No missing line, alignment, real amplitudes or agreement with a reconstructed output is supplied.

**The exclusion itself remains optional.** Another rule has the same channel, the same pair probabilities at every separation and the same $T$. It keeps every eigenvalue of every normalized conditional state from the uniform input at least $1/576$, however long the finite record. Its $q$ is $229/384$.

| Calibrated rule | Rank after every nonempty finite word | $T$ | Probability $q$ |
|---|---:|---:|---:|
| Original plane rule $L$ | 2 | $3/32$ | $131/192$ = 68.22917% |
| Reversed rule $F$ | 3 | $3/32$ | $113/192$ = 58.85417% |
| Uniformly positive example $R$ | 3 | $3/32$ | $229/384$ = 59.63542% |

The table gives examples. The theorem rules out any mixture of rank-two and rank-three conditional outputs from a full-rank input within one calibrated instrument. It does not assert that every full-support rule has the same strength or a uniform eigenvalue bound.

## 1. Precise assumptions

Work on the original three-dimensional carrier with the four sign vectors $s$ of coordinate product $+1$. Write $N_s=ss^T/3$, $P_s=I-N_s$ and $k=3/8$. The original branch maps are $L_s(X)=kP_sXP_s$. Their sum is $\Phi$. Consider any fixed four-label quantum instrument $\Psi_i$ on this carrier, allowing multiple complex Kraus matrices per label, with no extra persistent memory. The calibrated relationships from [#829](https://github.com/proteinfoldingengine/WetLabEngine/pull/829) are

$$
\sum_i\Psi_i=\Phi,\qquad \rho_*=I/3,\qquad
p(i,j;h)=\frac1{16}+\frac{4\mathbf1_{i=j}-1}{96}(5/6)^{h-1}
\quad(h=1,2).
$$

Here $h=1$ means adjacent positions. Let $G_i=\Psi_i(I)$. An excluded direction means precisely that some $G_i$ is singular. The proof below also identifies the corresponding effect. This is a condition on a branch as a whole. A zero in just one Kraus matrix is insufficient.

For any label $i$ take the other three $j,l,m$ and define $C_i^{\rm face}=[G_j-G_l,G_j-G_m]$. Then $T=\sum_i\|C_i^{\rm face}\|_F^2$. The statistic $q$ is the probability that three successive labels have exactly two distinct values. Their interpretation uses the fixed instrument model. The theorem concerns the implications of its algebraic relationships. No actual sequence of physical events is inferred.

### What calibration supplies

Write $M(b)$ for the symmetric zero-diagonal matrix with cyclic entries $(23,31,12)$ equal to $b_1,b_2,b_3$, extended complex-linearly. The Choi matrix of any branch is positive and bounded above by that of $\Phi$. Its range therefore lies in the span of the vectorized $P_s$. Every Kraus matrix has the form

$$
A_r=(d_r I+M(b_r))/\sqrt{24}.
$$

Use the coefficient columns $c_r=(d_r,b_{r1},b_{r2},b_{r3})^T$ and write $W_i=\sum_r c_rc_r^\dagger$. Because the basis is independent, comparison with the original coefficient columns $(2,-s)^T$ gives

$$
0\preceq W_i\preceq W=\sum_i W_i=\operatorname{diag}(16,4,4,4).
$$

Transpose symmetry makes the label effect $G_i^T$. Hence $3p(i,j;h)=\operatorname{tr}(G_j^T\Phi^{h-1}(G_i))$. The marginals give $\operatorname{tr}G_i=3/4$. Define real vectors $y_i,z_i,\xi_i$ by

$$
24G_i=6I-3M(y_i)-\operatorname{diag}(z_i)-\mathrm i[\xi_i]_\times,
\qquad \mathbf1^T z_i=0,
$$

where $[\xi]_\times x=\xi\times x$. The minus signs fix a convention. Direct expansion gives channel eigenvalues $5/6$ on the real off-diagonal symmetric subspace and $1/2$ on both remaining traceless subspaces. The skew term enters with a minus sign in the transposed pairing. In particular, with $b_{ij}=z_i^Tz_j-2\xi_i^T\xi_j$,

$$
3p(i,j;h)=3/16+(5/6)^{h-1}y_i^Ty_j/32+(1/2)^{h-1}b_{ij}/576 .
$$

Solving at the two separations yields

$$
y_i^Ty_j=4\mathbf1_{i=j}-1,\qquad z_i^Tz_j=2\xi_i^T\xi_j.
$$

Each of the three vector families sums to zero since $\sum G_i=I$. No minimum-strength characterization is used.

## 2. An arbitrary missing direction must be a native normal

If $G_i$ is singular, every $A_r^\dagger$ in that branch kills a common nonzero vector. Conjugate that vector and use transpose symmetry to get $A_r v=0$ for every $r$. For $v=(x,y,z)^T$, the coefficient evaluation matrix is

$$
\begin{pmatrix}
x&0&z&y\\
y&z&0&x\\
z&y&x&0
\end{pmatrix}.
$$

The minor on the last three columns is $2xyz$. When $z=0$ the other minors include $x(x^2-y^2)$ and $y(x^2-y^2)$ up to sign. Thus its rank is three except on permutations of the lines $(1,\pm1,0)$, also over the complex numbers.

**Rank three.** The Kraus matrices are proportional and can be combined into one. Put $a=|d|^2$, $B=\|b\|^2$. The output trace and $W_i\preceq W$ for this one column give

$$
3a+2B=18,\qquad a/16+B/4\le1,
$$

so $a\ge4$. But $D=dI+M(b)$ has rank at most two. If $Q$ projects onto its range, then

$$
9a=|\operatorname{tr}(Q^\dagger D)|^2\le\operatorname{rank}(Q)\|D\|_F^2\le36 .
$$

Equality throughout makes $D$ a scalar multiple of a rank-two orthogonal projector. Because the projector is both Hermitian and transpose symmetric it is real. Equal diagonal entries imply that its missing unit vector has all three squared coordinates $1/3$. Choose its overall sign to make the sign product positive. The trace fixes the branch to $L_s$.

**Exceptional lines.** Let $v=(1,\epsilon,0)$ with $\epsilon=\pm1$. Each coefficient vector has $b_3=-\epsilon d$, $b_2=-\epsilon b_1$. Write $a=\sum|d_r|^2$ and $t=\sum|b_{r1}|^2$. Then $5a+4t=18$. Testing $W_i\preceq W$ along $(0,1,-\epsilon,0)^T$ gives $4t\le8$. Hence

$$
|24\Re(G_i)_{12}|=2a+t\ge6.
$$

Calibration bounds this entry by $3\|y_i\|=3\sqrt3<6$. The exceptional case is impossible.

## 3. Why the other three branches have to follow

Conjugate by a sign diagonal so that the identified normal is $\mathbf1/\sqrt3$. This preserves the channel and permutes the original planes. The remaining coefficient sum is $W-(2,-\mathbf1)^T(2,-\mathbf1)$ in row notation. Its null vector $(1,-2,-2,-2)^T$ forces $d_r=2\sum_j b_{rj}$ for every remaining Kraus matrix.

For one remaining branch put $C=\sum_r b_rb_r^\dagger$, $w=\operatorname{tr}C/3$, $a=\sum|d_r|^2$, and $h=(\Re C_{23},\Re C_{31},\Re C_{12})^T$. Suppress the branch index. We have $a=4\mathbf1^TC\mathbf1=6-2w$. The real off-diagonal equations are $-3y=4(\Re C)\mathbf1+h$. Since $\mathbf1^T y=-1$, summing gives

$$
3=a+(a/4-3w)/2.
$$

Thus $w=1$, $a=4$, $\sum h_j=-1$. Comparing the diagonal and the remaining parts of $24G$ now gives

$$
C=I+\operatorname{diag}(z)+M(y+4z/3)+\mathrm i[\xi]_\times\succeq0.
$$

The key is to apply positivity twice. The real parts limit how close two residual vectors $z$ can point to one another. The imaginary parts require two corresponding $\xi$ vectors to point closer than that limit. The equal Gram matrices from section 1 cannot do both unless the residuals vanish.

### 3.1 Coordinates for the three remaining labels

Take a right-handed basis

$$
n=\mathbf1/\sqrt3,\qquad f=(2,-1,-1)^T/\sqrt6,\qquad g=(0,1,-1)^T/\sqrt2.
$$

Identify $xf+yg$ with the complex number $x+\mathrm i y$ in the real plane perpendicular to $n$. Put $\tau=\sqrt{8/3}$. In this notation write $y=-\mathbf1/3+\tau p$, $z=\tau Z$. The three $p$ have unit length and pairwise dot product $-1/2$, so they are $p_0,p_0\omega,p_0\omega^2$ for $\omega=e^{2\pi\mathrm i/3}$. Since the three $Z$ sum to zero, there is a real-linear map of the plane

$$
Z=A p+B\bar p
$$

with complex constants $A,B$ common to the three labels. Indeed the three $p$ span the plane with just their zero-sum relation.

In the basis $n,f,g$ multiply $C$ on the left and right by $\operatorname{diag}(\sqrt3,\sqrt3/2,\sqrt3/2)$. The resulting positive matrix is

$$
K=\begin{pmatrix}1&v^\dagger\\v&H\end{pmatrix},\qquad
H=I_2+\mathcal S(h')+\mathrm i\begin{pmatrix}0&-b\\b&0\end{pmatrix},
\quad \mathcal S(t)=
\begin{pmatrix}\Re t&\Im t\\\Im t&-\Re t\end{pmatrix}.
$$

Direct multiplication gives

$$
\Re v=-\sqrt2\,(p+Z/3),\qquad
h'=\bar p+11\bar Z/6,\qquad b=(3/4)n^T\xi .
$$

Here $\Re v$ is a two-component real vector identified with a complex number only for plane arithmetic. The actual imaginary part is $(3/2)(g^T\xi,-f^T\xi)^T$, so $\|\Im v\|^2=3|Z|^2-4b^2$ by calibration.

### 3.2 The real parts give a cosine ceiling of 13/62

The real part of $K$ is positive on real vectors. Taking its Schur complement, using $2xx^T=|x|^2I_2+\mathcal S(x^2)$ in plane notation, gives

$$
|h'-(p+Z/3)^2|\le1-|p+Z/3|^2 .
$$

Multiply the expression inside the modulus by $\bar p$ and average over the three labels. The mean of $p$ and of $p^2$ is zero. The mean of the left expression before taking the modulus is $11\bar B/6-B^2\bar p_0^3/9$. The triangle inequality gives

$$
11|B|/6-|B|^2/9\le -2\Re A/3-(|A|^2+|B|^2)/9 .
$$

In particular $|B|\le4|A|/11$. Unless both vanish, all three $Z$ are nonzero. Put $r=|B/A|$. For two distinct $Z$ their dot product is at most $|A|^2(-(1+r^2)/2+2r)$ by expansion. Their absolute area is exactly $|A|^2(1-r^2)\sqrt3/2$ by the determinant of the real-linear map. Thus their angular cotangent is at most

$$
\frac{-1-r^2+4r}{\sqrt3(1-r^2)}
\le \frac{13}{35\sqrt3}.
$$

The first expression increases on $[0,4/11]$. Equivalently the cosine of any two distinct $z$ is at most $13/62$.

### 3.3 The imaginary parts require a cosine of at least 2/9

Write $R=|Z|^2$ and $u=-\Re(\bar p Z)$. Since $H\succeq vv^\dagger$ and $\operatorname{tr} H=2$, its larger eigenvalue lies between $\|v\|^2$ and two. Therefore $0\le D\le2S$ where

$$
D=\det H=11u/3-121R/36-b^2,\qquad
S=2-\|v\|^2=4u/3-29R/9+4b^2.
$$

The $u$ terms cancel in

$$
0\le D+(11/3)(2S-D)=32(b^2-11R/24).
$$

As $\|\xi\|^2=4R/3$, this forces $(n^T\xi)^2\ge(11/18)\|\xi\|^2$. If all three $\xi$ are nonzero, two of them have the same sign of projection onto $n$. For their unit vectors the axial contribution to the dot product is at least $11/18$ and the transverse contribution at least $-7/18$. Their cosine is at least $2/9$.

The corresponding $z$ have the same cosine by section 1, yet

$$
\frac29-\frac{13}{62}=\frac7{558}>0 .
$$

This is impossible. Thus $A=B=0$ and every $z,\xi$ vanishes. Now $C=I+M(y)$ has diagonal one, so each $|y_j|\le1$ by its principal minors. Since $\|y\|^2=3$, each coordinate is a sign. Its determinant requires positive sign product. Each $G$ is a native rank-two plane output and section 2 fixes its whole operation. The four labels occupy distinct planes by their pairwise dot products.

For these operations $32(C_i^{\rm face})^\dagger C_i^{\rm face}=G_i$ by multiplication. Taking traces and summing gives $T=3/32$. The three pair agreements sum to $3/4+17/48$ and each constant triple has probability $9/256$. Thus $q=3/4+17/48-3(4)(9/256)=131/192$.

## 4. How much pair information did the proof use?

Given the fixed channel, uniform one-label probabilities and a singular output at label 0, it suffices to check the four self-pair probabilities at both separations and the adjacent probabilities from label 0 to the others. The self-pairs give $\|y_i\|^2=3$ and $\|z_i\|^2=2\|\xi_i\|^2$. Section 2 applies to label 0, which has no residuals. Its adjacent pairs therefore give $y_0^Ty_j=-1$. The other three projected unit vectors sum to zero, forcing the equilateral triangle. The other three residuals also sum to zero in each family, so their norms determine their pairwise dot products by polarization. This recovers everything used in section 3. No minimality of this list is claimed.

**Why the other labels matter.** One additional branch can pass its individual tests while having nonzero residuals. In section 3 take

$$
y=(-5,1,1)^T/3,\quad z=(2,-1,-1)^T/2,\quad \xi=(5,13,13)^T/22.
$$

The resulting $C$ and the remaining $4I-\mathbf1\mathbf1^T-C$ are positive definite by their leading minors. Assign half of the latter matrix to each of the last two labels, always using $d_r=2\sum b_{rj}$. Together with the first plane this realizes the channel. The first two labels pass their self-pair tests and the first plane has its correct pairs with all labels. The last two fail their own self-pair tests. The [exact script](exact.py) checks this example. Positivity of just one of the three remaining branches would not justify the collective inference.

## 5. Is a loss inevitable anywhere in a finite record?

From a positive definite input $X$, the inequalities $mI\preceq X\preceq MI$ with $m>0$ imply

$$
mG_i\preceq\Psi_i(X)\preceq M G_i .
$$

Hence a first exact loss of rank after any finite number of labels requires a singular $G_i$. Conversely, in the plane model any two native normals have nonzero overlap. Projection onto the next plane is injective on the preceding plane because the next normal does not lie in the preceding plane. Starting from $I/3$, the rank is exactly two after every nonempty word, with the last label determining the missing direction. Every other calibrated instrument has rank three after every finite word. Conditioning here describes a mathematical prediction, with no assertion that an interaction is initiated.

### A rival that never gets arbitrarily close to a missing direction

Use the [earlier real alternative](https://github.com/proteinfoldingengine/WetLabEngine/blob/389c994c3847bef1cca9e735d35a81d6561bb623/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/stationary-selection/README.md). Let $\mathcal D(X)=\sum_s N_s X N_s$ and

$$
R_s(X)=k\left[X/24+\tfrac12(N_s+I/2)X(N_s+I/2)+\mathcal D(X)/8\right].
$$

These maps sum to $\Phi$. Their outputs on $I$ are $I/8+kN_s=I/2-kP_s$. Thus the centered outputs reverse sign together, leaving $T$ and all pair probabilities unchanged. The three-position rate is $229/384$.

For positive $X$, $R_s(X)\succeq(3/64)\mathcal D(X)$. Since distinct normals have squared overlap $1/9$ and $\sum N_s=4I/3$,

$$
\mathcal D^2(X)=\tfrac89\mathcal D(X)+\tfrac{16}{81}\operatorname{tr}(X)I.
$$

Consequently $R_j(R_i(X))\succeq \operatorname{tr}(X) I/2304$ for every label pair. The largest effect eigenvalue is $1/2$, so the two-step trace is at most $\operatorname{tr}(X)/4$. After normalization the minimum eigenvalue is at least **$1/576$**, independently of the input to those last two steps. After the first label alone from $I/3$ it is $1/6$. Thus this rival avoids even asymptotic loss along arbitrary words. The bound is conservative.

A different rival, $F_s(X)=X/8+kN_s X N_s$, gives $q=113/192$. Repeating the same label $m$ times from $I/3$ yields the normalized state $(4^mN_s+P_s)/(4^m+2)$. It approaches a singular limit while staying full rank at every finite depth. A small eigenvalue is insufficient for the exact implication. No finite-resolution inference is claimed.

## 6. Reproduction and limits

The angle proof, partial-calibration control and finite-word extension were developed in exploratory work. [exact.py](exact.py) checks the complex kernel calculation, coefficient lifting, determinant identity, angular constants, channel and spectral formulas, probabilities, local control and uniform bound. [check.py](check.py) starts with the [pinned projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py). It checks complex coordinate changes and enumerates all 21,844 nonempty words through length seven for each of three models. The proof for arbitrary finite length is analytic.

Use Python 3.12, SymPy 1.14 and NumPy 2.3 with assertions enabled. Put the pinned source alongside the scripts and compare standard output to [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
OPENBLAS_NUM_THREADS=1 python3 check.py history_algebra.py
~~~

The single remaining sufficient condition in this argument is an exact zero in a conditional output from a full-rank input. The calibrated relationships permit its absence. The converse question of whether the exact scalar $q=131/192$ alone determines the operations outside the minimum-strength class is not answered. No experimental validation, physical initiation, adoption, independent endorsement or priority is claimed.
