# A relative phase can decide whether a weak direction exists

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Overview](WEAK.md) · [Spectral limits](WIDTH.md) · [Symbolic and arithmetic checks](weak_checks.py) · [Results](weak_checks.txt)

**Result.** For the two matched groups, knowledge of the joint spectrum and the magnitudes of all matrix entries in the constituent eigenbases can leave the answer undecided. One additional real number, the real part of a product of three entries around a closed sequence, suffices to calculate every local gap. Two states below agree even on both full diagonal sector blocks and both singular values of the block between sectors. All four rays disagree with both constituent axes in each state. Only one of the two states has a weak direction.

## 1. A scalar test for an arbitrary state in the model

Use $A=\operatorname{diag}(b,a)$, $B=\operatorname{diag}(a,b)$, $a+b=1$, $0<a<b$, and $r=b-a$. In order $00,01,10,11$ the full form allowed by the two marginals is

$$
\rho=\begin{pmatrix}
d&L&M&z\\
\bar L&b-d&w&-M\\
\bar M&\bar w&a-d&-L\\
\bar z&-\bar M&-\bar L&d
\end{pmatrix}.
$$

Let $H=\rho-dI$, $P(x)=\det(xI-H)$ and define

$$
S=|L|^2+|M|^2,\quad D=|L|^2-|M|^2,\quad Z=|z|^2,\quad
T=\operatorname{Re}(\rho_{00,01}\rho_{01,11}\rho_{11,00})
=-\operatorname{Re}(LM\bar z).
$$

The three entries join $00$ to $01$, $01$ to $11$, and $11$ back to $00$ as matrix indices. Every arbitrary phase assigned to those basis vectors cancels. Equivalently, with $F_{ij}$ the product projectors defined by the local spectral order, $T=\operatorname{Re}\operatorname{Tr}(F_{00}\rho F_{01}\rho F_{11}\rho)$. This expression refers to a single state. The order inside the trace specifies a matrix product, with no sequence of physical events.

For a simple shifted root x the gap of the corresponding local reduction obeys

$$
\boxed{
g_x^2=
\frac{r^2}{P'(x)^2}
\left[D^2+(x^2-Z)^2+2S(x^2+Z)+8xT\right].
}
$$

For any nonzero x the formula gives the exact interval of T that would make $0<g_x<r$. The bracket must lie strictly between zero and $P'(x)^2$. For $x=0$ this level is insensitive to T. One must still check that proposed data have a compatible density.

**Proof.** Write $K(x)=\operatorname{adj}(xI-H)$. Expansion of the minors gives the diagonal difference of $\operatorname{Tr}_B K(x)$ and the off-diagonal entries of the A and B reductions,

$$
r(D+x^2-Z),\qquad r(z\bar L-Mx),\qquad r(Lx-z\bar M)
$$

respectively. For a simple eigenvalue $K(x)/P'(x)$ is its spectral projector. A two-by-two Hermitian matrix has squared eigenvalue difference equal to its squared diagonal difference plus four times the squared modulus of its off-diagonal entry. This gives the formula. The [count theorem](COUNT_THEOREM.md) ensures the same gap on B.

For multiplicity m the full projector is $mK^{(m-1)}(x)/P^{(m)}(x)$, directly from the pole of $(xI-H)^{-1}$. Thus the normalized projector uses just $K^{(m-1)}(x)/P^{(m)}(x)$. At a double root its squared normalized gap on A is $4r^2(x^2+|M|^2)/P''(x)^2$ and on B it uses $|L|^2$ in place of $|M|^2$. Equality implies $|L|=|M|$. At a triple root the normalized squared gap is $4r^2/P'''(x)^2$. These levels need no extra phase input once the magnitudes and spectrum are known. Multiply the normalized gap by m before applying the [third-level test](DIRECTION_BOUNDS.md).

## 2. Two alternatives with identical magnitudes

Use the inherited $r=51/67$ and put

$$
d=a/2,\qquad y=1/200,\qquad h=ry,\qquad e=\sqrt{h(r+h)},\qquad z=w=-h.
$$

For $0<t<1$ define

$$
l=\sqrt{\frac{rh}{1+t^2}},\qquad m=tl,\qquad p=\frac{2t}{1+t^2}.
$$

Here m is an entry magnitude. All four eigenvalues will be simple. For each of the two choices $\chi=t$ and $\chi=1/t$ let q be the unique root in $(p,1)$ of

$$
q=p+2\chi y(1-q^2),\qquad f(q)=q+i\sqrt{1-q^2}.
$$

The right side decreases in q, with values above p at p and below one at one. Use these entries in the matrix in section 1.

| State | $\chi$ | $L$ | $M$ |
|---|---:|---:|---:|
| A | $t$ | $l$ | $m f(q)$ |
| B | $1/t$ | $l f(q)$ | $m$ |

Both have the same marginals, diagonal and entry magnitudes. The two sector blocks on $00,11$ and $01,10$ are identical, including their phases. The block between them is

$$
C=\begin{pmatrix} L&M\\-\bar M&-\bar L\end{pmatrix}.
$$

Its singular values are $l+m,l-m$ for both choices. The real triple product is $T=hlmq$, which changes because the two q values differ. Its change excludes a mere rephasing of the local eigenvectors.

**Spectrum and completeness of the phase choices.** Write $L=u+iv$, $M=w_0+if_0$. With the fixed magnitudes in the table, expansion gives

$$
P(x)-(x^2-e^2)(x^2-rx-e^2)
=2[-2h^2(v^2+f_0^2)+hr(uw_0-vf_0)+4hvf_0x-2l^2m^2].
$$

The coefficient of x vanishes exactly when at least one of L and M is real. Changing both signs is a local rephasing preserving z and w. Choose the real entry positive. The remaining constant equation is precisely the corresponding equation for q. Complex conjugation changes no gap. Thus the two rows exhaust the gap possibilities for these extra data and the target polynomial.

The joint eigenvalues in ascending order are

$$
d-e,\quad d-h,\quad d+e,\quad d+r+h .
$$

They are positive and distinct since $0<h<e<d$, and their sum is one. Each of the two reduced off-diagonal entries in section 1 is nonzero at every root. Indeed one of L and M has nonzero imaginary part, the other is real and nonzero, $z=-h\ne0$, and none of the roots is zero. This proves all four rays are directional and misaligned on both sides.

## 3. Exact thresholds and controls

With $\beta=1/(1+y)$, substitution in the gap formula gives

$$
g_{-h}^2=\frac{1-p^2+4y(1-pq)}{(1+2y)^2},
\qquad
g_{\pm e}^2=\beta-\frac{\beta^2p^2}{4}
\ \pm\ \beta\sqrt{\frac{y}{1+y}}\,pq .
$$

For the specified y both $g_{\pm e}^2$ exceed $0.677$ and $r^2<0.580$. The largest ray is strong by [the general bound](WIDTH.md#2-the-largest-eigenvalue-cannot-supply-the-weak-direction-for-the-inherited-groups). Thus only the $-h$ ray can be weak in this family.

At $t=36813/100000$ the following are strict rational bounds, obtained by bracketing each q and substituting into the decreasing square-gap formula.

| State | q bracket | $g_{-h}$ bracket | Weak level |
|---|---|---|---|
| A | $(0.650513,0.650514)$ | $(0.761253,0.761254)$ | None |
| B | $(0.663592,0.663593)$ | $(0.761143,0.761144)$ | Second smallest |

The threshold $r=51/67$ lies strictly between the gap intervals. The [script](weak_checks.py) uses exact rational bisection and squared comparisons. The gap margins are small, about $5$ to $6$ parts in $100{,}000$ in absolute units. The result addresses logical necessity. It gives no claim about experimental resolution.

**The phase-sensitive example is a deliberately narrow comparison.** Stronger differences are possible if the two entry magnitudes may vary while the spectrum and both internal blocks stay fixed. At $t=1/4$, $p=8/17$, and $g_{-h}^2\ge(1-p^2)/(1+2y)^2>r^2$ for every allowed q. At $t=1/2$, $p=4/5$, and $0<g_{-h}^2\le(1-p^2+4y)/(1+2y)^2<r^2$. Thus some **additional** magnitude data force weakness, others exclude it, and the intermediate example leaves a genuine phase dependence. None of these t values is implied by the internal group constraints.

## 4. The phase dependence holds on an interval

Both $g_{-h}^2$ curves are strictly decreasing with t. To see this, p increases, so it suffices to show that $p q$ increases. For $\chi=t$, implicit differentiation gives $q'>0$. For $\chi=1/t$ set $c=(1-t^2)/(1+t^2)=\sqrt{1-p^2}$. Using $tp'=pc$ gives

$$
\frac{t}{p}(1+4y\chi q)(pq)'=c(p+q+4y\chi q^2)-(q-p)>0 .
$$

Indeed $cq>(1-p)q\ge q-p$. Both squared gaps start above $r^2$ in the limit $t\to0$ and tend to zero as $t\to1$. Write $t_A,t_B$ for their unique crossings. Substituting the threshold into the formula for $g_{-h}^2$ gives

$$
q_*=\frac{1-p^2+4y-(1+2y)^2r^2}{4yp}.
$$

When $0<q_*<1$, the sign of $g_{-h}^2-r^2$ is the sign of $q_*-p-2\chi y(1-q_*^2)$. Exact rational signs at the endpoints give

$$
0.3680860091<t_B<0.3680860092,\qquad
0.3681816512<t_A<0.3681816513.
$$

Consequently every t in $[0.36809,0.36818]$ has two compatible gap profiles on opposite sides of the cutoff. This interval belongs to the constructed family. Its width is not a probability for physical states.
