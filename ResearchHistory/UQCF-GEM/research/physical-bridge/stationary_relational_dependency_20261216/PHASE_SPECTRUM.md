# What if the entire spectrum and all entry magnitudes are supplied?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Overview](PHASES.md) · [Earlier gap calculation](PHASE_GAP.md) · [Symbolic checks](phase_spectrum_checks.py) · [Results](phase_spectrum_checks.txt)

**These additional data restrict the invariant phases to a finite list. They can leave several possibilities, even when the full partial-transpose spectrum is also known.** A single additional scalar from the square of the density usually resolves this list up to complex conjugation. Two such scalars always suffice. The inherited constraints alone do not supply the spectrum or the entry magnitudes.

## 1. Coefficients and phase choices

Use the local eigenbases of the two matched groups with the ordering in the [previous study](PHASE_GAP.md). Local phase conventions can make $L=l\ge0$ and $M=m\ge0$. Put $z=x+iy$, $w=u+iv$, $\alpha=b-2d$, $\beta=a-2d$, $\tau=\alpha+\beta$, and $K=\alpha\beta$. Then

$$
H=\rho-dI=
\begin{pmatrix}
0&l&m&z\\
l&\alpha&w&-m\\
m&\bar w&\beta&-l\\
\bar z&-m&-l&0
\end{pmatrix}.
$$

Set $s=l^2+m^2$, $D=l^2-m^2$, $Z=|z|^2$ and $W=|w|^2$. Expanding $P(q)=\det(qI-H)=\sum_j P_j q^j$ gives

$$
\begin{aligned}
P_4&=1,\quad P_3=-\tau,\quad P_2=K-2s-Z-W,\\
P_1&=\tau(s+Z)+4lm(x-u),\\
P_0&=D^2-Z(K-W)+2sxu+2Dyv-2lm\tau x.
\end{aligned}
$$

For a prescribed nonnegative spectrum of trace one, obtain the target polynomial from the shifted roots $\lambda_i-d$. Check the diagonal, the given marginals and the first three coefficients. Write $B=(P_0-D^2+Z(K-W))/2$.

**Both l and m positive.** Set $c=[P_1-\tau(s+Z)]/(4lm)$. The remaining conditions are

$$
u=x-c,\qquad
[B-sx(x-c)+lm\tau x]^2=D^2(Z-x^2)[W-(x-c)^2].
$$

Keep only real roots with $x^2\le Z$ and $u^2\le W$. Restore $y^2=Z-x^2$, $v^2=W-u^2$ and enforce $Dyv=B-sxu+lm\tau x$ with its sign. These tests are sufficient because the resulting Hermitian matrix has the requested nonnegative spectrum. For $D\ne0$ the quartic has leading coefficient $4l^2m^2$, and each root allows at most two sign choices related by simultaneous complex conjugation. For $D=0$ use the unsquared quadratic $B-sxu+lm\tau x=0$, with at most four sign choices per root. In either case at most eight profiles remain, counting conjugates separately. If z or w vanishes its angle is undefined, and no sign is assigned to a zero imaginary part.

**Missing entries.** For $lm=0$ require $P_1=\tau(s+Z)$. If only l is positive then $B=l^2\operatorname{Re}(z\bar w)$. If only m is positive then $B=m^2\operatorname{Re}(zw)$. When $ZW>0$ each case fixes the cosine of the one remaining invariant phase, requiring $|B|\le s\sqrt{ZW}$. The unused local rephasing removes the other angle. When $ZW=0$ or $l=m=0$, require $B=0$. In these last cases all remaining phases can be removed by local conventions. This list concerns the phases of nonzero matrix entries in the two logical groups. It does not count fixed signs already built into the marginal constraints.

## 2. Which extra numbers help?

The partial transpose on the second group exchanges z and w in this real l,m gauge. Its shifted polynomial $Q$ obeys

$$
Q(q)-P(q)=[\tau(W-Z)-8lm(x-u)]q+K(Z-W)+2lm\tau(x-u).
$$

The given data already fix the right side. Thus even every eigenvalue of the partial transpose leaves all the phase alternatives intact.

For $lm>0$, positivity implies $d>0$. Instead consider two entry magnitudes of $\rho^2$,

$$
\begin{aligned}
J&=|(\rho^2)_{00,11}|^2=4d^2Z+4l^2m^2-8dlm x,\\
J_2&=|(\rho^2)_{00,01}|^2=[bl+m(u-x)]^2+m^2(v+y)^2.
\end{aligned}
$$

Both are unchanged by rephasing. For example $J=\operatorname{Tr}(F_{00}\rho^2 F_{11}\rho^2)$ with the product eigenprojectors of the groups. These are algebraic properties of one state. Neither a chosen purity nor physical copies are required.

J fixes x and hence u, both unsigned imaginary parts, and the [earlier invariant](PHASE_GAP.md) $T=-lm x$. For $D\ne0$ the constant coefficient fixes $yv$, leaving at most conjugation. When $D=0$, $J_2$ supplies the missing product $yv$ through $(v+y)^2$. For $lm=0$ the previous one-angle classification already suffices. The conjugate ambiguity is genuine when a complex invariant remains, since all the data above are unchanged by conjugation.

## 3. Exact controls

Multiply each density by 1340. Use diagonal $(80,1100,80,80)$ and the matrix pattern from section 1. Every row's sum of absolute off-diagonal entries is less than 80, so every example is positive definite. Within each row of the table both states have identical entry magnitudes, both marginals, joint spectrum and partial-transpose spectrum.

| Scaled $(l,m)$ | First scaled $(z,w)$ | Second scaled $(z,w)$ | Distinguishing quantity |
|---|---|---|---|
| $(51,2)$ | $(20,20)$ | $(20i,-20i)$ | J differs and $J_2$ agrees |
| $(10,10)$ | $(20i,20i)$ | $(20i,-20i)$ | J agrees and $J_2$ differs |

The first pair has $1340^4 J$ equal to 8,976,016 and 10,281,616. The second has $1340^4 J_2$ equal to 139,400,000 and 139,240,000. The [SymPy replay](phase_spectrum_checks.py) verifies both polynomial identities and the controls with exact arithmetic.
