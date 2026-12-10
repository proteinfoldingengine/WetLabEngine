# Coherent-record capacity: preservation, quietness, and provenance

## Status, sources, and scope

This is the analytical coherent-record portion of the [prospective capacity contract](CONTRACT.md), committed before new numerical execution at `76d6eea3e2a6a0ae7e77bea82f7b576248e4adf5`. It is a scoped mathematical audit, not a physical initiation law or a completed scientific-stage certification.

The stable-image label-loss bound and a saturating coherent control were already reported in [shared-thread entry 7571354119](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571354119). They are reproduced and independently proved here. The weaker one-use quietness control, its failure under reuse, and the global record-preservation obstruction were derived analytically during contract preparation and explicitly disclosed there. They are not blind discoveries made by the numerical test.

Scientific source is fixed at `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`: [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py), blob `2b722dc944b0c36361265fcdc6e37bc2d841067b`, and [MINIMAL_RECORD_DILATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/MINIMAL_RECORD_DILATION.md).

All unitary results below concern the existing nine-dimensional pointer–carrier space with no additional participant. A general completely positive trace-preserving map is a different operational class. The open-channel and ancillary controls in the contract prevent extending these obstructions to all quantum dynamics.

## 1. Definitions and the three quiet requirements

Use pointer-first order

\[
\mathcal H=\mathbb C_R^3\otimes\mathbb C_C^3.
\]

For indices \(i=0,1,2\), interpreted modulo three, define

\[
m_i=|i,i\rangle,\qquad
E=\sum_i|m_i\rangle\langle m_i|,\qquad
Q=I-E.
\]

A definite match \(m_i\) has carrier coordinate equal to the historical pointer label. A repaired carrier lies in \(Q\). The pointer projectors are

\[
R_i=|i\rangle\langle i|\otimes I.
\]

The archived Kraus amplitudes and isometry are

\[
K_i=\frac{I-|i\rangle\langle i|}{\sqrt2},
\qquad
V=\sum_i |i\rangle\otimes K_i.
\]

Its orthonormal columns and complementary quiet vectors are

\[
\phi_i=V|i\rangle
=\frac{|i+1,i\rangle+|i+2,i\rangle}{\sqrt2},
\qquad
t_i=\frac{|i+1,i\rangle-|i+2,i\rangle}{\sqrt2}.
\]

Set

\[
S=VV^\dagger=\sum_i|\phi_i\rangle\langle\phi_i|,
\qquad
T=\sum_i|t_i\rangle\langle t_i|=Q-S.
\]

The mutually orthogonal spaces \(E,S,T\) each have dimension three. The coherent source family is every state \(V\rho V^\dagger\), equivalently every density matrix supported in \(S\).

Three conditions must be distinguished:

1. **Exact preservation:** every coherent source density matrix is unchanged.
2. **Stable source image:** \(USU^\dagger=S\), equivalently preservation of the single uniform source state \(S/3\).
3. **One-use quietness:** \(US\subseteq Q\), equivalently \(EUS=0\).

For a unitary, condition 1 implies that its restriction to \(S\) is a common scalar phase. Condition 2 permits a nontrivial unitary within \(S\). Condition 3 permits the source image to move elsewhere in \(Q\).

Historical-pointer preservation also has two distinct meanings. On a matched input it means the output is supported in \(R_i\). Global preservation means \([U,R_i]=0\) for every \(i\). The latter protects pointer labels on every input, including quiet preparations.

For each definite match define

\[
r_i=\langle m_i|U^\dagger Q U|m_i\rangle,
\qquad
d_i=1-\langle m_i|U^\dagger R_i U|m_i\rangle.
\]

These are probabilities per application. They are not elapsed-time rates or probabilities that the unitary itself occurs.

## 2. Stable coherent source image: repair costs historical-label retention

### Theorem 1

If \(U\) is unitary and \(USU^\dagger=S\), then for every matched input

\[
\boxed{d_i\ge \frac{r_i}{2}.}
\]

In particular, exact preservation of its historical pointer label forces \(r_i=0\).

### Proof

Because \(m_i\perp S\), invariance of \(S\) gives

\[
Um_i\in S^\perp=E\oplus T.
\]

In the orthonormal \(t_j\) basis one has the exact identity

\[
TR_iT=\frac12\left(T-|t_i\rangle\langle t_i|\right)
\le \frac12T.
\]

The diagonal entry is zero for \(j=i\), since neither pointer coordinate in \(t_i\) is \(i\). For \(j\ne i\), precisely one of its two equal-amplitude pointer coordinates is \(i\), giving \(1/2\). Different carrier coordinates eliminate the off-diagonal entries.

Write \(Um_i=x+y\) with \(x\in E\) and \(y\in T\). The pointer projectors commute with \(E\) and \(Q\), so the cross terms between these sectors vanish. Therefore

\[
\begin{aligned}
d_i
&=\langle x|(I-R_i)|x\rangle
 +\langle y|(I-R_i)|y\rangle\\
&\ge \frac12\|y\|^2
=\frac12 r_i.
\end{aligned}
\]

This argument does not require global commutation of \(U\) with the pointer projectors. It already rules out positive repair with label preservation on the matched inputs alone. \(\square\)

### Sharp constructive control

The vectors \(m_i,t_{i+1}\) form three orthogonal pairs. Define

\[
U_c=I-\sum_i
|m_i-t_{i+1}\rangle\langle m_i-t_{i+1}|.
\]

On each pair this exchanges \(m_i\) and \(t_{i+1}\), and it fixes the orthogonal complement. Hence it is unitary, fixes \(S\) pointwise, and satisfies

\[
r_i=1,\qquad d_i=\frac12.
\]

The bound is sharp. A rotation by \(\theta\) in each of these planes gives \(r_i=\sin^2\theta\) and \(d_i=r_i/2\).

The cyclic pairing is a supplied construction. It is not selected by the archived preparation, and it need not respect every simultaneous permutation of the coordinate labels.

## 3. One-use quietness is weaker: a closed countercontrol

Define the row versions of the preceding quiet vectors:

\[
\psi_i=\frac{|i,i+1\rangle+|i,i+2\rangle}{\sqrt2},
\qquad
\omega_i=\frac{|i,i+1\rangle-|i,i+2\rangle}{\sqrt2}.
\]

Their projectors will be denoted

\[
P_{\rm row}=\sum_i|\psi_i\rangle\langle\psi_i|,
\qquad
W=\sum_i|\omega_i\rangle\langle\omega_i|.
\]

They are orthogonal and sum to \(Q\).

### Theorem 2: the disclosed weak-quiet control

The operator

\[
\boxed{
U_w=\sum_i\left(
|\psi_i\rangle\langle m_i|
+|\omega_i\rangle\langle\phi_i|
+|m_i\rangle\langle t_i|
\right)
}
\]

is unitary. It satisfies \(E U_w S=0\) and repairs every match while preserving its original pointer label:

\[
U_wm_i=\psi_i,\qquad r_i=1,\qquad d_i=0.
\]

### Proof

Both ordered collections

\[
\{m_i,\phi_i,t_i\}_{i=0}^2,
\qquad
\{\psi_i,\omega_i,m_i\}_{i=0}^2
\]

are orthonormal bases of \(\mathcal H\). The displayed operator maps the first basis to the second, so it is unitary.

The image \(\psi_i\) has pointer coordinate exactly \(i\) and carrier support entirely outside \(i\). Also \(U_w\phi_i=\omega_i\in Q\), so every initial coherent source state remains quiet for this one application. \(\square\)

### Why this does not satisfy the stronger task

The source image changes:

\[
U_w S U_w^\dagger=W\ne S.
\]

For example, the uniform source state changes from \(S/3\) to \(W/3\). Global pointer labels are not preserved: \([U_w,R_i]\ne0\). Inputs in the other quiet subspace \(T\) are moved into \(E\), so the full quiet state \(Q/6\) has matching probability \(1/2\) after one application.

The construction uses the supplied cyclic orientation. It commutes with cyclic relabelings, but an odd simultaneous permutation reverses the signs of its second and third summands while leaving the first unchanged. Thus it does not define a channel covariant under all simultaneous coordinate permutations.

Most importantly, quietness fails under reuse. From \(U_wS U_w^\dagger=W\),

\[
\operatorname{Tr}\!\left[
E U_w^2\frac S3(U_w^\dagger)^2
\right]
=\frac{\operatorname{Tr}(TW)}3
=\frac12.
\]

To obtain the last equality, note that \(\langle t_i|\omega_j\rangle\) vanishes when \(i=j\). The six remaining overlaps have squared magnitude \(1/4\), so \(\operatorname{Tr}(TW)=3/2\).

This control rejects any argument that silently replaces one-use membership in \(Q\) with unchanged quiet preparations, global record preservation, or persistent quiet dynamics.

## 4. Global record preservation removes the one-use loophole

### Theorem 3

Suppose a unitary obeys

\[
[U,R_i]=0\quad\text{for all }i,
\qquad EUS=0.
\]

Then \(r_i=0\) for every matched input.

### Proof

Global record preservation gives

\[
U=\sum_i |i\rangle\langle i|\otimes U_i,
\]

with each \(U_i\) unitary on the carrier. For every source column,

\[
EU\phi_j
=\frac1{\sqrt2}\sum_{i\ne j}
|i,i\rangle\langle i|U_i|j\rangle.
\]

The vectors \(|i,i\rangle\) are orthogonal. Therefore quietness implies

\[
\langle i|U_i|j\rangle=0\qquad(j\ne i).
\]

The norm of row \(i\) of \(U_i\) then forces \(|\langle i|U_i|i\rangle|=1\). Its column norm forces every other entry in column \(i\) to vanish. Thus

\[
U_i|i\rangle=e^{i\alpha_i}|i\rangle,
\qquad
Um_i=e^{i\alpha_i}m_i.
\]

No matched carrier leaves its coordinate. \(\square\)

The theorem requires only one-use quietness of the coherent source family. Its stronger operational premise is global protection of the historical pointer projectors.

## 5. Persistent quietness under the same unitary

### Theorem 4

If

\[
U^nS\subseteq Q\qquad\text{for every integer }n\ge0,
\]

then \(d_i\ge r_i/2\) for every matched input.

### Proof

Define the cyclic subspace

\[
\mathcal C=\operatorname{span}\{U^n S:n\ge0\}.
\]

It lies in \(Q\). It is invariant under \(U\); in finite dimension, injectivity gives \(U\mathcal C=\mathcal C\). Therefore \(\mathcal C^\perp\) is invariant too.

Since \(E\perp\mathcal C\), one has \(UE\perp\mathcal C\), and in particular \(UE\perp S\). Every output \(Um_i\) consequently lies in \(E\oplus T\). The proof of Theorem 1 now applies unchanged. \(\square\)

This is a statement about repeated use of the same closed unitary. It does not assume, or derive, a scheduler, a physical clock, reset operations, or a different operation between uses.

## 6. Proof-only symmetry aside

This aside adds a stated symmetry hypothesis and is not a further numerical campaign.

Suppose the unitary channel is covariant under every simultaneous permutation of pointer and carrier coordinates, the coherent source family remains in \(Q\) after one use, and each matched input retains its original pointer label. Then no matched input is repaired.

First, channel covariance implies for every permutation \(\pi\),

\[
P_\pi U P_\pi^\dagger=\chi(\pi)U
\]

for a scalar phase. A transposition has order two, so \(\chi^2=1\). Taking determinants in dimension nine also gives \(\chi^9=1\); hence \(\chi=1\). Transpositions generate the permutation group, so \(U\) commutes with all \(P_\pi\).

The unique permutation-invariant quiet ray is

\[
q=\frac1{\sqrt6}\sum_{i\ne j}|i,j\rangle\in S.
\]

Its image is both invariant and quiet, so \(Uq=e^{i\alpha}q\). For a matched input \(m_i\), preservation of pointer \(i\) and invariance under the transposition fixing \(i\) force

\[
Um_i=a_i m_i+b_i\psi_i.
\]

Orthogonality to \(Uq\), with \(\langle q|\psi_i\rangle=1/\sqrt3\), gives \(b_i=0\). Thus no repair occurs.

This is simultaneous-coordinate-permutation covariance, not an assertion of invariance under arbitrary changes to the relative physical input geometry.

## 7. Interpretation

The coherent source image occupies only three of the six quiet dimensions. Those remaining dimensions can receive matched population under a closed unitary. Whether that constitutes the requested response depends on the accompanying constraints:

- preserving the coherent source image forces historical-label loss of at least half the repair probability;
- preserving only one-use quiet membership permits the constructed \(U_w\), but changes the preparation, fails global record preservation, and creates matches on reuse;
- global record preservation or permanent quietness removes that loophole.

These are capacity and access statements within specified operational classes. They do not select a positive coupling, make the preparation space physically available, or provide an archived operation that launches the response.

