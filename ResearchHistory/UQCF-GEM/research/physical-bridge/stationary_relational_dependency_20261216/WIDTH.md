# When does a joint spectrum allow a weak local direction?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Overview](WEAK.md) · [Earlier spectral construction](SPECTRA.md) · [Counting proof](COUNT_THEOREM.md) · [Checks](width_checks.py) · [Output](width_checks.txt)

Use the two logical group states $A=\operatorname{diag}(b,a)$ and $B=\operatorname{diag}(a,b)$, with $a+b=1$, $0<a<b$ and $r=b-a$. The inherited value is $r=51/67$. Let $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4$ be the joint eigenvalues, including multiplicities, and $\Delta=\lambda_1-\lambda_4$. A whole spectral projector $V_s$ of rank $m_s$ has **raw gap** $g_s$, the difference between the eigenvalues of its partial trace. Both groups give the same gap by the [counting proof](COUNT_THEOREM.md). The gap of the normalized reduction is $g_s/m_s$.

## 1. Full classification for the raw gap

| Joint spectrum | Possibilities for a level with $0<g_s<r$ |
|---|---|
| $\Delta<r$ | No compatible state |
| $\Delta=r$ or only two distinct eigenvalues with $\Delta>r$ | No such level is possible |
| $\Delta>r$ and at least three distinct eigenvalues | A positive level can be weak or all levels can avoid weakness |

**Why no spectrum forces it.** In the local eigenbases the diagonal is $(d,b-d,a-d,d)$, so the two middle entries imply $\Delta\ge r$. Use [the aligned construction](SPECTRA.md#2-constructing-a-completion-with-zero-coherence) with the two extreme eigenvalues on the $01,10$ plane and the other two eigenvalues on the $00,11$ plane. The latter plane contributes only scalar reductions. The two extreme levels have exactly opposite traceless reductions, each with gap $r/\Delta\ge r$. This argument keeps degeneracies whole, including a kernel if present. When $\Delta=r$ the diagonal bounds saturate, so $01,10$ must be extremal eigenvectors and the other plane has equal diagonal entries. Only the two extreme levels then carry direction. With only two distinct eigenvalues the same gap formula follows directly from completeness.

**Why weakness can occur.** Suppose $\Delta>r$ and choose any distinct interior eigenvalue $\nu$. Use a basis in which the spin flip $J(F)=(Y\otimes Y)\overline{F}(Y\otimes Y)$ acts by complex conjugation, where Y is the Pauli matrix. The [earlier spectral proof](SPECTRA.md#3-when-can-coherence-also-be-present) gives such a basis. For a Hermitian matrix F with partial-trace gaps $g_A,g_B$, the spin flip reverses both single-group Pauli terms and leaves the product terms unchanged. Consequently $F-J(F)$ has eigenvalues $(\pm g_A\pm g_B)/2$ with independent signs.

Put $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_4)$ and let $v$ be a real unit vector with squared components $p,u,1-p-u$ at $\lambda_1,\nu,\lambda_4$ respectively and zero elsewhere. Choose these weights so $\operatorname{Var}_v(D)=r^2/4$. At $u=0$ solve $p(1-p)\Delta^2=r^2/4$. The two roots lie strictly between zero and one, away from $1/2$. The derivative in p is nonzero there, so a continuous solution $p(u)$ exists for all sufficiently small positive u.

Put $T=vv^{\mathsf T}$, $U=I-T+iT$ and $H=UDU^\dagger$. Then $H-J(H)=2i[T,D]$ has eigenvalues $\pm 2\sqrt{\operatorname{Var}_v(D)},0,0$. Thus both marginal gaps are r. Local changes of basis put the marginals in the required orientations without changing any gap. For the **whole** spectral projector $\Pi_s$ of D the same calculation with D replaced by $\Pi_s$ gives

$$
g_s=2\sqrt{p_s(1-p_s)},\qquad p_s=\|\Pi_s v\|^2 .
$$

The interior level therefore has arbitrarily small nonzero gap $2\sqrt{u(1-u)}$. It has positive eigenvalue even when the joint state has a kernel. The extreme gaps approach $r/\Delta>r$ because three distinct eigenvalues imply $\Delta<1$. All other levels are scalar locally. This gives exactly one raw weak level for sufficiently small u. The auxiliary weights construct compatible matrices without prescribing physical occupancy.

## 2. The largest eigenvalue cannot supply the weak direction for the inherited groups

Suppose $r>1/2$. Set $\alpha=\lambda_1$ and $\beta=\lambda_2$. Then $\alpha\ge r>1/2$ and the top eigenprojector P is simple. The order bounds $\rho\le\beta I+(\alpha-\beta)P$ and $J(\rho)\ge\alpha J(P)$ give

$$
r=\lambda_{\max}(\rho-J(\rho))
\le\frac{\beta+\sqrt{\beta^2+4\alpha(\alpha-\beta)g_1^2}}{2}.
$$

Indeed, $\operatorname{Tr}(P J(P))=1-g_1^2$ by the spin-flip formula above for $P-J(P)$. Diagonalizing the two-projector bound on their span gives the right side, including the coincident-projector limit. Hence

$$
g_1^2\ge \frac{r(r-\beta)}{\alpha(\alpha-\beta)} .
$$

For $\alpha<1$ this exceeds $r^2$, since $\beta\le1-\alpha$ implies $\beta/(1-\alpha^2+\alpha\beta)\le1/(1+2\alpha)<r$. For $\alpha=1$ the top ray alone gives the marginal and $g_1=r$. Any weak level must therefore lie below the largest eigenvalue.

## 3. What changes under normalization?

For $r>1/2$ every nonzero normalized gap of a multiple level is weak. For a double projector rotate its reduced matrices independently to put the larger eigenvalues first. With $Z=\operatorname{diag}(1,-1)$ the trace of the projector against $Z\otimes I+I\otimes Z$ is $2g_s$. It is at most two, the sum of the two largest eigenvalues of that operator. The triple case has $g_s\le1$ by taking the rank-one complement. Thus any such gap obeys $0<g_s/m_s\le1/2<r$ when directional.

| Compatible spectrum for $r>1/2$ | Is a normalized gap in $(0,r)$ forced, counting the kernel? |
|---|---|
| All simple | No |
| $\lambda_1>\lambda_2=\lambda_3>\lambda_4$ | No |
| $\lambda_1>\lambda_2>\lambda_3=\lambda_4$ | Exactly when $\lambda_1-\lambda_2<r$ |
| $\lambda_1>\lambda_2=\lambda_3=\lambda_4$ | Yes |

The extreme-pair construction proves both first rows. For a double lowest level, if it has no direction, the two remaining simple levels must account for r. Completeness then requires $r\le\lambda_1-\lambda_2$. Conversely, if the latter gap is at least r, put the two highest levels on the $01,10$ plane with off-diagonal entry $\sqrt{(\lambda_1-\lambda_2)^2-r^2}/2$ and diagonal difference r. Put the lowest double on the other plane. This avoids any normalized weak direction. A triple lowest level necessarily carries the opposite traceless reduction to the highest ray. If only **positive** levels count, change any forced case with $\lambda_4=0$ to no, using the aligned extreme-pair construction.

For example $dI+r|01\rangle\langle01|$ with $d=a/2$ has strictly positive eigenvalues. Its triple level has normalized gap $1/3$ and raw gap one. All levels align. The earlier single-level test for a forced third direction therefore uses $0<g_s<r$, or equivalently a normalized gap strictly between zero and $r/m_s$.

## 4. Further fixed-spectrum controls

The [replay](width_checks.py) gives examples with zero, one, two or three weak levels for the same descending spectrum $(0.87,0.07,0.04,0.02)$ at $r=51/67$. All three lower levels can be weak at once. Section 2 proves no fourth is possible. These four controls fix the local states and the joint spectrum. Their occupation distributions can differ.

In section 1 allow nonzero components on every level, with auxiliary weights $p=(1-t,tq_2,tq_3,tq_4)$ where the three q values sum to one. Put $A_*=\sum_{j>1}q_j(\lambda_1-\lambda_j)^2$ and $B_*=\sum_{j>1}q_j(\lambda_1-\lambda_j)$. The variance becomes $tA_*-t^2B_*^2$. The small solution at variance $r^2/4$ is $t=r^2/[2(A_*+\sqrt{A_*^2-r^2B_*^2})]$. The script directly checks feasibility in each example.

As a separate numerical test the script returns to the [earlier matched triple](DIRECTIONS.md#2-three-states-with-the-same-global-and-local-eigenvalues-and-all-the-same-occupation-probabilities) with $e=0.01$. It finds two weak directions while keeping those earlier occupation probabilities and global spectrum. In the spin-flip construction the $01,10$ plane is the image of the span of $v,Dv$. Its trace is the ratio

$$
\frac{\sum_{i<j}p_i p_j(\lambda_i-\lambda_j)^2(\lambda_i+\lambda_j)}
     {\sum_{i<j}p_i p_j(\lambda_i-\lambda_j)^2}.
$$

This follows by taking the trace in the orthonormal basis $v,(D-\langle D\rangle_v I)v/\sqrt{\operatorname{Var}_v(D)}$. The unitary U preserves that plane. In the previous example the required trace is $\lambda_1+\lambda_3$. The script uses bisection to match it and checks the resulting diagonal and both marginal states directly. These particular controls are finite numerical examples.

For the spin-flip convention see [Wootters, Physical Review Letters 80, 2245 (1998)](https://doi.org/10.1103/PhysRevLett.80.2245) and [Rungta et al., equations 2.2–2.4](https://arxiv.org/abs/quant-ph/0102040). The fixed-spectrum statements are derived here.
