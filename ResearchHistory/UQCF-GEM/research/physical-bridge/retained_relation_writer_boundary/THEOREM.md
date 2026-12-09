# Retained relations, covariant selection, and invocation

## Purpose and scope

The preceding one-use audit establishes a conditional response: one inherited writer converts a distinction in the complete retained state into different next responses under the same reader. The present question is what the retained state and inherited event data determine about that writer.

Four statements must be kept separate:

1. A state contains a relation between sectors.
2. Specified operators generate an algebra containing a coupling.
3. The supplied data select a particular physical operation.
4. That operation is invoked.

The results below address the first three statements mathematically and identify the remaining gap to the fourth. Algebra generation does not make the density matrix an available Hamiltonian, implement every generated operator, or initiate an event. These are applications of standard finite-dimensional commutant and covariance arguments, with direct proofs. No general mathematical novelty or new physical law is claimed.

The analytical predictions were disclosed in [CONTRACT.md](CONTRACT.md) before the new scientific execution. The inherited physical source remains `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. Native bridge: **NOT_DERIVED**. Physical result: **Not claimed**. `scientific_breakthrough=false`.

## 1. Inputs, selectors, and the unitary-channel convention

Let

\[
\mathcal H=\mathcal H_R\oplus\mathcal H_A,
\qquad Q=I_R\oplus0_A,
\qquad H=\begin{pmatrix}C&F\\F^\dagger&D\end{pmatrix},
\]

where \(H\) is a density matrix. The record-sector mass is
\(p(H)=\operatorname{Tr}(QH)\). The block \(F=QH(I-Q)\), viewed as a map from \(\mathcal H_A\) to \(\mathcal H_R\), is the current cross-sector relation. It need not identify a historical event.

A **deterministic covariant unitary-channel selector** assigns one unitary channel

\[
\Phi_x=\operatorname{Ad}_{U_x},\qquad
\operatorname{Ad}_{U}(X)=UXU^\dagger,
\]

to the specified data \(x\). Depending on the question, \(x\) can be \(H\), \((H,Q)\), or \(H\) together with individually specified event operators. Under a joint change of basis, covariance means

\[
\Phi_{G\cdot x}
=\operatorname{Ad}_{G}\circ\Phi_x\circ\operatorname{Ad}_{G^\dagger}.
\]

This is covariance of the selected operation as a channel on arbitrary test inputs. It is stronger than specifying only a scalar response or only the output on the particular state \(H\).

The unitary representing a channel is defined only up to a global phase. Consequently the relevant selection question is not literal equality of matrices. A selector need not be continuous in its input for the following argument.

### Connected-stabilizer lemma, including global phase

Suppose a continuous family \(G_t\), with \(G_0=I\), fixes every supplied datum. Covariance of the selected unitary channel requires

\[
G_tUG_t^\dagger=\chi(t)U,
\qquad |\chi(t)|=1.
\]

In finite dimension \(d\), determinants give \(\chi(t)^d=1\). Moreover,

\[
\chi(t)=\frac1d\operatorname{Tr}(U^\dagger G_tUG_t^\dagger)
\]

is continuous, and \(\chi(0)=1\). A continuous function from a connected interval into the finite set of \(d\)-th roots of unity is constant. Hence

\[
G_tUG_t^\dagger=U
\quad\text{for every }t.
\]

Thus a uniquely selected unitary channel must have a representative commuting with the connected stabilizer. This conclusion already accounts for global-phase freedom.

### Why a single sign symmetry is insufficient

For equal sector dimensions, let

\[
J=\begin{pmatrix}0&I\\I&0\end{pmatrix},
\qquad Z_\phi=e^{i\phi}I_R\oplus I_A.
\]

At \(\phi=\pi\), \(Z_\pi JZ_\pi^\dagger=-J\), so the channel of this sector swap is invariant under that one sign symmetry. The swap does not preserve \(Q\). At \(\phi=\pi/2\), the two off-diagonal blocks instead acquire opposite phases, which cannot be one common global phase. The continuous relative-phase group, rather than the sign alone, supports the general obstruction.

## 2. What a state alone can select

### Theorem 1: state-only unitary selection leaves the state unchanged

If the only supplied datum is \(H\), every deterministic conjugation-covariant unitary-channel selector satisfies

\[
[U_H,H]=0,
\qquad U_HHU_H^\dagger=H.
\]

**Proof.** Every \(G_t=e^{itH}\) fixes \(H\). The connected-stabilizer lemma implies \([U_H,e^{itH}]=0\) for all \(t\). Differentiating at zero gives \([U_H,H]=0\).

More strongly, all unitary transformations within each spectral eigenspace of \(H\) fix the input. Their connected unitary groups force \(U_H\) to be a scalar phase on each such eigenspace. The selector can choose spectral phases, but these phases do not change its input state. ∎

This theorem concerns a uniquely selected closed-system unitary channel from the state alone. It does not exclude dissipative state evolution, an independently supplied Hamiltonian, stochastic dynamics, or a covariant state-output specification that lacks a covariantly selected unitary implementation.

A projector selected covariantly from \(H\) alone also commutes with \(H\): the same stabilizer \(e^{itH}\) must fix that projector. Thus defining a sector projector as a state-only covariant function does not supply an independent noncommuting relation. The inherited event tuple is a different input resource.

## 3. Dephased inputs and the relative-sector phase

### Theorem 2: block-diagonal data cannot select a mass-changing unitary channel

Suppose \(F=0\), and every other supplied operator is block diagonal with respect to \(Q\). Every deterministic covariant unitary-channel selector from those data obeys

\[
[U,Q]=0,
\qquad \operatorname{Tr}(QUHU^\dagger)=\operatorname{Tr}(QH).
\]

**Proof.** For every real \(\phi\),

\[
Z_\phi=e^{i\phi Q}=e^{i\phi}I_R\oplus I_A
\]

fixes \(H\) and every specified block-diagonal operator. The connected-stabilizer lemma gives \([U,Z_\phi]=0\) for all \(\phi\), and therefore \([U,Q]=0\). The equality of sector masses follows by cyclicity of the trace. ∎

For the smaller input \((H,Q)\), where \([H,Q]=0\), the family \(e^{itH}\) also fixes both data. In that smaller case \([U,H]=0\), so the entire state is unchanged. Additional block-diagonal event operators can permit changes within a sector; they still do not remove the sector-mass obstruction.

The theorem applies to both dephased controls from the preceding audit, even if the individually specified inherited events \(P_0,P_1\) are included. Their common current mass is \(5/6\). A selector in this class cannot change that mass. The inherited external writer nevertheless gives next masses \(7/12\) and \(8/15\), because that writer is additional coupling data and is not fixed by the relative-phase symmetry. The successful conditional response does not establish selection of its operation from the smaller input.

The theorem also applies if the supplied current observable algebra is
\(\mathcal A=\mathbb C I_R\oplus\mathcal B(\mathcal H_A)\): relative-sector phase fixes this algebra pointwise. More internal record detail, a scalar time parameter, or additional block-diagonal operators does not itself break this symmetry.

## 4. Coherent inputs: the exact archived writer and one scalar response

The coherent inputs of the preceding audit have diagonal \(C_j,D,F_j\), with

\[
F_1=\operatorname{diag}(\sqrt7/10,\sqrt2/15),
\qquad F_2=\operatorname{diag}(1/10,\sqrt{11}/15).
\]

They do not commute with \(Q\), so Theorem 2 cannot be applied to them.

### A residual symmetry excludes the exact archived unitary channel

For either coherent input, the operator

\[
S=\operatorname{diag}(1,-1,1,-1)
\]

fixes both \(H_j\) and \(Q\). It also belongs to the connected stabilizer

\[
\operatorname{diag}(e^{i\alpha},e^{i\beta},e^{i\alpha},e^{i\beta}).
\]

The inherited `local_writer_fixed_order()` constructs

\[
L=\begin{pmatrix}
\sqrt{I-M_0M_0^\dagger}&M_0\\
-V_0M_0^\dagger&V_0\sqrt{I-M_0^\dagger M_0}
\end{pmatrix},
\quad
M_0=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix}.
\]

Here \(V_0\) is derived as the polar factor of \(M_0\); it is not an independent extra parameter. In zero-based indexing, \(L_{03}=-1/3\), while \((SLS^\dagger)_{03}=1/3\). The entry \(L_{00}\) is strictly positive and unchanged, because \(\sqrt{I-M_0M_0^\dagger}\) is positive definite. Thus no global phase can satisfy
\(SLS^\dagger=e^{i\varphi}L\).

Consequently \((H_j,Q)\) alone cannot covariantly select this exact unitary channel. This is a statement about the specific inherited writer, not an obstruction to every coherent response.

### Exact channel selection is stronger than the scalar target

For any \(S\) fixing \(H\) and \(Q\),

\[
\operatorname{Tr}\!\left(Q(SLS^\dagger)H(SL^\dagger S^\dagger)\right)
=\operatorname{Tr}(QLHL^\dagger).
\]

The distinct channels in this stabilizer orbit therefore give the same scalar at this input. Failure to select the exact channel does not prove that its one scalar response is impossible, or that the scalar specifies a unique channel.

### Theorem 3: a nonzero relation is the formal possibility boundary for one scalar

For a given pair \((H,Q)\), a conjugation-covariant unitary-valued state function can change \(\operatorname{Tr}(QH)\) only if \(F\ne0\). Conversely, if \(F\ne0\), there exist such mathematical functions that change this mass at that pair.

**Proof of necessity.** If \(F=0\), then \([H,Q]=0\), and Theorem 2 applies.

**Proof of sufficiency as a formal existence statement.** Set

\[
K=[Q,H]=\begin{pmatrix}0&F\\-F^\dagger&0\end{pmatrix},
\qquad U_\theta(H,Q)=e^{\theta K},\qquad \theta\in\mathbb R.
\]

Since \(K^\dagger=-K\), this is unitary. Commutators and the exponential transform covariantly under joint conjugation. For
\(p(\theta)=\operatorname{Tr}(Q U_\theta H U_\theta^\dagger)\),

\[
\begin{aligned}
p'(0)
&=\operatorname{Tr}(Q[K,H])\\
&=\operatorname{Tr}([H,Q]K)\\
&=-\operatorname{Tr}(K^2)
=\|[Q,H]\|_{\rm HS}^2
=2\|F\|_{\rm HS}^2.
\end{aligned}
\]

For \(F\ne0\), this derivative is strictly positive. Sufficiently small positive \(\theta\) changes the mass; the opposite sign gives the opposite local direction. ∎

This is an existence counterexample to an overly broad impossibility claim. It is **not** an inherited update rule, a physical prescription, or a proposed new interaction. Covariance does not choose \(\theta\), its sign, or an invocation. A map sending an unknown density matrix to \(U_\theta(H,Q)H U_\theta(H,Q)^\dagger\) is generally nonlinear in that density matrix and is not thereby a quantum channel. Mathematical dependence on \(H\) does not establish an ability to program a unitary from one available quantum state.

For the frozen coherent pair, the derivatives are \(71/450\) and \(53/450\). Both dephased derivatives vanish. The two rank-one diagnostic states in the contract both have derivative \(1/128\). These exact formulas follow from their blocks \(F\); the audit verifies them without adding finite-\(\theta\) dynamics to the model.

## 5. Polar pairing already present in a coherent state

The polar decomposition of the retained block provides another precise constructive boundary. On its support,

\[
F=W|F|,
\qquad |F|=\sqrt{F^\dagger F},
\qquad W=F|F|^{+},
\]

where \(|F|^{+}\) is the inverse on the nonzero support and zero on its kernel. This defines a unique partial isometry. It transforms covariantly with the pair \((H,Q)\), without choosing singular-vector phases.

If the sector dimensions match and \(F\) is invertible, \(W\) is a unique unitary identification from \(\mathcal H_A\) to \(\mathcal H_R\). Both coherent fixtures have \(W=I_2\) in the archived coordinates. Thus they already retain a common sector pairing.

To show what pairing does and does not determine, consider the diagnostic mathematical family

\[
R_\theta=
\begin{pmatrix}
\cos\theta\,I_R&\sin\theta\,W\\
-\sin\theta\,W^\dagger&\cos\theta\,I_A
\end{pmatrix}.
\]

Its record mass is

\[
p_j(\theta)
=\frac56\cos^2\theta+\frac16\sin^2\theta
+\sin(2\theta)\|F_j\|_*.
\]

The difference for the coherent fixtures is

\[
\Delta p(\theta)=\sin(2\theta)
\left(\frac{\sqrt7-1}{10}+\frac{\sqrt2-\sqrt{11}}{15}\right).
\]

The quantity in parentheses is positive. For example, the exact rational bounds \(\sqrt7>66/25\), \(\sqrt2>141/100\), and \(\sqrt{11}<83/25\) make its numerator \(3\sqrt7-3+2\sqrt2-2\sqrt{11}\) strictly positive. A common pairing can therefore support a common scalar contrast. This family is not asserted to reproduce the archived writer or its exact response values.

Pairing leaves the angle, direction, detailed coupling, and invocation undetermined. For rank-deficient \(F\), its canonical polar factor pairs only the support; a complete unitary identification on the remaining sectors requires an additional choice. At \(F=0\), the canonical partial isometry is zero. Normalizing a vanishing relation does not derive a missing orientation. There is also no uniform robustness or physical control-strength guarantee from a polar factor or an algebra rank alone.

## 6. Individually specified events provide additional orientation

In the inherited four-dimensional fixture,

\[
P_0=I-|e_0\rangle\langle e_0|,
\qquad
P_1=I-|v\rangle\langle v|,
\qquad v=(e_0+e_1)/\sqrt2.
\]

The events act nontrivially on the record sector and as identity on the active sector. Their generated unital algebra is

\[
\mathcal N=C^*(P_0,P_1)
=\mathcal B(\mathcal H_R)\oplus\mathbb C I_A.
\]

The two nonparallel rank-one record losses generate \(M_2\) on \(\mathcal H_R\). Their common fixed sector is \(\mathcal H_A\), which is scalar under this event algebra. The loss span supplies \(Q\), but retaining only that projector discards the event operators' internal orientation.

In particular, the coherent mode sign \(S\) above changes \(P_1\). It is not a stabilizer of the full individually specified tuple \((H,P_0,P_1)\). The smaller-input obstruction to the exact writer cannot be promoted to a no-go for all inherited inputs.

### An algebra as a set is different from identified generators

For individually specified events, a stabilizer fixes each event. Its linear commutant therefore uses equations such as \([X,P_0]=[X,P_1]=0\).

If the only supplied datum is the unlabeled algebra \(\mathcal N\) as a set, a stabilizer need only normalize it:

\[
G\mathcal N G^\dagger=\mathcal N.
\]

The coherent \(S\) normalizes \(\mathcal N\), even though it changes \(P_1\). The same distinction applies to an unordered event set that permits permutations of its members. A scalar pointwise commutant does not prove that the normalizer is scalar. The selection input must specify which of these resources is actually available.

The original functions construct the event tuple and the writer as separate mathematical utilities. `local_writer_fixed_order()` accepts no state or event-tuple argument; `global_writer()` accepts a supplied target block. These implementations do not by themselves establish a rule deriving the selected writer or invocation from the complete current tuple.

## 7. Exact criterion for how much of the active sector is connected

Full-rank \(F\) is sufficient to remove the pointwise stabilizer of the full event tuple, but it is stronger than necessary. The following theorem gives the exact criterion and the remaining disconnected part.

### Theorem 4: the cyclic retained-relation criterion

Let

\[
\mathcal N=\mathcal B(\mathcal H_R)\oplus\mathbb C I_A,
\qquad a=\dim\mathcal H_A,
\]

and let \(H=\begin{pmatrix}C&F\\F^\dagger&D\end{pmatrix}\) be Hermitian. Define

\[
\mathcal K=\operatorname{span}
\{D^k\operatorname{ran}F^\dagger:0\le k<a\}.
\]

Then \(\mathcal K\) reduces \(D\), and

\[
\boxed{
C^*(\mathcal N,H)
=\mathcal B(\mathcal H_R\oplus\mathcal K)
\oplus C^*(D|_{\mathcal K^\perp}).
}
\]

An empty complement is omitted. In particular,

\[
\boxed{
C^*(\mathcal N,H)=\mathcal B(\mathcal H)
\quad\Longleftrightarrow\quad \mathcal K=\mathcal H_A.
}
\]

### Proof

Cayley–Hamilton makes powers \(0,\ldots,a-1\) sufficient, so \(D\mathcal K\subseteq\mathcal K\). Since \(D\) is Hermitian, \(\mathcal K^\perp\) is invariant as well.

An operator commuting with \(\mathcal N\) must have the form

\[
X=\lambda I_R\oplus Y.
\]

Commutation with \(H\) adds precisely

\[
[Y,D]=0,\qquad
F(Y-\lambda I_A)=0,\qquad
(Y-\lambda I_A)F^\dagger=0.
\]

For every \(k\) and every record vector \(u\),

\[
YD^kF^\dagger u
=D^kYF^\dagger u
=\lambda D^kF^\dagger u.
\]

Hence \(Y\) acts as \(\lambda I\) on \(\mathcal K\). The adjoint equations, or equivalently the left relation together with \([Y,D]=0\), remove off-diagonal components between \(\mathcal K\) and its complement. Thus

\[
Y=\lambda I_{\mathcal K}\oplus Z,
\qquad [Z,D|_{\mathcal K^\perp}]=0.
\]

Conversely every such \(X\) commutes with \(\mathcal N\) and \(H\): \(F\) vanishes on \(\mathcal K^\perp\), and \(D\) reduces the decomposition. Therefore

\[
C^*(\mathcal N,H)'
=\mathbb C I_{R\oplus\mathcal K}
\oplus\{D|_{\mathcal K^\perp}\}'.
\]

Taking the finite-dimensional bicommutant gives the stated algebra. The independent scalar and complement summands also force the direct-sum decomposition, including when the two restrictions share spectral values. ∎

### Spectral interpretation and a minimal-rank consequence

If \(D=\sum_\lambda\lambda P_\lambda\), then its spectral projectors are polynomials in \(D\), and

\[
\mathcal K=\bigoplus_\lambda P_\lambda\operatorname{ran}F^\dagger.
\]

Full connection is equivalent to

\[
\operatorname{rank}(FP_\lambda)=\dim\operatorname{ran}P_\lambda
\quad\text{for every eigenspace of }D.
\]

Thus an invertible \(F\) suffices. A rank-one \(F\) can also suffice when \(D\) has simple spectrum and the relation has a nonzero component on every active eigenvector. Degenerate eigenspaces require enough independent components to span the whole eigenspace. The rank of \(F\) alone does not settle this question.

### Positivity caveat for a retained density matrix

If \(H\ge0\) and \(v\in\ker D\), then

\[
\langle 0\oplus v,H(0\oplus v)\rangle=0.
\]

A positive operator annihilates a vector with zero quadratic form, so \(Fv=0\). Consequently

\[
\ker D\subseteq\mathcal K^\perp.
\]

A singular active block therefore prevents full connection to the entire nominated active space. This does not prevent a partial response on its supported part. Positive definite \(D\) alone is not sufficient; the cyclic criterion must still hold.

### Exact implications for the frozen fixtures

| Supplied state | \(\dim\mathcal K\) | Generated algebra | Algebra dimension | Commutant dimension |
| --- | ---: | --- | ---: | ---: |
| Coherent \(H_1,H_2\) | 2 | \(M_4\) | 16 | 1 |
| Dephased \(H_1,H_2\) | 0 | \(M_2\oplus\mathbb C\oplus\mathbb C\) | 6 | 3 |
| \(H_{\rm isolated}\) | 1 | \(M_3\oplus\mathbb C\) | 10 | 2 |
| \(H_{\rm spread}\) | 2 | \(M_4\) | 16 | 1 |

For the isolated diagnostic, \(D=I_2/4\) and \(F\) reaches one active vector, so powers of \(D\) add no direction. For the spread diagnostic, the active off-diagonal term maps that vector toward the other active direction. The same rank-one relation is then cyclic. Both diagnostics are supplied positive states, not claimed native event histories or outputs of the archived handoff family.

When the identified event tuple and a coherent state have scalar joint commutant, the pointwise stabilizer is only global phase. The stabilizer obstruction from the smaller \((H,Q)\) input has disappeared. This establishes algebraic availability of all matrix directions; it neither singles out one element of that algebra nor turns those directions into physically available controls.

## 8. Nonunitary operations and other excluded classes

The unitary-selector hypotheses are essential. For \(r=\operatorname{rank}Q>0\), the reset map

\[
\mathcal R_Q(X)=\operatorname{Tr}(X)\frac{Q}{r}
\]

is completely positive and trace preserving. For example, with an orthonormal record basis \(r_i\) and whole-space basis \(e_j\), its Kraus operators are
\(|r_i\rangle\langle e_j|/\sqrt r\). Their adjoint products sum to identity. It obeys joint covariance,

\[
\mathcal R_{GQG^\dagger}(GXG^\dagger)
=G\mathcal R_Q(X)G^\dagger,
\]

and gives record mass one even for a dephased input. This is a mathematical counterexample to a universal no-interaction claim. It is a supplied diagnostic channel, not an inherited physical operation or a proposal for the Genesis mechanism.

Covariant instruments, dissipative channels, and distributions over operations can also have symmetry properties that differ from one uniquely selected square unitary channel. An external environment, a phase reference, additional operator data, or an independently specified interaction law changes the premises. A scalar trigger can be a function of invariant data without supplying a cross-sector unitary or selecting its target. The results above do not establish a universal impossibility for these other classes.

## 9. Parsimony and the remaining physical gap

| Available mathematical input | What is established | What remains undetermined |
| --- | --- | --- |
| State \(H\) alone; deterministic covariant unitary channel | The selected unitary leaves \(H\) unchanged. | A noncommuting interaction resource or a different operation class. |
| Dephased \(H\), \(Q\), and any individually supplied block-diagonal events | Relative-sector symmetry forbids changing the sector mass in this selector class. | A relation breaking that symmetry, or a different operation class. |
| Coherent \(H\) and \(Q\) | \(F\ne0\) permits formal covariant mass-changing unitary functions; polar \(F\) can supply a pairing. | A selected strength, direction, implementable operation, and invocation. The exact archived \(L\) is excluded at the two fixtures by their residual mode symmetry. |
| Coherent \(H\) and the individually specified inherited event tuple, with \(\mathcal K=\mathcal H_A\) | The joint generated algebra is full and its pointwise commutant is scalar. | A rule selecting a particular element or physical channel, and a rule invoking it. |
| Complete state plus the supplied archived writer and invocation | The preceding audit establishes the one-use receiving response. | Derivation of that coupling's physical availability, selection, and occurrence. |

The minimal requirement depends on the objective. One scalar contrast does not require full algebra, a permanent archive, invertible \(F\), or recovery of the event history. A nonzero coherent relation is enough for formal possibility within the state-function selector class. Full connection to every active direction instead requires the cyclic condition \(\mathcal K=\mathcal H_A\).

For the coherent fixtures, the fuller inherited event tuple removes the smaller-input symmetry obstruction. Therefore the audit must not conclude that an additional register, reference, or new field is universally required. It identifies an existing retained relation and states precisely which data remove which obstruction.

The remaining gap is dynamical: algebra membership, covariance, and a canonical pairing do not choose the archived contraction, a target block, a coupling strength, or an event's occurrence. Identity and many other mathematical operations satisfy the same broad covariance requirements. Giving a formula is not evidence that the system implements it. The source supplies the conditional writer; the present theorem does not derive its invocation.
