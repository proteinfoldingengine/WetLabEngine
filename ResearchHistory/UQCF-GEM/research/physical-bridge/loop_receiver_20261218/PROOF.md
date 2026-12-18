# Loop data and receiver visibility

Q02-LOOP-R · 18 December 2026 · conditional analytical result · independent review pending  
[Summary](README.md) · [Assumptions and sources](SCOPE.md) · [Triangle test](TRIANGLE.md) · [Exact checks](check.py)

## 1. Model

A realization of the Gram matrix $K$ of $n$ pure inputs consists of unit vectors $f_i$ in $E\otimes R$ with $\langle f_i,f_j\rangle=K_{ij}$. Thus all inner products are preserved. The map from the input vectors to the flags extends linearly to an isometry on their span, since every combination retains its norm, including zero.

**Supplied.** A fixed division into unread system E and receiver R, pure flags, a common full E marginal $\sigma$, and the full R algebra. Write $\tau_i$ for the R marginals. Blindness means they are all equal. Put $D_{ij}=\|\tau_i-\tau_j\|_1/2$. Positive distance need not mean perfect discrimination or actual readout.

Without common E, encode each input entirely in E with fixed R. With any fixed $\sigma$, an informative realization always exists for sufficiently large R. Tensor a fixed purification of $\sigma$ with the input held on a second part of R. Thus both four-state alternatives below are feasible on the same dimensions $E=4,R=16$, padding unused coordinates. The shared-anchor example uses 3 and 4.

## 2. Many-state extension of the F17 obstruction

Define $\gamma(K)=\lambda_{\max}(K)/n$. Let $\lambda=\lambda_{\max}(\sigma)>1/2$. If $\lambda>\gamma(K)$, then for **every** reference $a$,

$$
 d_a=\max_i D_{ia}\ \ge\ (2\lambda-1)
 \sqrt{\frac n{n-1}\left(1-\frac{\gamma(K)}{\lambda}\right)} .
$$

**Proof.** The leading Schmidt term of $f_i$ has the same E eigenray $e$ and a receiver eigenray $u_i$. A traceless Hermitian difference has operator norm at most its half trace norm. Therefore

$$
 D_{ia}\ge\|(\lambda I-\tau_a)u_i\|\ge
 (2\lambda-1)\sqrt{1-|\langle u_a,u_i\rangle|^2}.
$$

Every other eigenvalue of $\tau_a$ is at most $1-\lambda$. The average projector onto the flags has top eigenvalue $\gamma(K)$ by the shared nonzero spectra of $XX^\dagger$ and $X^\dagger X$ for the column matrix X. Its expectation on $e\otimes u_a$ is the average of $\lambda|\langle u_a,u_i\rangle|^2$. Retaining the anchor term exactly gives

$$
 \gamma(K)\ge\lambda\left[1-\frac{n-1}{n}
 \frac{d_a^2}{(2\lambda-1)^2}\right].
$$

Rearrange. Averaging is a proof technique with no preparation weights. Two orthogonal flags have $\gamma=1/2$, recovering F17's sufficient threshold. Its converse for that pair uses the separate polygon argument. In general $\lambda\le\gamma$ alone does not guarantee blindness.

**Attainment for our controls.** Suppose K has simple eigenvalues and all one-index deletions have the same characteristic polynomial. At each eigenvalue $\mu$ the adjugate of $\mu I-K$ equals the eigenprojector times the derivative of the characteristic polynomial. Its diagonal cofactors are equal. Every normalized eigenvector therefore has all entries of squared modulus $1/n$. For $K=U\,\mathrm{diag}(\mu_j)U^\dagger$ use

$$
 f_i=\sum_{\mu_j>0}\sqrt{\mu_j}\,\overline{U_{ij}}\,|j\rangle_E |j\rangle_R .
$$

These flags have Gram K and both marginals equal to $\mathrm{diag}(\mu_j/n)$. Thus at this particular boundary spectrum blindness is possible.

## 3. Matched Revision 27 comparison

Use F16's sector vectors

$$
 v=(\sqrt{8/9},\,x\sqrt{1/24},\,y\sqrt{5/72}),\qquad
 (x,y)=(1,i),(1,-i),(i,i),(i,-i).
$$

Let G be their Gram matrix. In a gauge with row zero positive, conjugate just entry 13 and restore Hermiticity to obtain H. In the original gauge $H_{13}=\overline{G_{13}}G_{03}/\overline{G_{03}}$ because $G_{01}$ is real positive. This is the [F16 OVERLAP control](SCOPE.md).

For $t=\arctan(1/136)$ the aligned phases of entries 12, 13, 23 are $(t,-t,-t)$ for G and $(t,t,-t)$ for H. The oriented loop 0132 has phase zero or $2t$. Rephasing cancels on the loop as in F05. A binary flip is only a special case of complex phase.

Every proper principal spectrum matches, including all six pair probabilities. All triple determinants are $5/243$. Some **signed** triangle phases differ. The positive leading three-by-three block and Schur complement give positivity in both cases, with

$$
 \det G=0,\qquad \det H=d=295/21710592>0.
$$

For $0<s\le1$ put $G_s=I+s(G-I)$ and likewise $H_s$. This changes magnitudes for $s\ne1$ equally on both sides. All proper principal spectra still match. For $p_K(z)=\det(zI-K)$,

$$
 p_{H_s}(z)=p_{G_s}(z)+s^4d.
$$

This follows from equality of the proper minors at scale one and the affine spectral change. Thus $p_{H_s}$ is positive throughout $z\ge\lambda_{\max}(G_s)$ and $\gamma(H_s)<\gamma(G_s)$. The eigenvalues of $G/4$ are $0,5/72,(67\pm\sqrt{4105})/144$. They are simple. Every deleted triple has the same three magnitudes and determinant, hence the same characteristic polynomial. Both properties persist for $G_s$.

**Use the same unread marginal for both candidates**, with spectrum that of $G_s/4$. This is a chosen input. Section 2 hides $G_s$ on R. At both tested scales $\lambda=\gamma(G_s)>1/2$ so every realization of $H_s$ has receiver variation.

| Scale | Ranks G, H | Fixed largest E weight | Lower bound on maximum R distance from every reference for H |
|---|---|---:|---:|
| 1 | 3, 4 | 0.9102102355456 | 0.00027553 |
| 1/2 | 4, 4 | 0.5801051177728 | 0.00004765 |

Exact determinant signs and positive definiteness bracket $\gamma(G_s)-\gamma(H_s)$ strictly between $77s/10^9$ and $79s/10^9$. The window is narrow. No noise tolerance is inferred. Equal ranks in the second row remove rank change as an explanation. These comparisons by themselves concern variation within each family. They do not guarantee decoding which family was supplied.

## 4. One receiver and three shared, blind anchors

Use flags 0,1,2 as common anchors. Give two fourth alternatives $f_3,f_{3'}$ the anchor overlaps from columns 3 of G and H respectively. No mutual overlap between the fourth alternatives is prescribed. All five share an E marginal of **rank three with distinct positive weights** $p_j$. The three anchors share a common R state $\tau$. These are additional premises, separate from the particular spectrum of section 3.

Every anchor lies in the diagonal span of $e_j\otimes r_j$, because the simple nonzero Schmidt spectra fix corresponding eigenrays on both sides. The anchors have positive Gram determinant, hence span this entire three-dimensional space. Every flag with both marginals fixed lies in it. Conversely every flag in that span with fixed E marginal has R marginal $\tau$. The fourth flag is therefore hidden **if and only if** it lies in the anchor span.

The squared norm outside that span is the Schur complement, the ratio of the four-state and anchor determinants. Thus

$$
 \eta_G=0,\qquad \eta_H=\frac{295/21710592}{5/243}=\frac{59}{89344}.
$$

Consequently $\tau_3=\tau$ and $\tau_{3'}\ne\tau$ for every joint realization under these hypotheses.

**Bound.** Write $f_{3'}=\sum_j\sqrt{p_j}e_j\otimes u_j$ with orthonormal $u_j$. Let $g$ be the smallest gap among the three weights and zero. Then

$$
 \eta_H=\sum_j p_j(1-|\langle r_j,u_j\rangle|^2)
 \le \frac{p_{\max}}{g^2}\sum_j\|(\tau_{3'}-\tau)u_j\|^2
 \le \frac{2p_{\max}}{g^2}D_{3,3'}^2 .
$$

The first estimate uses the gap of $p_j I-\tau$ off $r_j$. The last bounds squared Frobenius norm by twice squared half trace norm for a traceless Hermitian difference. At the sector weights $D_{3,3'}\ge g\sqrt{\eta_H/(2p_{\max})}>0.00053536$.

**Existence on one space.** Take $p=(8/9,1/24,5/72)$, $E=\mathbb C^3$, $R=\mathbb C^4$. For each original vector use its coordinates as coefficients of $|jj\rangle$, indices 0 through 2. With A the three original sector columns 0,1,2 solve $A^\dagger c=(H_{03},H_{13},H_{23})^T$. Exact substitution gives

$$
 (|c_0|^2,|c_1|^2,|c_2|^2)=(p_0-\eta_H,p_1,p_2).
$$

Set $f_{3'}=\sum_j c_j|jj\rangle+\sqrt{\eta_H}|0,3\rangle$. The unread marginal is unchanged. The R difference acts on the 0,3 plane with eigenvalues $\pm\sqrt{p_0\eta_H}$, giving $D=0.02422797118438\ldots$. This is one realization. The extra R coordinate is explicit. H cannot fit inside the original three-dimensional sector.

## 5. Limits

Removing the common E premise allows all five inputs to reside entirely in E with R fixed. Degenerate spectra invalidate the diagonal-span argument. Unanchored comparisons cannot assign the contrast to a particular label by section 2 alone. Even with every stated restriction the configuration can remain stationary. No native factorization, coupling, automatic acquisition, readout or physical law is derived.
