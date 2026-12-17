# Proofs of the compatibility bounds

[Results and assumptions](README.md) · [Verification](check.py)

## 1. General entropy constraint

Let $\mathcal F$ be a nonempty compact convex family of finite-dimensional quantum states. Work only on their joint occupied space. Fix a quantum effect P for the family and let $p(\rho)=\operatorname{Tr}(P\rho)$. If P is recovered covariantly from the family, the quantities below are unchanged by a common isometry, including padding with unused dimensions.

The entropy maximizer $\tau$ exists by compactness and is unique by strict concavity. It is strictly positive on the joint support. Otherwise some $\sigma\in\mathcal F$ gives weight $c>0$ to its kernel. Mixing in a fraction t of that state creates eigenvalues in the kernel of total weight $ct+O(t^2)$. Their entropy gain is $-ct\log_2 t+O(t)$ while the change from the old positive eigenvalues is $O(t)$. For small positive t this contradicts maximality.

Write $p_*=p(\tau)$. The one-sided derivative toward any $\rho\in\mathcal F$ gives

$$
-\operatorname{Tr}[(\rho-\tau)\log_2\tau]\le0.
$$

Using quantum relative entropy and its monotonicity under the mathematical map that returns the two weights of P and $I-P$ gives

$$
J_{\mathcal F}(\rho)=S(\tau)-S(\rho)
\ge D_{\rm rel}(\rho\Vert\tau)
\ge p\log_2\frac{p}{p_*}+(1-p)\log_2\frac{1-p}{1-p_*}.
$$

Zero terms use their continuous limits. If p varies then $0<p_*<1$. This is an inequality on states. No comparison needs to be physically performed. For background see [Watrous, *The Theory of Quantum Information*, §5.2 and Theorem 5.35](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=288).

If the affine dimension is at least two and p varies, its linear part has a nonzero kernel direction in the affine hull. Through a relative interior point there is a short segment in this direction entirely within the family. Strict concavity prevents S from being constant on the segment. Thus J is independently variable at fixed p. The maximum and minimum of J are not postulated endpoints of any process.

## 2. Exact correlation range

In the benchmark put $a=8/67$, $b=59/67$, $\delta=b-a$, $p=2d$, $q=1-p$, $x=b-d$, $y=a-d$. All states with the specified marginals have, in the reordered basis $00,11,01,10$, the form

$$
\rho=\begin{pmatrix}A&C\\ C^\dagger&B\end{pmatrix},\quad
A=\begin{pmatrix}d&z\\\bar z&d\end{pmatrix},\quad
B=\begin{pmatrix}x&w\\\bar w&y\end{pmatrix},\quad
C=\begin{pmatrix}u&v\\-\bar v&-\bar u\end{pmatrix}.
$$

The signs in C enforce the vanishing off-diagonal entries of the marginals. Write $r=|w|$ and $W=\sqrt{xy}$. Positivity gives $r\le W$. The product of the marginals has entropy $2h(a)$ and is the unique entropy maximizer by subadditivity, also when $w=0$ is required. The entropy deficit is therefore precisely mutual information. At fixed p the diagonal state has the largest entropy $H(d,d,x,y)$, since removing off-diagonal entries is an average of diagonal sign conjugations. This proves the lower bound for J.

### Largest possible eigenvalue

We bound the minimum entropy without assuming the two sectors are independent. The columns of C have equal norm n. When B is invertible, positivity yields $A\ge CB^{-1}C^\dagger$. Taking traces and bounding the inner product of the two columns by $n^2$ gives

$$
p\ge \frac{(q-2r)n^2}{xy-r^2},\qquad
n^2\le c^2=\frac{p(xy-r^2)}{q-2r}.
$$

Here $q-2r>0$ because $x\ne y$. For singular B use $B+\epsilon I$ in the inequality and pass to the limit, giving $n=0$. For any test vector, replace the even part by its norm and the two odd coordinates by their absolute values. Since $\|A\|\le p$, the quadratic form of $\rho$ is bounded above by that of

$$
T=\begin{pmatrix} p&c&c\\ c&x&r\\ c&r&y\end{pmatrix}
$$

on the resulting vector of the same norm. This real matrix is positive semidefinite by the Schur complement, with determinant zero and trace one. When $xy=r^2$ it is directly block diagonal. Its two potentially nonzero eigenvalues have product

$$
L=pq+(xy-r^2)\left(1-\frac{2p}{q-2r}\right).
$$

Consequently $\lambda_{\max}(\rho)\le1-\mu$ with $\mu=(1-\sqrt{1-4L})/2$. The spectrum $(1-\mu,\mu,0,0)$ majorizes every such spectrum, hence $S(\rho)\ge h(\mu)$. For any fixed r this is attained by putting $e=(1,-1)^{\mathsf T}/\sqrt2$, $A=p ee^\dagger$, $C=(ce,ce)$, and $w=r$. The state is T on the span of e and the two odd directions, with one additional zero eigenvalue.

### Removing the auxiliary magnitude r

In this benchmark $q-2W\ge2p$. To see this, $1-3p\ge0$, and

$$
(1-3p)^2-4xy=\delta^2-4p(1-2p)>0
$$

since $\delta^2=(51/67)^2>1/2$ and $4p(1-2p)\le1/2$. It follows that $L\ge pq$, hence $\mu\ge p$ and $S(\rho)\ge h(p)$. Equality is attained at $r=W$ by the two rank-one blocks with $|z|=d$ and $C=0$. Thus the full upper bound on J is $2h(a)-h(p)$. The inequality is proved for these margins, with no claim for arbitrary margins.

For the **zero-overlap family** take $r=0$ instead. The exact upper bound on J is

$$
2h(a)-h\left(\frac{1-\sqrt{1-4L_0}}{2}\right),
\qquad L_0=pq+xy(1-2p/q).
$$

The preceding T construction attains it. In each family the line from the diagonal state to an extremizer preserves the fixed p and the required marginals. Continuity realizes the entire stated interval.

## 3. Maximum trace distance within a fixed p set

Retain all admissible values of w. We need an upper bound valid even for arbitrary coherences C. Write $S_0=C^\dagger A^+ C$, with the Moore–Penrose inverse on the range of A. Block positivity implies that the columns of C lie in the range of A and $B-S_0\ge0$. This follows by testing vectors in the kernel of A and then completing the square on the range of A.

The two diagonal entries of $S_0$ agree. Indeed, $A^+$ has equal diagonals with conjugate off-diagonal entries, and the columns of C are related by conjugation, reversal and a minus sign. Call the common entry s, so $0\le s\le y$. Positivity gives

$$
|w-(S_0)_{12}|\le\sqrt{(x-s)(y-s)}\le W-s.
$$

The second inequality follows from $(W-s)^2-(x-s)(y-s)=s(x+y-2W)\ge0$. Thus every state in this set dominates the same Hermitian matrix

$$
K=0_{2\times2}\oplus\operatorname{diag}(x-W,y-W).
$$

Indeed, the Schur complement of $\rho-K$ has diagonal $W-s$ and an off-diagonal of modulus at most $W-s$. The auxiliary K need not be positive or physical. For any two states sharing p the triangle inequality gives

$$
D(\rho,\sigma)\le\frac{\operatorname{Tr}(\rho-K)+\operatorname{Tr}(\sigma-K)}{2}
=p+2W.
$$

Take $C=0$ and $(z,w)=(d,W)$ in one state and $(-d,-W)$ in the other. Both blocks are positive semidefinite and the difference has eigenvalues $\pm 2d,\pm 2W$. Hence the bound is sharp. Interpolation gives every smaller distance. Since $2W=\sqrt{(1-p)^2-\delta^2}$, the derivative of the bound is $1-(1-p)/\sqrt{(1-p)^2-\delta^2}<0$ in the interior. The endpoint follows by continuity.

The two endpoints of this extremizing pair also attain the upper bound on J. They are examples certifying the range. Their existence does not imply preparation, an interaction or a preference for their phases.
