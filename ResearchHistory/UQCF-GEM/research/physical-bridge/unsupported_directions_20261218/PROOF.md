# When occupation of a new sector requires an additional distinction

Q04-UNSUPPORTED · conditional mathematical result · 18 December 2026  
[Scope and sources](SCOPE.md) · [Controls](CONTROLS.md) · [Exact checks](check.py)

## 1. What the bare relationships say

Let distinct normalized pure rays $v_i$ span S, with $P_i=|v_i\rangle\langle v_i|$. Their complex Gram data are consistent both with S as the whole space and with $S\oplus T$ for any orthogonal T. Every word in the $P_i$ of positive length annihilates T. Adding the identity lets one refer to T collectively by $I-P_S$, but still acts there only by scalars. Here $P_S$ is the support projection of $\sum_i P_i$, a polynomial in that sum for a finite family. No operation in the generated algebra connects S and T. No ray in T is singled out if $\dim T>1$. A one-dimensional complement is unique if that codimension is supplied. None of these statements decides which mathematical operators are physically present.

Thus mere inclusion as a kinematically allowed direction is underdetermined. Closure of physical possibilities under only the generated algebra would give support confinement by assumption. Below we ask a weaker, explicit compatibility question that allows general assignments outside that algebra.

## 2. Distinguishability after forgetting outside directions

Use any one positive trace-preserving linear assignment $\Phi$ from states on S to states on $S\oplus T$. It need not be unitary or even completely positive. The positive constructions below can all be realized by completely positive maps. This is a declared mathematical premise, without a clock, chosen Hamiltonian, detector or selected physical interaction. It is not a consequence of the Gram data.

As a mathematical test retain the block inside S and only the total probability outside it. Define
$$
 C(Y)=P_SY P_S\oplus\mathrm{Tr}(P_TY)
$$
on $S\oplus\mathbb C$, dropping cross coherences and all distinctions within T. The scalar is bookkeeping. No readout or new physical record is assumed. Let $D(X,Y)=\|X-Y\|_1/2$ and $d_{ij}=\sqrt{1-|\langle v_i,v_j\rangle|^2}$. A tested pair passes when
$$
 D(C\Phi(P_i),C\Phi(P_j))=d_{ij}.
$$
One sufficient case is that the full distances are preserved and every tested output difference is invariant under $I_S\oplus U_T$ for every unitary on T. Then its off-diagonal blocks vanish and its outside block is scalar, so C preserves its norm. The criterion also covers some outputs without that symmetry.

## 3. Exact criterion for any chosen comparisons

For each tested pair e write $P_i-P_j=d_{ij}(Q_e^+-Q_e^-)$ where the two Q are rank-one orthogonal spectral projectors. Denote the positive effect for outside occupation by $B=\Phi^*(P_T)$ on S, so $0\le B\le I$.

**Theorem.** For nonempty T, every assignment passing the comparisons has $B=0$ if and only if **every choice of one signed eigendirection per comparison spans S**.

**Necessity of the span test.** Suppose one choice misses a unit vector b orthogonal to its span. Set $B=|b\rangle\langle b|$, $L=I-B$ and take any fixed density $\omega$ on T. Define
$$
 \Phi(X)=LXL+\mathrm{Tr}(BX)\omega
$$
with the terms supported on the two different blocks. This is completely positive and trace preserving. For every comparison the selected eigenvector is unchanged. The other remains orthogonal to it, including after compression. The original pair distance therefore survives both before and after compression. At least one supplied ray has positive weight outside because the family spans S. In finite T, $\omega=I_T/\dim T$ uses no preferred outside ray.

**Sufficiency and quantitative version.** Set $b_\pm=\mathrm{Tr}(BQ_e^\pm)$. The two compressed eigenstates have inside traces $1-b_\pm$ and outside scalars $b_\pm$. By the trace-norm triangle inequality,
$$
 \frac{D(C\Phi(P_i),C\Phi(P_j))}{d_{ij}}
 \le \tfrac12(2-b_+-b_-+|b_+-b_-|)=1-\min(b_+,b_-).
$$
Consequently at least one eigenvector per passing pair is annihilated by B. The span condition forces $B=0$ everywhere on S. Positivity then excludes cross blocks too. For relative losses $\epsilon_e=1-D(C\Phi(P_i),C\Phi(P_j))/d_{ij}$, put
$$
 \mu=\min_{s_e\in\{+,-\}}\lambda_{\min}\left(\sum_e Q_e^{s_e}\right).
$$
Choosing the smaller outside weight for each pair gives $\mu\,\mathrm{Tr}B\le\sum_e\epsilon_e$. This also bounds the outside population on any normalized input when $\mu>0$. The number of outside dimensions does not enter. This argument works for a finite input family even with arbitrarily many outside directions.

In particular fewer than $\dim S$ comparisons never suffice for this class. If distances for all of S are preserved after compression and $\dim S\ge2$, no outside use is possible. Otherwise choose two orthogonal inputs both having positive B expectation by taking symmetric and antisymmetric combinations of an occupied eigenvector of B and another orthogonal vector. The above inequality rules that out.

## 4. The exact F18 minimum

Use the four original rays labeled 0,1,2,3 and the competing fourth alternative labeled 4 from [the pinned input](SCOPE.md). They span four dimensions. The four comparisons **01, 02, 12, 04** suffice. The first triangle has
$$
 \operatorname{Im}(g_{01}g_{12}g_{20})=155/31104,\qquad g_{ij}=\langle v_i,v_j\rangle .
$$
The rays 0,1,2,4 are independent because their Gram has determinant $295/21710592>0$.

Here is a short proof of exclusion. A missing vector b in section 3 has a projection onto each tested pair plane either zero or proportional to a signed eigenvector. Taking inner products of its eigenvector equation with the two rays and eliminating the eigenvalue gives, with $\beta_i=\langle v_i,b\rangle$,
$$
 (|\beta_i|^2+|\beta_j|^2)g_{ij}=2\beta_i\overline{\beta_j}.
$$
Indeed a nonzero projected eigenvector with eigenvalue h obeys $(1-h)\beta_i=g_{ij}\beta_j$ and $(1+h)\beta_j=\overline{g_{ij}}\beta_i$. The two equations give the identity, also valid in the zero case. All four tested overlaps are nonzero, so a zero coefficient propagates throughout the connected test graph. All four coefficients cannot vanish by independence. Multiplying around 012 would then give a strictly positive real cyclic product, contradicting the displayed imaginary part. Four comparisons are sufficient and the preceding lower bound makes four minimal. These are mathematical constraints on an assignment, not four physical measurements.

**Exact verification.** The script independently checks all 16 sign choices. For the column matrix V of rays 0,1,2,4, $H=V^\dagger V$, and $J=(i,j)$, the compressed pair-plane projector is $H_{:,J}H_{J,J}^{-1}H_{J,:}$. Each signed projector is half the plane projector plus or minus $(P_i-P_j)/(2d_{ij})$. The script rounds $1/d_{ij}$ down with a certified error below $10^{-9}$. The sum of four projector errors has norm at most $2\cdot10^{-9}$. Positive leading minors of the rational compressed sum minus $9.1\cdot10^{-6} H$ give the conservative bound $\mu>9\cdot10^{-6}$. It establishes strictness, not a practical error tolerance.

## 5. What counts as an extra distinction

When the four distances survive globally, any nonzero outside occupation forces at least one distance to fall upon applying C. More precisely its relative loss for some comparison is at least $\mu\,\mathrm{Tr}B/4$. Thus a distinction must involve an internal difference within T, or coherence between S and T, or both. This conclusion applies to the joint output family. It does not demand that every individual axis be separately identifiable, that such a relationship existed before the assignment, or that any physical event takes place. If the global span is merely re-embedded, the new distinction can be relational to the old span.

The test concerns the orthogonal complement of the full global input span. The complementary subsystem E in the [previous hiding theorem](SCOPE.md) is a tensor factor. These two notions are different. No upper bound on E or proof of receiver delivery follows.
