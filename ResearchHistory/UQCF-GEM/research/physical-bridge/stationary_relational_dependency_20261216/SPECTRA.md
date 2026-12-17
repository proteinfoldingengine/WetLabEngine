# What can the full joint spectrum force?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Overview](SECTORS.md) · [checks](spectrum_checks.py) · [recorded output](spectrum_checks.txt)

**Every compatible joint spectrum admits a state with zero coherence between the two sectors.** Some spectra require that coherence to vanish. For the others, both possibilities exist. Adding one sector weight can change the answer.

## 1. The setting and the result

The two logical groups have fixed marginals $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$ with $a+b=1$, $0<a<b$ and $r=b-a$. This proof uses **matched local eigenvalues**. The inherited values are $a=8/67$ and $b=59/67$. No initial purity, rank or total occupation is prescribed.

Write $P$ for the projector onto $00,11$ and $Q$ for the projector onto $01,10$ in the marginal eigenbases. Let $C=P\rho Q$. The partial traces fix the diagonal in order $00,01,10,11$ to $(d,b-d,a-d,d)$ for some $0\le d\le a$.

For ordered nonnegative eigenvalues $\lambda_1\ge\cdots\ge\lambda_4$ summing to one, set $\Delta=\lambda_1-\lambda_4$.

| Joint spectrum | Compatible possibilities |
|---|---|
| $\Delta<r$ | No completion |
| $\Delta=r$, or $\Delta>r$ with only two distinct eigenvalues | Every completion has $C=0$ |
| $\Delta>r$ with at least three distinct eigenvalues | Both $C=0$ and $C\ne0$ |

## 2. Constructing a completion with zero coherence

By the Rayleigh bounds $\lambda_1\ge b-d$ and $\lambda_4\le a-d$, so $\Delta\ge r$. Conversely, let $M(d,z,w)$ have the displayed diagonal, entries $z$ at $00,11$ and $w$ at $01,10$, their conjugates and no other off-diagonal entries. Choose

$$
d=\frac{\lambda_2+\lambda_3}{2},\qquad
z=\frac{\lambda_2-\lambda_3}{2},\qquad
w=\frac{\sqrt{\Delta^2-r^2}}{2}.
$$

The P block has eigenvalues $\lambda_2,\lambda_3$. The Q block has trace $\lambda_1+\lambda_4$ and gap $\Delta$, hence eigenvalues $\lambda_1,\lambda_4$. This proves positivity and preserves both marginals. Thus even specifying every eigenvalue leaves a completion with $C=0$.

## 3. When can coherence also be present?

At $\Delta=r$ both diagonal bounds are equalities, so $01,10$ are extremal eigenvectors and $C=0$.

Use the spin flip $J(H)=(Y\otimes Y)\overline H(Y\otimes Y)$ with Pauli Y. For a trace-one Hermitian matrix, the two marginal conditions are equivalent to

$$
H-J(H)=rK,\qquad K=\operatorname{diag}(0,1,-1,0).
$$

Indeed the spin flip reverses the single-qubit Pauli terms and preserves the two-qubit terms. With just two distinct eigenvalues, $H^2=sH+tI$ for real $s,t$. Subtract the corresponding identity for $J(H)$ to obtain $HK+KH=sK+rK^2$. Its $P,Q$ block gives $CK=0$, hence $C=0$ since K is invertible on Q.

For the converse suppose $\Delta>r$ and at least three eigenvalues are distinct. Work in a basis fixed by the antiunitary spin flip, so J acts on matrices by complex conjugation. Such a basis consists of

$$
\frac{|00\rangle-|11\rangle}{\sqrt2},\quad
\frac{i(|00\rangle+|11\rangle)}{\sqrt2},\quad
\frac{|01\rangle+|10\rangle}{\sqrt2},\quad
\frac{i(|01\rangle-|10\rangle)}{\sqrt2}.
$$

Let $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_4)$. Choose a real unit vector v supported on three distinct eigenvalues including the extremes with variance $r^2/4$ for D. Positive weights on these three points can approach both zero variance and $\Delta^2/4$ by concentrating near one point or splitting evenly near the extremes. Continuity gives the desired weights inside the simplex.

Put $T=vv^{\mathsf{T}}$, $U=I-T+iT$ and $H=UDU^\dagger$. Then

$$
H-\overline H=2i[T,D].
$$

On the orthonormal pair $v,\,2(D-\langle D\rangle_v I)v/r$ this difference has entries $ir,-ir$ above and below the diagonal and vanishes on the complement. A real orthogonal change taking this pair to the last two basis vectors therefore gives precisely $rK$ in this basis. If $C=0$, the plane spanned by $v,Dv$ would be invariant under H and hence under D, since U preserves that plane. Yet $v,Dv,D^2v$ are independent because a nonzero quadratic cannot vanish at three distinct values. This constructs the required coherent completion.

## 4. If the sector weight is also fixed

With $2d=\operatorname{Tr}(P\rho)$ supplied, a zero-coherence match exists exactly when **two eigenvalues sum to $2d$ and the remaining two differ by at least $r$**. Count multiplicities. Necessity follows from the two block spectra. Sufficiency follows by using those pairs in section 2.

For the inherited weights take $\epsilon=0.01$, $Z=\operatorname{diag}(1,-1)$ and X the matrix exchanging the two basis states.

- **A match exists.** Add $\epsilon Z\otimes X$ to $M(a/2,0,0)$. The two left-index blocks have spectra $a/2\pm\epsilon$ and a pair separated by $\sqrt{r^2+4\epsilon^2}$. The state $M(a/2,\epsilon,\epsilon)$ matches both spectrum and d.
- **A match fails.** Add the same term to $\alpha\otimes\beta$, so $d=ab$. The ordered eigenvalues are $b^2+x,ab+y,ab-x,a^2-y$, where $x,y$ are the two upward shifts $(\sqrt{h^2+4\epsilon^2}-h)/2$ for $h=br,ar$ respectively. Here $0<x<y<a^2$. The middle pair sums to more than $2ab$. Pairing either middle value with the smallest gives at most $a<2ab$, and every pair containing the largest exceeds $2ab$. No pair fits.

Both examples are full rank. These are comparisons of possible states on the existing groups. They require no physical change or observation.
