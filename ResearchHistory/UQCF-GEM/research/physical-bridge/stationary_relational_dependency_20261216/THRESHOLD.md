# When does unavoidable overlap constrain every cross pair?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Parent study](OCCUPATION.md) · [Cross-pair proof](CROSS_PROOF.md) · [Local fidelity](LOCAL_FIDELITY.md) · [Checks](threshold_checks.py) · [Recorded output](threshold_checks.txt)

**Overlap alone leaves room for commuting alternatives.** For alternatives compared on the same system, root fidelity below $T=\sqrt{3009}/67\approx0.818722$ forces noncommuting reductions on all 272 cross pairs. If each alternative admits an independent choice of phase, one of just two relative signs always gives fidelity at least $T$. The meaning of the comparison therefore matters.

## 1. Which alternatives are being compared?

Keep the two groups of 16 and 17 sites in the [parent study](OCCUPATION.md). Each group has a vacuum and one allowed excitation direction. Compatible states have the two fixed group marginals

$$
\alpha=\operatorname{diag}(b,a),\qquad
\beta=\operatorname{diag}(a,b),\qquad
a=8/67,\quad b=59/67,\quad r=b-a=51/67 .
$$

In logical order $00,01,10,11$ every compatible state has the same diagonal as

$$
D(d)=\operatorname{diag}(d,b-d,a-d,d),\qquad 0\le d\le a.
$$

Write $F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$ for **root fidelity**. The parent proves $F\ge r$. A cross pair consists of one site from each group. By the [sharp threshold proof](CROSS_PROOF.md), two distinct compatible states give distinct reductions on every cross pair. If the reductions commute on even one pair, they commute on all of them and

$$
F(\rho,\sigma)\ge T=\sqrt{br}.
$$

The pair $D(0),D(a)$ attains $T$. Continuous variation from $D(a)$ toward $D(0)$ with the first state fixed gives commuting examples at every fidelity in $[T,1)$. Commutation here means that the two reduced density matrices at the same pair of sites have a common orthonormal eigenbasis.

## 2. Overlap is compatible with both outcomes

**A full-rank commuting example.** Choose $D(a/4)$ and $D(3a/4)$. Their diagonals are $(2,57,6,2)/67$ and $(6,53,2,6)/67$. Their spectra differ and their cross-pair reductions are diagonal in the same basis. Their fidelity is

$$
F=\frac{6\sqrt3+\sqrt{3021}}{67}\approx0.9754616295531111.
$$

**Noncommuting examples throughout $[r,1)$.** Let $P_\pm=|\psi_\pm\rangle\langle\psi_\pm|$ with $|\psi_\pm\rangle=\sqrt b\,|01\rangle\pm\sqrt a\,|10\rangle$. Use the product $\pi=\alpha\otimes\beta$ and the family

$$
\rho_t=(1-t)P_+ + t\pi,\qquad
\sigma_t=(1-t^2)P_- + t^2\pi,\qquad 0\le t\le1.
$$

Both marginals stay fixed. For $t<1$ the $01,10$ entry of the difference is $(2-t-t^2)\sqrt{ab}>0$. The [commutation criterion](CROSS_PROOF.md) requires a diagonal difference for any commuting cross pair. Thus all 272 pairs have noncommuting reductions. Fidelity is continuous, equals $r$ at $t=0$ and equals one at $t=1$, where the states coincide. Every intermediate value occurs.

For $0<t<1$ both states have full rank and their spectra differ. Indeed, put $u=ab$. For either sign, $\operatorname{Tr}(P_\pm\pi)=1-3u$ and $\operatorname{Tr}\pi^2=(1-2u)^2$. The purity of the mixture obeys

$$
\frac{d}{ds}\operatorname{Tr}\!\left[((1-s)P_\pm+s\pi)^2\right]
=-2u[3-(2+4u)s]\le-2ur^2<0,\qquad 0\le s\le1 .
$$

Since $t^2<t$, the two purities differ. Separate changes of basis cannot identify these states. Even independent rephasings preserve the unequal magnitudes $(1-t)\sqrt{ab}$ and $(1-t^2)\sqrt{ab}$ of the two $01,10$ entries, so the difference remains nondiagonal. In particular, the commuting example above has the same fidelity as some full-rank pair with noncommuting reductions everywhere.

## 3. What if the alternatives can be rephased independently?

A common change of basis leaves fidelity unchanged. To test an independent phase choice, keep $\rho$ fixed and compare $\sigma$ with its other representative $Z_L\sigma Z_L$, where $Z_L=\operatorname{diag}(1,1,-1,-1)$ changes the sign of the left excitation. Both representatives preserve the prescribed marginals.

**Two-sign bound.** For every compatible pair,

$$
\frac{F(\rho,\sigma)+F(\rho,Z_L\sigma Z_L)}{2}\ \ge\ \sqrt{br}.
$$

Equality holds precisely when the two diagonal parameters are $0$ and $a$ in either order. In particular, if one relative sign gives $F<T$, the other gives at least $2T-F>T$.

**Proof.** Let $V$ embed the $00,01$ plane, put $P_0=VV^\dagger=(I+Z_L)/2$, and write $R_0=V^\dagger\rho V$, $S_0=V^\dagger\sigma V$. Unitary invariance and the triangle inequality for the trace norm give

$$
\begin{aligned}
\frac{F(\rho,\sigma)+F(\rho,Z_L\sigma Z_L)}2
&=\frac{\|\sqrt\rho\sqrt\sigma\|_1+\|\sqrt\rho Z_L\sqrt\sigma\|_1}2\\
&\ge\|\sqrt\rho P_0\sqrt\sigma\|_1
=\|\sqrt{R_0}\sqrt{S_0}\|_1 .
\end{aligned}
$$

The last equality follows by polar decomposition of $\sqrt\rho V$ and $\sqrt\sigma V$. The partial isometries preserve the nonzero singular values on the respective supports, including for singular blocks. These blocks retain their original weights.

Write $d,e$ for the diagonal parameters of $\rho,\sigma$, and $x=\rho_{00,01}$, $y=\sigma_{00,01}$. The right marginal is diagonal, so $x=-\rho_{10,11}$. Positivity of the $10,11$ block gives $|x|^2\le d(a-d)$, and similarly $|y|^2\le e(a-e)$. In particular,

$$
\det R_0=d(b-d)-|x|^2\ge rd,\qquad \det S_0\ge re.
$$

Squaring the sum of the two singular values and using $|xy|\le a\sqrt{de}$ gives

$$
\begin{aligned}
\|\sqrt{R_0}\sqrt{S_0}\|_1^2
&=\operatorname{Tr}(R_0S_0)+2\sqrt{\det R_0\det S_0}\\
&\ge de+(b-d)(b-e)+2(r-a)\sqrt{de}.
\end{aligned}
$$

Subtracting $br$ from this lower bound gives

$$
\frac b a(a-d)(a-e)+(b-2a)\left(2\sqrt{de}-\frac{de}{a}\right)\ge0 .
$$

Here $b>2a$ and $0\le\sqrt{de}\le a$. Both terms vanish together only at $\{d,e\}=\{0,a\}$. At $d=0$ the first state is supported on $01,10$. At $e=a$ the second has zero row and column at $10$ and weight $r$ at $01$. Thus the product of square roots factors through $|01\rangle\langle01|$ and its sole nonzero singular value is $\sqrt{br}$ for either sign. Interchanging the states gives the other corner.

## 4. Physical scope

The threshold tests alternatives whose relative phase is fixed. If the comparison allows independent rephasing, maximizing fidelity over the available phases always reaches at least $T$. This leaves the commutation question open at that value and above. A sign choice can raise fidelity even when the alternatives remain distinct and the reductions still fail to commute.

The groups, their common site structure and their marginal states are inputs. The parameter $t$ indexes examples. The two signs compare mathematical representatives without prescribing any physical operation, phase reference, measurement or time evolution. The conclusions concern constraints on existing alternatives. They do not require another alternative to exist or any event to occur.

The [checks](threshold_checks.py) reproduce the diagonal example's fidelity in the noncommuting family at $t\approx0.7801698143$. Reversing the second sign raises its fidelity to approximately $0.9969650329$. Replacing the minus sign in $|\psi_-\rangle$ with $i$ gives a match at $t\approx0.6903024280$ for both choices of sign. In that case the two choices are complex conjugates and the first state is real. The [recorded output](threshold_checks.txt) checks all 272 commutators for each comparison. These are finite numerical tests. The inequalities and continuity arguments establish the stated ranges.
