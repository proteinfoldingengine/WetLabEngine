# What does minimum commutator strength predict?

**R29 Supplement G · Draft research follow-up · 1 January 2027, Arizona**  
Aaron Spradlin directed the research. GPT developed the proof and verification code. [Exploratory scope](SCOPE.md) · [Symbolic checks](exact.py) · [Pattern enumeration](patterns.py) · [Numerical checks](check.py) · [Replay](REPLAY.txt)

**The existing information leaves two choices open.** The original channel and pair probabilities permit commutator strengths above $3/32$. Even at exactly $3/32$ they permit several predictions. For example, the opposite response gives $113/192$ instead of $131/192$.

**There is, however, an isolated maximum at the minimum.** In this calibrated qutrit model, assume the total commutator strength equals $3/32$. Then either the instrument is the original plane instrument up to relabeling and $q=131/192$ (68.22917%), or

$$
\boxed{q\le 87/128=67.96875\%.}
$$

Here $q$ is the probability of exactly two distinct labels among three successive reports. The guaranteed gap is $1/384$, about **0.26042 percentage points**. We do not claim the bound for the alternatives is tight. This theorem needs neither alignment of outputs to planes nor calibration of the reconstructed outputs. One singular output at the minimum forces all four original branches.

This is a conditional identification result. The hypotheses give no reason to maximize $q$, minimize the commutator strength, or physically produce a report.

## 1. Setting and the two counterexamples

Use the four sign vectors $v$ with entries $\pm1$ and product $+1$. Set $N_v=vv^T/3$, $P_v=I-N_v$, and $k=3/8$. Write $M(y)$ for the symmetric zero-diagonal matrix with entries $(23,31,12)$ given by $y$. Thus $P_v=(2I-M(v))/3$.

As in [#829](https://github.com/proteinfoldingengine/WetLabEngine/pull/829), fix a four-outcome instrument $\Psi_i$ on this one qutrit, with no extra persistent memory, from $I/3$. The same instrument defines each position. The unread channel and the full pair probabilities at separations $h=1,2$ are fixed to

$$
\Phi(X)=\sum_i\Psi_i(X)=k\sum_v P_vXP_v,\qquad
p(i,j;h)=\frac1{16}+\frac{4\mathbf 1_{i=j}-1}{96}(5/6)^{h-1}.
$$

We call these requirements calibration. They specify the statistical model for the prediction. They do not follow from the bare existence of a distinction. For outputs $G_i=\Psi_i(I)$ define the static quantity

$$
T=\sum_i\|[G_j-G_l,G_j-G_m]\|_F^2
$$

where $j,l,m$ are the three other labels. Section 3 of [the preceding proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/85f03e310ad9d3f89f1ae904abf4394df339d41d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/reconstruction-cycles/README.md) gives $T\ge3/32$. Its equality characterization is the only prior bound needed below. It applies to arbitrary complex Kraus matrices compatible with calibration. At equality the outputs have the form

$$
G_i=(2I-M(y_i))/8,\qquad y_i^Ty_j=4\mathbf 1_{i=j}-1 .
$$

The $y_i$ need not initially be native sign vectors. The earlier alignment premise restricted this freedom. All claims here that use this characterization remain conditional on its verification.

The original and reversed branches

$$
L_v(X)=kP_vXP_v,\qquad F_v(X)=X/8+kN_vXN_v
$$

have the same unread channel and pair laws. On $I$, their centered outputs are negatives of one another. Each commutator of differences is unchanged and both attain $3/32$. Their respective $q$ values are $131/192$ and $113/192$. Section 4 constructs a continuous family with varying $T$ and the same pair laws. These examples separately disprove compulsory orientation and compulsory attainment. More generally, if the state alone is given, even rescaling contrasts toward $I/4$ scales their total squared commutator strength by the fourth power. A universal positive scale cannot follow from their being nonzero.

## 2. At the minimum, one singular output fixes the instrument

All Kraus matrices in a branch belong to the complex span of the $P_v$. Indeed the four positive branch Choi matrices sum to that of $\Phi$, so their ranges lie in its range. Thus write each Kraus matrix as

$$
A_r=(d_r I+M(b_{r1},b_{r2},b_{r3}))/\sqrt{24}.
$$

The subscript for the branch is suppressed. These matrices are transpose symmetric, so the branch effect is $G^T$. At the minimum this equals $G$. Treat $d,b_1,b_2,b_3$ as vectors over the Kraus index, with real inner product given by the real part of the complex inner product. Let $a=\|d\|^2$, $C_{jl}=b_j\cdot b_l$, and $h=(C_{23},C_{31},C_{12})^T$. Matching the entries of $G$ gives

$$
C_{jj}=w,\quad a=6-2w,\qquad
2d\cdot b_j+h_j=-3y_j .
$$

The total coefficient Gram matrix over all branches is $\operatorname{diag}(16,4,4,4)$, since the original coefficient vectors are $(2,-v)^T$ and the matrix basis is independent. In particular $\sum_i w_i=4$ and $0\preceq C\preceq4I$ for each branch.

Write $Y=y_1y_2y_3$. Then $\det G=(1-Y)/256$. Since $\|y\|^2=3$, singularity requires $Y=1$, forcing $y$ to be one of the native sign vectors. In signed coordinates let it be $\mathbf1$. The identity $G=\sum_r A_r A_r^\dagger$ implies each $A_r^\dagger$ kills $\mathbf1$. By transpose symmetry and reality of $\mathbf1$, each $A_r$ kills it too. The three row sums now force all $b_j=-d/2$. This branch is exactly $L_{\mathbf1}$.

Its contribution removes the rank-one coefficient matrix of $(2,-1,-1,-1)^T$ from the total. The remainder kills $(1,-2,-2,-2)^T$, so each other branch obeys $d=2\sum_j b_j$. In such a branch $\mathbf1^T y=-1$ by the pair Gram matrix. Setting $V_0=\|\sum b_j\|^2=a/4$ and summing the three off-diagonal equations gives

$$
3=4V_0+(V_0-3w)/2.
$$

With $a=6-2w$ this forces $w=1$, $V_0=1$ and $\sum h_j=-1$. The individual equations reduce to $y_j=h_j$. Each $|h_j|\le1$, so $\|y\|^2=3$ forces equality throughout. Positivity of $C$ requires the three signs to have product $+1$. Thus every other branch is also a native plane branch. The pair Gram matrix makes the four labels distinct. This proves the claim.

## 3. Quantitative separation without alignment

The sum of the three pair agreement rates counts a triple with exactly two distinct labels once, a constant triple three times, and a triple with all labels distinct zero times. Since $3p(iii)=\operatorname{tr}(G_i\Psi_i(G_i))$ at the minimum,

$$
q=\frac34+\frac{17}{48}-\sum_i\operatorname{tr}(G_i\Psi_i(G_i)).
$$

Put $V=y^TCy$. For one branch define

$$
D=1536\big(\operatorname{tr}(G\Psi(G))-27/256\big)+w-1
=17-18Y-8w+V.
$$

For the second equality, $\operatorname{tr}G^3=(60-6Y)/512$ and $\operatorname{tr}G^3-\operatorname{tr}(G\Psi(G))$ equals half the sum of squared Frobenius norms of $[G,A_r]$, since effect and output agree. The commutator of $M(y)$ and $M(b_r)$ acts by the cross product with $y\times b_r$, giving $(9w-V)/1536$ for that half-sum. The correction $w-1$ sums to zero over the four labels. Consequently

$$
\sum_i D_i=1536(131/192-q).
$$

Each native branch has $D=0$. We prove $D\ge1$ for every other branch.

### 3.1 Products at most $1/9$

The eigenvalues of $C$ lie in $[0,4]$ with mean $w$. Their sum of squared deviations from the mean is $2\|h\|^2\le32/3$. This convex quadratic takes its maximum over the cube at a vertex, as is seen by maximizing one coordinate at a time. Thus $|y\cdot h|\le4$. Dotting the output equations with $y$ gives

$$
2\sqrt{aV}\ \ge\ 9+y\cdot h\ \ge\ 5.
$$

Then $D=-7-18Y+4a+V\ge3-18Y\ge1$ for $Y\le1/9$.

### 3.2 A nonzero angular separation for the remaining branches

For $Y>1/9$ conjugate by a sign diagonal to make $y$ positive. This transformation preserves the original set of planes, $w$ and $Y$. Put $s=\sum y_j$, $\delta=3-s$, $H=(s^2-3)/2$. By the arithmetic-geometric mean applied to $y_2y_3,y_3y_1,y_1y_2$, we have $H^3\ge27Y^2>1/3$, so $s>209/100$.

Let $m=\sum_j b_j/3$, $r_j=b_j-m$, $R=\sum\|r_j\|^2$ and $e=d+2m$. Evaluating $G$ on $\mathbf1/\sqrt3$ gives

$$
\|e\|^2+R/3=2\delta .
$$

Define $\ell_j=\|r_j\|^2-R/3$. Since the $b_j$ have equal squared length, $2m\cdot r_j=-\ell_j$. Also $h_j=w-R/2+3\ell_j/2$. Subtracting the mean from the three output equations gives

$$
-3(y_j-s/3)=2e\cdot r_j+(7/2)\ell_j.
$$

For three real numbers $z_j$ summing to zero, $\sum z_j^4=(\sum z_j^2)^2/2$. Apply this coordinatewise to the real and imaginary parts of the $r_j$ and use the triangle inequality on their centered squared lengths to obtain $\|\ell\|\le R/\sqrt6$. It follows that

$$
3\sqrt{2\delta-\delta^2/3}\le
2\|e\|\sqrt R+\frac{7R}{2\sqrt6}
\le2\sqrt6(\|e\|^2+R/3)=4\sqrt6\,\delta.
$$

The second inequality has slack $(2\sqrt6\|e\|-\sqrt R)^2/(2\sqrt6)$. Squaring yields $\delta=0$ or $\delta\ge2/11$. The former is the native plane. Thus every nonplane in this case has $s\le31/11$.

### 3.3 From the angle to the probability

Let $\beta_j=w-h_j=\|b_l-b_m\|^2/2$ for the other two coordinates, and $\beta=\sum\beta_j=3R/2\le9\delta$. Then $\|\sum b_j\|^2=9w-2\beta$. Summing the output equations and applying Cauchy-Schwarz gives

$$
3s+3w-\beta\le 2\sqrt{a(9w-2\beta)}
\le2a+(9w-2\beta)/2 .
$$

Thus $w\le6(4-s)/5$.

Set $p=(y_2y_3,y_3y_1,y_1y_2)$ and $u=\sqrt{H^2-3sY}$. The diagonal matrix with entries $p_j$, compressed to the plane perpendicular to $\mathbf1$, has eigenvalues $(H\pm u)/3$. Its trace on the plane is $2H/3$ and the product is $sY/3$. The cyclic differences $b_2-b_3,b_3-b_1,b_1-b_2$ sum to zero. Apply the larger eigenvalue bound coordinatewise to obtain

$$
\sum_j p_j\beta_j\le (H+u)\beta/3\le3\delta(H+u).
$$

Using $V=s^2w-2\sum p_j\beta_j$ and the identity

$$
18(1-Y)-6\delta(H+u)=
\frac{9\delta(3s-1)}{2s}+\frac{3(s^2-3s+2u)^2}{2s},
$$

we obtain, since $8-s^2>0$ on this interval,

$$
D\ge f(s)=\frac{9(3-s)(3s-1)}{2s}-1-(8-s^2)\frac{6(4-s)}5 .
$$

Here $f''(s)=-27/s^3+(48-36s)/5<0$. The minimum on the closed interval occurs at an endpoint. Both bounds exceed one,

$$
f(209/100)=523208017/522500000,\qquad
f(31/11)=223259/206305.
$$

This completes the per-branch bound. By section 2, any competing instrument has **four** nonplane branches. Therefore $131/192-q\ge4/1536=1/384$. The bound is on ideal probabilities. A finite observed fraction can fluctuate across it.

## 4. What remains possible

Use the basis $B_0=I$, $B_j=M(e_j)$ and the coefficient convention $\Psi_v(X)=\sum_{j,l=0}^3 (R_v)_{jl}B_j X B_l/24$. Positive semidefinite $R_v$ give completely positive branches. Their sum must be $\operatorname{diag}(16,4,4,4)$ for the original unread map.

### 4.1 Minimum strength still permits other orientations

Here is an example that would be excluded by requiring alignment. Let

$$
U=\frac1{13}\begin{pmatrix}12&-5&0\\5&12&0\\0&0&13\end{pmatrix},
\quad C_v=(I+vv^T)/8,\quad z_v=(6Uv-v)/32,\quad
R_v=\begin{pmatrix}4&8z_v^T\\8z_v&4C_v\end{pmatrix}.
$$

The sum is correct. Each coefficient matrix is positive definite since $1/4-z_v^TC_v^{-1}z_v=3173/86528>0$. The outputs $G_v=I/4+M(Uv)/8$ have the calibrated real contrast Gram matrix and therefore all the original pair laws. Their strength is $3/32$. Direct multiplication gives $q=39677/64896$, about **61.13936%**. This exceeds the 60.06826% ceiling of the earlier, more restrictive aligned alternative class. The present bound applies even here.

### 4.2 The strength can vary while the prediction stays fixed

Scale the perturbation of [#834](https://github.com/proteinfoldingengine/WetLabEngine/pull/834) by $-1\le t\le1$. Write $J_v=\operatorname{diag}(1,v_1,v_2,v_3)$ and take

$$
R_v(t)=\tfrac14(J_v R J_v+t v_3\Delta),\quad
R=\begin{pmatrix}16&5&5&5\\5&4&2&2\\5&2&4&2\\5&2&2&4\end{pmatrix},\qquad
\Delta=\begin{pmatrix}0&0&0&0\\0&1&\mathrm i&0\\0&-\mathrm i&-1&0\\0&0&0&0\end{pmatrix}.
$$

Both endpoints are positive definite by the leading principal minors, hence so is every convex combination. The sum is independent of $t$. The outputs equal $F_v(I)+tv_3 Z/96$ with

$$
Z=\begin{pmatrix}-1&-\mathrm i&0\\ \mathrm i&1&0\\ 0&0&0\end{pmatrix}.
$$

The branch effect is the transposed output. Because $\Phi(Z)=Z/2$, $\operatorname{tr}(Z^T Z)=0$ and $\operatorname{tr}(F_v(I)^TZ)=0$, the pair law at **every separation** is unchanged. Expanding the commutators and repeated probabilities gives

$$
T(t)=\frac3{32}+\frac{t^2}{1152},\qquad
q(t)=\frac{229}{384}.
$$

Thus there is a continuum of calibrated strengths above the minimum, including values arbitrarily close to it. A separate complex construction in [#829](https://github.com/proteinfoldingengine/WetLabEngine/blob/389c994c3847bef1cca9e735d35a81d6561bb623/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification/stationary-selection/README.md) can approach the plane probability arbitrarily closely while keeping full support. The gap of section 3 cannot be applied when minimum strength is only approximate.

### 4.3 Five consecutive positions first reveal the change if label names are discarded

In the family of section 4.2, record only which positions have equal labels. For example, ABCBA pools all words of that form with A, B and C distinct. We found the following counts by expanding every word with integer polynomial coefficients.

| Consecutive positions | Possible equality patterns | Probabilities varying with $t$ |
|---:|---:|---:|
| 1 | 1 | 0 |
| 2 | 2 | 0 |
| 3 | 5 | 0 |
| 4 | 15 | 0 |
| 5 | 51 | 51 |

For reproducibility, [patterns.py](patterns.py) represents the real and imaginary parts separately, begins at $I$ and applies the integer constant and linear parts of $96\Psi_v$ to each polynomial coefficient. It sums traces within each pattern and divides by $3\cdot96^n$. This exhausts all $4^n$ strings at each length $n$, using four possible labels. The strongest individual change is

$$
\Pr(\mathrm{ABCBA})=\frac{2897}{221184}+\frac{95}{21233664}\,t^2.
$$

The [second calculation](exact.py) sums the allowed middle branch as $\Phi-\Psi_A-\Psi_B$ and checks six rational parameter values, sufficient for a polynomial of degree at most five. The total variation distance between the five-position pattern laws at $t$ and $0$ is $211t^2/5308416$. Even at $|t|=1$, the ABCBA change is only about **4.47 per million**. This is a mathematical discriminator within this specific family. It is not a proposed practical sample size or a universal five-position threshold.

With names retained, changes already appear at three positions. Ordering the four signs as $(+++),(+--),(-+-),(--+)$ and numbering them from zero gives $\Pr(001)=79/4608+5t/18432$. The complete labeled four-position law is a stronger constraint than the 15 equality-pattern probabilities.

## 5. Scope and verification

The result isolates the plane value **conditional on exact minimum strength**. Within that class a true probability above $87/128$ would identify the plane rule, including the elimination of a direction at each outcome. The elimination can equivalently be certified by one singular output in this class. Calibration itself does not require either observation. No physical initiation, automatic maximization, experimental finding or priority claim follows.

The exploratory work changed the proof strategy after [scope capture](SCOPE.md). The coefficient adjustment $w-1$, the single-plane argument, the five-position test and the rational rotated example are follow-ups. The proof uses inequalities, with direct matrix checks for the examples. The numerical tests include positive complex coefficient matrices, arbitrary label permutations and direct propagation starting from the [archived source](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py). Neither enumeration of examples nor a numerical search proves the general inequality.

Place the pinned source alongside the scripts. Use Python 3.12, SymPy 1.14 and NumPy 2.3 with assertions enabled. Compare standard output with [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
python3 patterns.py
python3 check.py history_algebra.py
~~~

Draft for independent review. The adopted edition is unchanged.
