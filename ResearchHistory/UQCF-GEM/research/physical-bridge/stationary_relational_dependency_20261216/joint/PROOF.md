# Exact tests for joint organization

[Summary and diagram](README.md) · [Numerical and rational checks](check.py)

## 1. Intrinsic data and admissible states

The input is either [previous family](../intrinsic/README.md). The occupied space S is the span of supports of **all** its members, of dimension four. On S take the point H in the affine hull of the family closest to $I_S/4$ in Hilbert–Schmidt norm. This auxiliary point need not be positive. As shown [previously](../intrinsic/README.md#holding-cross-group-overlaps-fixed), in the original order $00,01,10,11$ one has

$$
H-I_S/4=\operatorname{diag}(0,\delta/2,-\delta/2,0),
\quad \delta=b-a,\quad a=8/67,\quad b=1-a.
$$

Let P project onto its kernel. H and P are defined from the family without a chosen operator or tensor decomposition. The two eigenvalues of $P\rho P$ restricted to P are $d+Z,d-Z$. They give $p=2d$ and Z. These quantities are preserved by every common isometry of the family, since the construction on its support commutes with such transport. Empty padding contributes nothing.

For the proof only, use the recovered groups and order the four logical rays as $00,11,01,10$. All compatible states obey

$$
\rho=\begin{pmatrix}A&C\\ C^\dagger&B\end{pmatrix},\quad
A=\begin{pmatrix}d&z\\\bar z&d\end{pmatrix},\quad
B=\begin{pmatrix}x&w\\\bar w&y\end{pmatrix},\quad
C=\begin{pmatrix}u&v\\-\bar v&-\bar u\end{pmatrix},
$$

where $x=b-d$, $y=a-d$, $q=x+y=1-2d$ and $Z=|z|$. The two columns of C have equal norms. The previous zero-overlap version also sets $w=0$. Positivity requires $0\le Z\le d\le a$. Every such pair is realized by $z=Z,\ C=0,\ w=0$. Thus the two numbers can vary in two independent directions in the interior.

## 2. Exact test across all two-qubit divisions

Write $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4$ for the spectrum on S. Define

$$
F=\lambda_2\lambda_3-\lambda_1\lambda_4,\qquad
D=\det A=d^2-Z^2 .
$$

A state is a product under **some** identification of S with two qubits precisely when $F=0$. A product spectrum consists of the four products of two probability pairs. Conversely, if F vanishes, the table with rows $(\lambda_1,\lambda_2)$ and $(\lambda_3,\lambda_4)$ has determinant zero. It is the product of its marginal distributions. Map the eigenvectors to this product basis. The criterion includes zero eigenvalues.

**Theorem.** A product completion in some division exists exactly when $d\le ab+Z^2$. This holds with or without the restriction $w=0$.

### Necessary condition and quantitative margin

The positive semidefinite polynomial $K=(\lambda_1 I-\rho)(\rho-\lambda_4 I)$ has diagonal difference $K_{33}-K_{44}=\delta t$ in the reordered basis, where $t=\lambda_1+\lambda_4-q=p-(\lambda_2+\lambda_3)$. The equal column norms of C cancel in the difference. Write their common squared norm as $n^2$. Expansion gives

$$
K_{33}+K_{44}=(\lambda_1+\lambda_4)q-2\lambda_1\lambda_4-x^2-y^2-2|w|^2-2n^2 .
$$

Equating the second elementary symmetric polynomial of the eigenvalues to the sum of principal two-by-two minors gives

$$
\lambda_1\lambda_4+\lambda_2\lambda_3+
(\lambda_1+\lambda_4)(\lambda_2+\lambda_3)=D+xy+pq-|w|^2-2n^2 .
$$

Combining the two identities yields

$$
F=D-xy+|w|^2+K_{33}+K_{44}-t(\lambda_2+\lambda_3).
$$

Since $K_{33}+K_{44}\ge\delta|t|$ and $\lambda_2+\lambda_3\le1-x\le2a<\delta$, we obtain

$$
F\ge D-xy+|w|^2\ge d-ab-Z^2 .
$$

Hence a positive right side excludes every product completion. The bound is sharp there. Indeed, $x>d+Z$ and $D>xy$ imply $d-Z>y$. For $w=C=0$ the ordered spectrum is then $(x,d+Z,d-Z,y)$, attaining $F=D-xy$.

There is also a distance interpretation. As a function of sorted probability vectors the gradient of F has 1-norm one. The ordered eigenvalues of two states differ coordinatewise by at most the operator norm of their difference, itself at most their trace distance since the difference has trace zero. Every product in any division therefore has trace distance at least $d-ab-Z^2$ from a state on the strict exclusion side.

### Sufficiency including the zero-overlap condition

Suppose $D\le xy$. In the full family choose $C=0$ and $|w|=\sqrt{xy-D}$. The two blocks have equal determinants, so their eigenvalues can be arranged as opposite pairs in a rank-one probability table.

For a construction also respecting $w=0$, set $z=-Z$, $h=d+Z$, $\ell=d-Z$, $e=(1,-1)^{\mathsf T}/\sqrt2$, and $C=(ce,ce)$ with c real. One eigenvalue is $\ell$. The remaining three come from

$$
T(c)=\begin{pmatrix}h&c&c\\c&x&0\\c&0&y\end{pmatrix},
\qquad 0\le c\le\sqrt{hxy/q}.
$$

The interval follows by the Schur complement, with zero cases immediate. At the upper end T has a zero eigenvalue, giving $F\ge0$. If $y\le\ell$ then $F(0)=D-xy\le0$. Otherwise the smallest eigenvalue of T starts at least $\ell$ and ends at zero. At some point the two smallest eigenvalues of the full state equal $\ell$, so $F=(\lambda_2-\lambda_1)\ell\le0$. By continuity some allowed c gives $F=0$. This interpolation proves existence of a static state. It does not describe an evolution or imply all completions are products.

### The same alternative division works for both individual controls

For each d take $z=d\delta/q$ real, $C=0$, $w=0$. Then $d+z=2dx/q$ and $d-z=2dy/q$. The eigenvectors in order $01,10,(00+11)/\sqrt2,(00-11)/\sqrt2$ are understood as normalized kets. Make this fixed list a product basis. The eigenvalue table is

$$
\begin{pmatrix}x&y\\d+z&d-z\end{pmatrix}
=\begin{pmatrix}q\\2d\end{pmatrix}
\begin{pmatrix}x/q&y/q\end{pmatrix}.
$$

This supplies a product witness for every d. Inverting the same formula using $d=Z/(\delta+2Z)$ supplies a product witness for every Z in its allowed range. Both witnesses use the same alternative division. They are generally different states and need not be independent in the original groups.

## 3. Exact entanglement test for the original groups

The [partial-transpose criterion](https://arxiv.org/abs/quant-ph/9604005) follows in the direction needed here because the partial transpose of a mixture of products is positive. Partial transpose moves z into the block with diagonal x,y. Consequently all compatible states are entangled if $Z^2>xy$. In fact, the smallest eigenvalue of that principal block is $(q-\sqrt{\delta^2+4Z^2})/2$. The minimum possible negativity, defined as the sum of absolute values of negative eigenvalues of the partial transpose, is exactly

$$
\max\{0,(\sqrt{\delta^2+4Z^2}-q)/2\}.
$$

Interlacing gives the lower bound and $C=w=0$ attains it.

To exhibit separability whenever $Z^2\le xy$, take $Z>0$ and $t_0=\sqrt{x/y}$. Average the unnormalized product projectors of the vectors

$$
\sqrt Z\,(|0\rangle+t_0^{-1/2}e^{i\theta}|1\rangle)
\otimes(|0\rangle+t_0^{1/2}e^{-i\theta}|1\rangle)
$$

over the four fourth roots of unity for $e^{i\theta}$. In ordinary order the diagonal is $(Z,Zt_0,Z/t_0,Z)$ with only the 00,11 coherence Z. Add the remaining nonnegative diagonal weights to reach $(d,x,y,d)$. At $Z=0$ take the diagonal alone. These are algebraic decompositions with no assumed averaging procedure. The construction respects all 272 zero overlaps.

Every d therefore permits a separable state individually, and Z permits one individually exactly for $Z\le ab$. Indeed $\min(d,\sqrt{xy})$ reaches its maximum at $d=ab$. A value pair forces both exclusions, with each of the two inputs passing the separate controls for each exclusion, when

$$
(b-d)(a-d)<Z^2<d-ab,\qquad Z\le ab.
$$

The two kinds of individual controls use different witnesses. When the two strict regions overlap, d alone already forces at least one of the exclusions. The joint result is that **both** hold for every completion. No claim is made that a state can evade both at that fixed d.

## 4. A direct check far from spectral equality

For $a-a^3/2\le d\le a$ and $a/3\le Z\le a/2$ the two strict inequalities hold. One can check this independently by considering the three-dimensional principal block on $00,11,01$. Its coupling column has the same norm as the column into 10, bounded by $\sqrt{2dy}$ via the two principal minors with diagonal d and y. The diagonal blocks have smallest eigenvalue at least $d-Z$. Interlacing and the norm of the off-diagonal perturbation give

$$
\lambda_3\ge d-Z-\sqrt{2dy}>a/3,\qquad \lambda_4\le y\le a^3/2.
$$

Here $\sqrt{2dy}\le a^2$ and $1/2-a-a^2/2>1/3$. Since $\lambda_1\le1$, the product gap exceeds $a^2/9-a^3/2>0$ throughout. The sharper result in section 2 extends beyond this rectangle.

## 5. Can the original division be recovered?

For the full family, the product of the two marginals is strictly positive. Thus all small Hermitian perturbations with vanishing partial traces occur. On S let $\mathcal A$ be the trace-orthogonal complement of the real span of state differences. In the original coordinates it is precisely the seven-dimensional space $\mathcal L$ of operators $A_1\otimes I+I\otimes A_2$ with Hermitian factors. Under the bracket $i[X,Y]$ its derived algebra is the direct sum of two simple three-dimensional Lie algebras. Its minimal nonzero ideals give the unordered traceless local spaces. Complexifying each and adjoining the identity recovers the two commuting full matrix factors. This specifies a two-qubit structure up to local bases and exchange. See also [Zanardi, Lidar and Lloyd on tensor structures and observable algebras](https://doi.org/10.1103/PhysRevLett.92.060402).

The zero-overlap family has $\mathcal A=\mathcal L\oplus\operatorname{span}_{\mathbb R}\{XX+YY,XY-YX\}$, using juxtaposition for Pauli tensor products. For each $T\in\mathcal A$ compute the rank of $Y\mapsto i[T,Y]$ from $\mathcal A$ into Hermitian operators modulo $\mathcal A$. Every local sum gives rank at most two since its bracket with all of $\mathcal L$ stays in $\mathcal L$. If T has a nonzero extra component, local phase rotations preserving the family align it with $XX+YY$. Bracketing with $XI,YI,IX,IY$ gives four independent classes proportional to $ZY,ZX,YZ,XZ$. Hence the rank-at-most-two subset recovers exactly $\mathcal L$. Any two-qubit structure with constant marginals across the family must supply a seven-dimensional local Lie algebra in $\mathcal A$, and the same rank bound forces it to equal $\mathcal L$.

This reconstruction uses the whole admissible family. It does not derive that family from conservation. A product division supplied for a single state in section 2 need not give constant marginal states for all other alternatives.
