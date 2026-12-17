# What does each of the four eigenvectors reveal on a cross pair?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Overview](SECTORS.md) · [Checks](alignment_checks.py) · [Recorded output](alignment_checks.txt)

**When the two group sectors have nonzero coherence, every cross pair has four distinct positive eigenvalues. Each of its four eigenvectors has a reduced state that fails to commute with the corresponding site state on at least one side.** This holds separately on each of the 272 pairs. The side can depend on the eigenvector.

## 1. Inputs and notation

Use the two group supports and the fixed marginals $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$, where $a=8/67$ and $b=59/67$. In the order $00,01,10,11$ the joint state $\rho$ has diagonal $(d,b-d,a-d,d)$ with $0\le d\le a$. Let $P$ project onto $00,11$, $Q$ onto $01,10$ and $C=P\rho Q$. In those row and column orders,

$$
C=\begin{pmatrix}L&M\\-\overline M&-\overline L\end{pmatrix},
\qquad L=\rho_{00,01},\quad M=\rho_{00,10},\quad w=\rho_{01,10}.
$$

The opposite entries follow from the diagonal marginals. Positivity gives $|L|^2,|M|^2\le d(a-d)$ using the $10,11$ and $00,10$ principal blocks. In particular $C\ne0$ implies $d>0$.

For sites $1\le i\le16<j\le33$ put

$$
p=i^2/12529,\quad q=j^2/12529,\quad g=p/a,\quad k=q/b,
\qquad A=1-p-q,\quad t=gkd .
$$

The restriction to site $i$ uses the two partial-trace factors $B_g=\operatorname{diag}(1,\sqrt g)$ and $D_g=\sqrt{1-g}\,|0\rangle\langle1|$. These are the amplitudes for the remaining group to be in its vacuum or excited direction. Use $B_k,D_k$ on the right. The pair state $R$ is the sum of $V\rho V^\dagger$ over the four tensor products of these factors. Thus

$$
\operatorname{diag}R=(A+t,q-t,p-t,t),\qquad
L'=g\sqrt k L,\quad M'=\sqrt g\,k M,\quad w'=\sqrt{gk}\,w .
$$

Here primes denote the corresponding entries of $R$. Its block $C'$ between the two local parity planes has the same form as $C$. Therefore $C'\ne0$ exactly when $C\ne0$. The site marginals $R_i,R_j$ are diagonal with occupations $p,q$, both strictly below $1/2$.

## 2. The spectrum is simple whenever $d>0$

Write $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4$ for the eigenvalues of $R$. We show

$$
\lambda_1>1/2>\lambda_2>p\ge\lambda_3>t\ge\lambda_4>0 .
$$

For these weights, $g<0.18$, $k<0.1$, $p<0.021$, $q<0.087$, $A>0.89$ and $q/p\ge289/256$. The $00$ diagonal entry exceeds $1/2$. The trace is one. Since $d>0$, some vector in the range of $\rho$ has nonzero $11$ amplitude. Its four images under the partial-trace factors are independent, with successive leading components $11,10,01,00$. Each image belongs to the range of $R$ by positivity of the four summands. Thus $\lambda_4>0$.

**Separating the middle eigenvalues.** On the $10,11$ plane the compression has trace $p$, so its largest eigenvalue is at most $p$. The variational principle gives $\lambda_3\le p$. On the $00,01$ plane the compression of $R-pI$ has diagonal entries

$$
A+t-p>0.8,\qquad q-p-t\ge q-p-pk>0.028p ,
$$

where $t\le pk$. The squared modulus of its off-diagonal entry is $g^2 k|L|^2\le p^2k/4$. This is smaller than the product of the displayed lower bounds, so the compression is positive definite and $\lambda_2>p$.

**Separating the smallest eigenvalues.** The $11$ entry gives $\lambda_4\le t$. Compress $R-tI$ to $00,01,10$ and multiply on both sides by $\operatorname{diag}(1,1/\sqrt k,1/\sqrt g)$. The result is

$$
\begin{pmatrix}
A & gL & kM\\
g\overline L & b-2gd & w\\
k\overline M & \overline w & a-2kd
\end{pmatrix}.
$$

Subtract the positive $01,10$ principal block of $\rho$ in the lower right corner. The remaining lower block is diagonal with positive entries $(1-2g)d,(1-2k)d$. Its Schur complement is positive because

$$
\frac{g^2|L|^2}{(1-2g)d}+\frac{k^2|M|^2}{(1-2k)d}
\le a\left(\frac{g^2}{1-2g}+\frac{k^2}{1-2k}\right)<0.01<A .
$$

Adding back the positive block preserves positive definiteness. Hence $\lambda_3>t$. This proves the stated separation even for $C=0$ when $d>0$.

## 3. Every spectral ray fails alignment on at least one side

Assume $C\ne0$. Let $V$ now denote any rank-one spectral projector of $R$. Suppose both reductions $\operatorname{Tr}_j V,\operatorname{Tr}_i V$ commute with $R_i,R_j$ respectively. Since each site spectrum is simple, both reductions are diagonal in the site bases.

Use the spin flip $J(H)=(Y\otimes Y)\overline H(Y\otimes Y)$ with Pauli $Y$. It reverses the single-site Pauli terms and preserves their two-site products. Therefore $V-J(V)$ is diagonal, and

$$
R-J(R)=\operatorname{diag}(1-p-q,q-p,p-q,p+q-1)
$$

is invertible. If $V=J(V)$, its eigenvector has the same eigenvalue for $R$ and $J(R)$, contradicting this invertibility.

Otherwise the difference of the two distinct rank-one projectors has rank two. Its range is the span of their two rays. The diagonal entries of $V-J(V)$ occur in opposite pairs at $00,11$ and $01,10$, because the spin flip interchanges the two members of each pair. Exactly one such pair is nonzero. Thus the eigenvector of $V$ lies entirely in one parity plane.

The eigenvalue equation would place that vector in the kernel of $C'$ or of its adjoint. A rank-two block has no kernel. For a nonzero rank-one block, $|L'|=|M'|>0$, so either kernel requires equal component magnitudes. Yet the two diagonal parity blocks of $R$ have unequal diagonals, with differences $A$ and $q-p$. A Hermitian two-by-two matrix with unequal diagonals cannot have an eigenvector of equal component magnitudes. Indeed its orthogonal eigenvector would also have equal magnitudes, making the two diagonals equal by spectral decomposition. This excludes the remaining possibility.

## 4. Scope

Conversely, when $C=0$, each pair state and every spectral projector of it preserve the two parity planes. Taking either partial trace of such a projector produces a diagonal matrix. For a degenerate eigenvalue this refers to the projector onto the whole eigenspace. A particular choice of eigenvectors inside that space need not be intrinsic.

For $C\ne0$, all four spectral rays on each pair fail alignment **across the union of the two sides**. On a given side the number of mismatching projectors is either zero or at least three. To see this, let $X_\ell=[\operatorname{Tr}_j V_\ell,R_i]$ for the four projectors. Both $\sum_\ell X_\ell$ and $\sum_\ell\lambda_\ell X_\ell$ vanish by completeness and the marginal identity. With distinct eigenvalues these two equations preclude exactly one or two nonzero terms. The argument on the other side is identical.

The proof uses the specified site weights and two-group restriction. It gives no uniform lower bound on the sizes of these commutators as coherence tends to zero. Eigenprojectors describe the existing state. No measurement, selection of a ray, interaction or time evolution is assumed. The [numerical checks](alignment_checks.py) illustrate the identities on finite examples.
