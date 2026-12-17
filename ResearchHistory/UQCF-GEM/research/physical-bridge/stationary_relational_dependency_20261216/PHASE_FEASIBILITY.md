# Which phases are compatible with the same magnitudes?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Overview](PHASES.md) · [Previous phase calculation](PHASE_GAP.md) · [Checks](feasibility_checks.py) · [Output](feasibility_checks.txt)

**The magnitudes of existing matrix entries can exclude every real completion, even when a positive definite complex completion exists.** At the boundary, consistency can fix a relative phase up to complex conjugation. The inherited group states alone leave these magnitudes free. The following examples investigate what their values *would* imply. No eigenspectrum, rank or purity is supplied.

## 1. Exact test for any phase assignment

Use the local eigenbases of the [two groups](CONSISTENCY.md#1-inputs-and-result) with marginals $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$, $0<a<b$, $a+b=1$. Write $d=\rho_{00,00}=\rho_{11,11}$, $A=a-d$, $B=b-d$, so $0\le d\le a$. The two independent local phase conventions make $L=\rho_{00,01}=l$ and $M=\rho_{00,10}=m$ real and nonnegative. In order $00,11,01,10$ the matrix then has blocks

$$
\rho=\begin{pmatrix}E&C\\ C^\dagger&O\end{pmatrix},\quad
E=\begin{pmatrix}d&z\\\bar z&d\end{pmatrix},\quad
C=\begin{pmatrix}l&m\\-m&-l\end{pmatrix},\quad
O=\begin{pmatrix}B&w\\\bar w&A\end{pmatrix}.
$$

Write $t=|z|$, $W=|w|$. If $t>d$ there is no completion. For $t<d$, put

$$
D=d^2-t^2,\quad k=\frac{d(l^2+m^2)+2lm\operatorname{Re}z}{D},
\qquad q=\frac{2dlm+l^2z+m^2\bar z}{D}.
$$

Then the exact positivity conditions are

$$
k\le A,\qquad |w-q|^2\le(A-k)(B-k).
$$

Indeed E is positive definite. Completing the square leaves the residual block $O-C^\dagger E^{-1}C$, whose diagonal entries are $B-k,A-k$ and upper off-diagonal is $w-q$. Strict inequalities give positive definiteness. When $W|q|>0$, the second inequality bounds the cosine of the phase difference between w and q from below by $(W^2+|q|^2-(A-k)(B-k))/(2W|q|)$. Otherwise the same inequality applies directly.

**Singular case.** For $t=d$ the columns of C must belong to the range of E. Otherwise the quadratic form is negative for some vector with arbitrarily large component in its kernel. If $C=0$, require only $W^2\le AB$. For nonzero C, range inclusion requires $d>0$, $z=-d$ and $l=m>0$. Completing the square on the one-dimensional range gives the same test with $k=q=l^2/d$. This also covers $d=0$ by the zero-C case. A missing entry has no phase.

## 2. Exact test with only the magnitudes fixed

Assume $t<d$. As z ranges over its circle, k ranges over

$$
[k_-,k_+],\qquad k_\pm=\frac{d(l^2+m^2)\pm 2lmt}{D}.
$$

By the determinant of $C^\dagger E^{-1}C$, put

$$
c=\frac{|l^2-m^2|}{\sqrt D},\qquad Q(k)=|q|=\sqrt{k^2-c^2},\qquad
R(k)=\sqrt{(A-k)(B-k)}.
$$

For each $k\in I=[k_-,k_+]\cap[c,A]$ a phase of w is possible exactly when $|W-Q(k)|\le R(k)$. This is the intersection of a circle of radius W about zero and a closed disk of radius R about q. Recover z from k when $lm>0$ and choose either sign of its imaginary part. If $lm=0$, k is independent of that angle.

An empty I means no completion. Otherwise all attainable W form one interval. Its lower end is $\max(0,Q-R)$ at the least k in I. Its upper end is $Q+R$ at the point of I nearest

$$
k_*=\frac{c(A+B)}{B-A+2c}.
$$

Indeed $Q-R$ is increasing. On the interior $Q+R$ increases until $k_*$ and decreases thereafter, by comparing $k/Q$ and $(A+B-2k)/(2R)$. For $c=0$ the maximum is at the left endpoint. The intervals at each k have continuous endpoints and contain $Q(k)$, so their union is connected. At an interior maximum $Q+R=\sqrt{(A-c)(B+c)}$.

**Real completions.** In this gauge one need only test $z=\pm t$ and $w=\pm W$. Any state real after local rephasing can also have L and M made nonnegative by real sign changes. At either real z choice, q is real, so the optimum sign of w is immediate. This comparison covers existence of a real description in the constituent eigenbases. It does not restrict arbitrary changes of the subsystem structure.

## 3. A forced complex phase and a sharp boundary

Use the inherited $a=8/67$, $b=59/67$. For readability **multiply the whole matrix by 67** throughout this section. Use the following magnitudes in the scaled matrix.

$$
d=A=4,\qquad B=55,\qquad l^2=32/5,\quad m^2=8/5,\quad t=16/5 .
$$

Then $k_-=c=2$ and $k_+=82/9>A$. At $z=-t$ the center q is zero, giving the exact real limit $W\le\sqrt{106}$. At $z=+t$ even the diagonal condition fails. The full maximum is at $k_*=118/55$ and equals $\sqrt{114}$. Thus

| Scaled magnitude W | Feasibility |
|---|---|
| $0\le W\le\sqrt{106}$ | A real completion exists |
| $\sqrt{106}<W<\sqrt{114}$ | Every completion needs nonreal z in this gauge. A positive definite completion exists |
| $W=\sqrt{114}$ | Two conjugate possibilities in this gauge, both rank three |
| $W>\sqrt{114}$ | No physical state |

At the upper limit k must equal $k_*$ and w must be parallel to q. Substitution yields

$$
z=\frac{-844\pm12i\sqrt{431}}{275},\qquad
w=\frac{5\pm i\sqrt{431}}2,\qquad q=\frac4{55}w
$$

with corresponding signs. E has rank two and the residual has rank one. For every W in the open interval use the same z and rescale w to modulus W. The residual becomes positive definite because $Q=4\sqrt{114}/55<W<Q+R$. At $W=10.6$ the least eigenvalue after normalization is approximately 0.000179241.

The product $\rho_{00,01}\rho_{01,11}\rho_{11,00}=-lm\bar z$ in this convention is invariant under rephasing any of the basis vectors. Its imaginary part cannot vanish in the open interval or at the upper boundary. This is a consequence of positivity with the specified magnitudes. Complex conjugation leaves magnitudes and positivity unchanged, so these data alone cannot determine the sign of that imaginary part. None of these comparisons entails a physical transition.

## 4. Removing the joint occupation parameter

The necessity of a nonreal phase survives even if **d is left completely free**. Keep the inherited local states and just the four off-diagonal magnitudes in scaled units,

$$
l^2=32/5,\qquad m^2=8/5,\qquad t=16/5,\qquad 53/5\le W<\sqrt{114}.
$$

Section 3 supplies a positive definite complex witness at $d=4$. We now exclude real completions at every possible d, including ones with different joint occupations, rank or spectrum.

The necessary interval is $16/5\le d\le8$, from $d\ge t$ and $A=8-d\ge0$. First set $W=53/5$. For each $z=\pm16/5$ and $w=\pm53/5$ the scaled determinant is the quartic

$$
\left[(8-d)(59-d)-w^2\right]\,(d^2-t^2)
-(67-2d)(8d+32z/5)+2w(32d/5+8z)+(24/5)^2 .
$$

The [exact check](feasibility_checks.py) obtains these polynomials from the full matrices, counts roots over the closed interval by rational polynomial arithmetic, and checks the sign at $d=4$. All four have zero roots there and all four signs are negative. Thus every real candidate fails positivity.

A direct bound gives the same exclusion without root counting. The coefficient of z at fixed magnitude is $-(67-2d)32/5+16w<0$, so $z=-16/5$ maximizes the determinant. At that sign put $u=d-4\in[-4/5,4]$. Multiplying the determinant by 625 gives

$$
-22896+s u-u^2(214125+31875u-625u^2)
$$

with $s=-39600$ or $130000$ for negative or positive w. The parenthesis increases throughout the interval and is at least $188225$. Hence the expression is at most $-22896+130000^2/(4\cdot188225)<0$.

In fact z cannot be real even allowing complex w. For real z the center q is real, so replacing w by the closer of the two real signs at the same magnitude can only improve the Schur inequality. The singular case $d=t$ is excluded by $l\ne m$. For any feasible state $|q|\le k\le8-d\le24/5<53/5$. A real-z completion at larger W would therefore induce one at $W=53/5$ by decreasing W toward the real center. This proves exclusion throughout the stated range.

The four magnitudes are conditional inputs to this result. They are not consequences of the local data alone. No joint occupation value, sector weight, phase, global spectrum or purity has to be specified in this test.
