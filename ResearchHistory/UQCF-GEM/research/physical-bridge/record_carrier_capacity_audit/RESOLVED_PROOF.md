# Resolved record: balance, open dynamics, and independent ancillary capacity

## Scope and prior work

This note proves analytical gates A, D, E and F of [CONTRACT.md](CONTRACT.md), committed before the new numerical execution at `76d6eea3e2a6a0ae7e77bea82f7b576248e4adf5`. It concerns population-moving repair of a record–carrier match. It does not identify the occurrence of an interaction, select a coupling strength, or derive a physical environment.

The resolved balance law and coherent/resolved resource distinction were already reported in [shared-thread comment 7571354119](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571354119). The smaller independent-qubit construction and full-rank ancillary bound were already reported in [comment 7571743390](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571743390). They are known results being independently reconstructed and verified here, not blind predictions or a novelty claim. The explicit two-Kraus form below makes the open-dynamics rejecting control and its unitary realization directly comparable.

The source instrument and record representation are pinned at scientific SHA `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, particularly `genesis_covariant_actualization/record_dilation.py` and `MINIMAL_RECORD_DILATION.md`. The latter explicitly distinguishes the mathematical form of a record complement from its physical existence and availability.

## 1. Objects and the quiet requirement

Use the pointer-first space

\[
\mathcal H=\mathbb C_R^3\otimes\mathbb C_C^3.
\]

For indices \(i=0,1,2\), define

\[
m_i=|i,i\rangle,\qquad
E=\sum_i|m_i\rangle\langle m_i|,\qquad
Q=I-E,\qquad
R_i=|i\rangle\langle i|\otimes I_C.
\]

Here \(\operatorname{rank}E=3\) and \(\operatorname{rank}Q=6\). A matched input \(m_i\) has the carrier in the coordinate named by the pointer. A quiet state has support in \(Q\).

The archived instrument has

\[
K_i=\frac{I-|i\rangle\langle i|}{\sqrt2},\qquad
V=\sum_i |i\rangle\otimes K_i.
\]

Writing \(S=VV^\dagger\), resolving the pointer in \(S/3\) and averaging its outcome gives exactly \(Q/6\). Thus \(Q/6\) is an actual resolved preparation in the specified archive representation, not a substitute for the coherent state \(S/3\).

For a completely positive trace-preserving map \(\Phi\) on the pair, set

\[
r=\operatorname{Tr}\!\left[Q\Phi(E/3)\right],\qquad
a=\operatorname{Tr}\!\left[E\Phi(Q/6)\right].
\]

The first is the mean probability of a matched carrier leaving its recorded coordinate. The second is the mean probability that a quiet resolved input becomes a match. Individual matched inputs have

\[
r_i=\operatorname{Tr}\!\left[Q\Phi(|m_i\rangle\langle m_i|)\right],
\qquad r=\frac13\sum_i r_i.
\]

Perfect quietness is weaker than leaving every quiet density matrix unchanged. It only requires the output to stay in \(Q\). For a positive channel, \(a=0\) already guarantees this for every \(Q\)-supported state: each such density matrix obeys \(0\le\rho\le Q\), so positivity gives

\[
0\le\operatorname{Tr}[E\Phi(\rho)]
\le\operatorname{Tr}[E\Phi(Q)]=0.
\]

Thus the no-go below applies to the user's weaker “stays quiet” condition as well as exact state preservation. The coherent uniform preparation \(S/3\) does not have full support on \(Q\), and cannot be substituted in this argument.

## 2. Balance theorem for the resolved pair

**Theorem.** Every trace-preserving channel satisfies

\[
\boxed{3r-6a=3-\operatorname{Tr}[E\Phi(I)].}
\]

**Proof.** Trace preservation and \(Q=I-E\) give

\[
3r=\operatorname{Tr}[Q\Phi(E)]
=3-\operatorname{Tr}[E\Phi(E)].
\]

Linearity gives

\[
6a=\operatorname{Tr}[E\Phi(Q)]
=\operatorname{Tr}[E\Phi(I)]-\operatorname{Tr}[E\Phi(E)].
\]

Subtracting proves the identity. \(\square\)

For a unital channel, \(\Phi(I)=I\), so

\[
\boxed{r=2a.}
\]

This includes all closed unitaries on the existing pair and all unital mixtures or unread projective measurements on it. If every quiet preparation stays quiet, then \(a=0\), hence \(r=0\). Since every \(r_i\ge0\), all three individual matched inputs also have zero repair probability.

The result does not require historical-pointer preservation: even permitting pointer changes cannot evade this resolved unital balance while retaining perfect quietness.

### Carrier-only extension

For \(\Phi=\operatorname{id}_R\otimes\Psi_C\), where \(\Psi\) is any trace-preserving carrier channel,

\[
\begin{aligned}
\operatorname{Tr}[E\Phi(I)]
&=\sum_i\langle i|\Psi(I_C)|i\rangle\\
&=\operatorname{Tr}\Psi(I_C)=3.
\end{aligned}
\]

Therefore \(r=2a\) even if \(\Psi\) is nonunital. Supplying carrier dissipation without a joint operation that consults the record does not solve this relational task. A record-conditioned joint channel is a different class and is not ruled out.

## 3. A joint nonunital countercontrol

Define the normalized equal superposition of the other two carrier coordinates,

\[
v_i=\frac1{\sqrt2}\sum_{j\ne i}|j\rangle,
\qquad
\psi_i=|i\rangle\otimes v_i,
\qquad
J=\sum_i|\psi_i\rangle\langle m_i|.
\]

The vectors \(\psi_i\) are orthonormal, lie in \(Q\), and retain their respective pointer labels. Consequently,

\[
J^\dagger J=E,\qquad QJ=J,\qquad JQ=0.
\]

For any \(0\le g\le1\), let

\[
K_0=Q+\sqrt{1-g}\,E,\qquad K_1=\sqrt g\,J,
\]

and

\[
\Phi_g(\rho)=K_0\rho K_0^\dagger+K_1\rho K_1^\dagger.
\]

Completeness follows directly:

\[
K_0^\dagger K_0+K_1^\dagger K_1
=Q+(1-g)E+gE=I.
\]

For every \(Q\)-supported state, \(K_0\rho K_0^\dagger=\rho\) and \(K_1\rho K_1^\dagger=0\). Thus **every quiet density matrix is unchanged**, a stronger result than quiet membership.

On a matched input,

\[
\Phi_g(|m_i\rangle\langle m_i|)
=(1-g)|m_i\rangle\langle m_i|+g|\psi_i\rangle\langle\psi_i|.
\]

It follows that

\[
\boxed{r_i=r=g,\qquad a=0.}
\]

Every \(K_\alpha\) commutes with every \(R_i\). Equivalently, the dual channel fixes each historical-label projector. No matched input changes its original pointer label. This is preservation of the label projectors, not a claim that arbitrary reduced pointer coherences remain unchanged on every input.

For \(g>0\),

\[
\Phi_g(I)=Q+(1-g)E+gJJ^\dagger\ne I.
\]

In particular, \(\operatorname{Tr}[E\Phi_g(I)]=3(1-g)\), and the general balance identity reads \(3r-6a=3g\), as required.

This is the explicit rejecting control against an all-CPTP impossibility claim. It is a supplied joint **nonunital** channel. At \(g=1\), its two Kraus operators are \(Q,J\). They are linearly independent. A single-Kraus trace-preserving map on this same finite square space would be unitary, so the nontrivial construction cannot be reduced to one Kraus operator.

## 4. Pure-qubit closed-unitary realization

Append an independent two-level system \(B\) initially in \(|0\rangle\). Set

\[
A=J\otimes|1\rangle\langle0|,\qquad
M=A^\dagger A=E\otimes|0\rangle\langle0|,
\qquad
N=AA^\dagger=JJ^\dagger\otimes|1\rangle\langle1|.
\]

The projections \(M,N\) are orthogonal. The partial isometry \(A\) maps the range of \(M\) isometrically to the range of \(N\), and \(A^2=0\). Define

\[
\boxed{
U_g=I+(\sqrt{1-g}-1)(M+N)+\sqrt g\,(A-A^\dagger).
}
\]

On each orthogonal plane spanned by \(|m_i,0\rangle\) and \(|\psi_i,1\rangle\), this is a real orthogonal rotation:

\[
\begin{aligned}
U_g|m_i,0\rangle
&=\sqrt{1-g}|m_i,0\rangle+\sqrt g|\psi_i,1\rangle,\\
U_g|\psi_i,1\rangle
&=\sqrt{1-g}|\psi_i,1\rangle-\sqrt g|m_i,0\rangle.
\end{aligned}
\]

It is the identity on the orthogonal complement, hence unitary. In particular,

\[
U_g(\xi\otimes|0\rangle)=\xi\otimes|0\rangle
\quad\text{for every }\xi\in\operatorname{ran}Q.
\]

Tracing out \(B\) after a blank-zero input gives exactly \(\Phi_g\) above. The ancillary capacity receives the distinction between an already quiet input and a repaired match.

The unitary commutes with every \(R_i\otimes I_B\). Since common coordinate permutations take \(m_i\) to \(m_{\pi(i)}\) and \(\psi_i\) to \(\psi_{\pi(i)}\), they also commute with \(J\) and \(U_g\), with the ancillary system unchanged. This is the stated permutation symmetry, not an assertion of unrestricted basis covariance without transforming the supplied data.

### Minimality in the contracted class

An independent ancillary space of dimension one adds no capacity: its closed unitary is a unitary on the existing pair and obeys \(r=2a\). A pure ancillary qubit realizes \(r>0,a=0\), with original pointer preservation. Therefore ancillary dimension two is minimal **among independent-ancilla closed-unitary realizations of this task**.

No distinct physical qubit is inferred as universally necessary. The abstract nonunital channel can instead be taken as an effective description, whose physical realization and resource accounting require additional premises.

### One-use capacity is not a reset mechanism

At \(g=1\), the first application sends \(|m_i,0\rangle\) to \(|\psi_i,1\rangle\). Reusing the same unitary sends it to \(-|m_i,0\rangle\). The overall phase has no observable effect: the second application returns the matched carrier and the blank-zero ancillary state. Repeated one-way repair would require an additional account of resource renewal, discharge, or different dynamics. No reset is inferred from this construction.

## 5. Full-rank independent ancillary bound

Let a finite ancillary system begin in a state \(\tau\) independent of the pair, with extreme eigenvalues

\[
0<m\le\lambda(\tau)\le M.
\]

For an arbitrary joint unitary \(U\), define

\[
\begin{aligned}
r&=\operatorname{Tr}\left[(Q\otimes I)U(E/3\otimes\tau)U^\dagger\right],\\
a&=\operatorname{Tr}\left[(E\otimes I)U(Q/6\otimes\tau)U^\dagger\right].
\end{aligned}
\]

Writing \(E'=E\otimes I\), \(Q'=Q\otimes I\), finite-dimensional unitarity gives

\[
t=\operatorname{Tr}[Q'UE'U^\dagger]
=\operatorname{Tr}[E'UQ'U^\dagger].
\]

Both sides equal \(\operatorname{Tr}E'-\operatorname{Tr}[E'UE'U^\dagger]\). From \(mI\le\tau\le MI\) and positivity of the trace against a positive operator,

\[
3r\le Mt,\qquad 6a\ge mt.
\]

Thus

\[
\boxed{r\le2\frac{M}{m}\,a.}
\]

Exact quietness \(a=0\) forbids positive repair for every independent **full-rank** ancillary state in this class, however large its finite dimension. Historical-pointer preservation is not needed for this bound.

The proof does not apply when \(m=0\), to initially correlated ancillary states, or to a nonunitary joint law not covered by this closed implementation model.

### Saturation by the contracted mixed-qubit controls

For \(\tau_p=\operatorname{diag}(p,1-p)\), \(1/2\le p<1\), the unitary \(U_g\) gives

\[
\boxed{r=pg,\qquad a=\frac{1-p}{2}g.}
\]

On a matched input, only the blank-zero ancillary component participates in forward repair. On \(Q/6\), half its population lies in the three-dimensional \(JJ^\dagger\) subspace; only ancillary level one enables the reverse transition. Consequently, for \(g>0\),

\[
r=2\frac{p}{1-p}\,a,
\]

which saturates the bound. At \(p=1/2\), the ordinary unital balance is restored. At \(p=1\), the state is not full rank, the finite ratio bound is inapplicable, and the pure-blank construction has \(r=g,a=0\).

## 6. What this establishes

The resolved record occupies all of the six-dimensional quiet support relevant to the test. Closed reversible dynamics on the pair cannot move matched population into that support without a compensating reverse transfer. A joint nonunital channel can perform the directed task, and an independent pure qubit provides a minimal closed-unitary realization in the specified class.

This identifies conditional capacity and where the displaced distinction goes. It does not show that the archive produces the ancillary blank, makes it available, selects \(g>0\), or engages the constructed operation. Those remain operational premises to be supplied or derived separately. No physical initiation or emission-rate claim is made.
