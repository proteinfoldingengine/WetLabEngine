# Dynamic sufficiency of a retained description

## Purpose and status

This note gives the exact criterion behind the one-use consumption experiment. It answers which currently retained distinctions are sufficient for specified future responses. It does not require reconstruction of the original event history, permanent preservation of old records, or a separate physical register.

The argument uses standard finite-dimensional quantum-state and observable algebra. It is an application of operational equivalence and Heisenberg evolution, not a claimed new physical law or a general mathematical novelty. The inherited writer, carrier, sector identification, and invocation remain premises. Native bridge: **NOT_DERIVED**. Physical result: **Not claimed**. scientific_breakthrough=false.

## 1. Presently accessible information

Let the finite-dimensional Hilbert space be

\[
\mathcal H=\mathcal H_R\oplus\mathcal H_A,
\qquad \dim\mathcal H_R=r.
\]

Write a density matrix as

\[
\rho=
\begin{pmatrix}
C&F\\
F^\dagger&D
\end{pmatrix}.
\]

The archived current observable algebra is

\[
\mathcal A=\mathbb C I_R\oplus\mathcal B(\mathcal H_A).
\]

Every Hermitian accessible observable has the form
\(O=\alpha I_R\oplus Y\). Its expectation is

\[
\operatorname{Tr}(O\rho)=\alpha\,\operatorname{Tr}C+
\operatorname{Tr}(YD).
\]

Consequently two states are currently indistinguishable exactly when their record masses and active blocks agree:

\[
\rho\sim_{\mathcal A}\sigma
\quad\Longleftrightarrow\quad
\operatorname{Tr}C_\rho=\operatorname{Tr}C_\sigma,\quad
D_\rho=D_\sigma.
\]

There is no requirement that their full record blocks or cross-sector coherence agree.

### A mathematical representative of the restriction

The Hilbert–Schmidt orthogonal projection onto this algebra is

\[
\boxed{
E_{\mathcal A}(\rho)=
\frac{\operatorname{Tr}C}{r}I_R\oplus D.
}
\]

It discards the cross blocks and replaces the record block by its scalar part. It is trace-preserving and unital, and it preserves every accessible expectation:

\[
\operatorname{Tr}(O E_{\mathcal A}(\rho))
=\operatorname{Tr}(O\rho),\qquad O\in\mathcal A.
\]

These statements follow directly from the block formula. The map is also a completely positive conditional expectation: block pinching is completely positive, and complete depolarization of the record block is completely positive.

**Interpretation boundary:** using \(E_{\mathcal A}\) to represent the information in a restriction does not establish that the physical system applies this erasure. In the numerical audit, applying it is a supplied diagnostic control. Merely observing through \(\mathcal A\) need not alter the full state.

## 2. Exact criterion for one subsequent unitary

Let \(U\) be one fixed unitary on the same carrier. The same \(U\) must be used for every preparation. A well-defined evolution of the reduced description means

\[
\rho\sim_{\mathcal A}\sigma
\quad\Longrightarrow\quad
U\rho U^\dagger\sim_{\mathcal A}U\sigma U^\dagger
\]

for all density matrices.

### Theorem

This reduced evolution exists if and only if

\[
\boxed{U^\dagger\mathcal A U\subseteq\mathcal A.}
\]

For a finite-dimensional algebra and unitary \(U\), conjugation preserves the vector-space dimension. The inclusion is therefore equality.

### Sufficiency

Suppose the inclusion holds. For every accessible observable \(O\in\mathcal A\),

\[
\operatorname{Tr}(O U\rho U^\dagger)
=\operatorname{Tr}(U^\dagger O U\,\rho).
\]

The pulled-back observable \(U^\dagger O U\) belongs to \(\mathcal A\). Thus two states agreeing on all present accessible observables also agree on every future accessible observable. This proves the implication.

### Necessity, including valid density matrices

Suppose the inclusion fails. Since \(\mathcal A\) is closed under adjoints, a Hermitian \(O\in\mathcal A\) can be chosen such that

\[
B=U^\dagger O U\notin\mathcal A.
\]

Let

\[
\Delta=B-E_{\mathcal A}(B).
\]

Then \(\Delta\) is nonzero and Hermitian. Orthogonality gives

\[
\operatorname{Tr}(\Delta A)=0\quad\text{for all }A\in\mathcal A,
\qquad
\operatorname{Tr}\Delta=0,
\]

where the second equality uses \(I\in\mathcal A\).

Let \(d=\dim\mathcal H\), and choose
\(0<\epsilon<1/(d\|\Delta\|_{\mathrm{op}})\).
Then

\[
\rho_\pm=I_d/d\pm\epsilon\Delta
\]

are positive-definite, unit-trace density matrices. They agree on all current accessible observables because their difference is orthogonal to \(\mathcal A\). Nevertheless,

\[
\begin{aligned}
&\operatorname{Tr}(O U\rho_+U^\dagger)
-\operatorname{Tr}(O U\rho_-U^\dagger)\\
&\qquad=2\epsilon\operatorname{Tr}(B\Delta)
=2\epsilon\|\Delta\|_{\mathrm{HS}}^2>0.
\end{aligned}
\]

The middle equality follows from \(B=E_{\mathcal A}(B)+\Delta\) and Hilbert–Schmidt orthogonality. Therefore no map defined only on the present restricted state can reproduce all next restricted states. This proves necessity.

The proof is general. The finite numerical domain checks implementation and witnesses; it is not the basis of the universal claim.

## 3. One response needs a weaker condition

If the only requested next response is the expectation of one specified Hermitian observable \(Q\), present information is sufficient for that response if and only if

\[
\boxed{B=U^\dagger Q U\in\mathcal A.}
\]

The same sufficiency argument and the same positive-state construction prove both directions.

If \(Q\) is an effect, \(0\le Q\le I\), its expectation is an outcome probability, and \(B\) is also an effect. The result then concerns an ordinary distinguishable probability difference.

For this one response, the scalar

\[
b(\rho)=\operatorname{Tr}(B\rho)
\]

is sufficient mathematical data. Retaining its value is not equivalent to retaining the complete matrix or history. If \(B\notin\mathcal A\), at least one distinction beyond the current restricted description is necessary, and adding this one scalar would suffice for this one expectation.

This is a statement about a statistical description. It does not derive a single-shot physical measurement of \(b\), a register storing it, or a method to reconstruct it from the current restriction. When the full state and \(U\) are available, unitary evolution already uses the relevant information; no preliminary measurement or historical decoder is needed.

## 4. Application to the unchanged archived writer

The implemented local_writer_fixed_order operation acts in one fixed record/active ordering. For the original closure contraction \(M_0\), write

\[
T_0=M_0M_0^\dagger,\qquad D_{\mathrm{out}}=\sqrt{I-T_0}.
\]

The record-output block row of the unitary \(L\) is

\[
L_{\mathrm{record}}=[D_{\mathrm{out}},M_0].
\]

Thus the observable predicting the next record weight is

\[
\boxed{
L^\dagger Q_RL=
\begin{pmatrix}
I-T_0&D_{\mathrm{out}}M_0\\
M_0^\dagger D_{\mathrm{out}}&M_0^\dagger M_0
\end{pmatrix}.
}
\]

The cross blocks are nonzero because the original \(M_0\) is an invertible strict contraction. The record diagonal block \(I-T_0\) is also non-scalar in this fixture. Hence the effect is outside
\(\mathbb CI_R\oplus M_A\).

The current restricted state therefore cannot determine the next scalar response under \(L\). The two explicitly constructed handoff states test this fact using states already generated by the existing family of coherent handoff isometries. One common \(L\) and one common scalar reader convert a currently hidden distinction into different future record weights.

The logical meaning is precise: the restricted description is not closed under the specified writer. It does not mean that two physically identical full states can evolve differently.

### Actual erasure control

If the two complete inputs are replaced by their common representative
\(E_{\mathcal A}(\rho_1)=E_{\mathcal A}(\rho_2)\),
all subsequent statistics under the same operation agree. An erased distinction is not recovered by \(L\).

### Coherence control

Erasing only the off-diagonal blocks leaves the distinct full record blocks intact. In the frozen fixture these dephased inputs still produce different next record weights. This separates consumption of internal record structure from consumption of cross-sector coherence.

Both erasure operations are diagnostic interventions. Neither is promoted to an inherited native event law.

## 5. Minimum information is relative to permitted future operations

Information is sufficient for a response when it determines that response's distribution. Different response families can require different retained distinctions.

For repeated uses of one fixed unitary and final observables in \(\mathcal A\), the relevant real operator space is

\[
\mathcal S_\infty=
\operatorname{span}_{\mathbb R}
\{(U^\dagger)^n O U^n:
O\in\mathcal A_{\mathrm{sa}},\,n\ge0\}.
\]

Two input states have identical predictions for every such final measurement exactly when their difference is orthogonal to this space. Its dimension is at most \(d^2\). No claim about its exact dimension for the archived writer is made here.

This expression assumes the fixed unitary is repeatedly invoked. It does not generate an invocation count or physical clock, and it does not include intermediate measurements or adaptive operations. A broader family of allowed channels or instruments requires the corresponding broader family of pulled-back effects.

The conceptual gain is that useful retention can be defined by future response equivalence without demanding full event reconstruction. This is operational quantum theory under specified dynamics. It does not yet derive which dynamics or observable algebra the system itself makes available.

## 6. One use versus a permanent archive

The older handoff reports proved that a fixed writer mixes the old record and that preserving exact old record sectors during additional full-rank writes requires additional capacity. Those conclusions remain valid.

The present task asks a weaker question: can a distinction already carried by the system influence one subsequent response? For that purpose the record may be altered while it is used. Its permanent survival is not a necessary assumption.

The test adds neither a new record sector nor a new reader to the inherited four-dimensional candidate. It does not remove the premise that this candidate already has a four-dimensional carrier and a cross-sector coupling. It also does not establish indefinite recurrence, an exact unitary power dilation of a strict contraction, or a source of new capacity.

## 7. Temporary access and permanent superselection differ

There are two separate models that must not be conflated.

**Temporary access restriction.** The complete state remains on the four-dimensional carrier, while the current readout accesses only \(\mathcal A\). If the supplied writer \(L\) is subsequently applied, it can turn a presently hidden distinction into an accessible one. The matched-state test applies to this model.

**Actual reduction or permanent superselection.** If the full state has been erased to \(E_{\mathcal A}(\rho)\), the distinction is absent. If \(\mathcal A\) instead defines a permanent restriction on all physical operations, an operation taking its observables outside \(\mathcal A\) cannot be admitted without an additional physical justification. The inherited \(L\) cannot simultaneously be treated as an unrestricted internal operation and forbidden by a permanent superselection rule.

The original source leaves the writer's physical origin and the status of algebra descent unresolved. This experiment distinguishes their consequences; it does not resolve that choice by silently adopting the richer model.

## 8. Parsimony ledger

| Check | Established here | Remaining premise or limit |
| --- | --- | --- |
| Necessity | Full historical reconstruction and permanent record preservation are unnecessary for the tested one-use response. | Sufficiency is relative to specified future observables and operations; global minimality of the model is not proved. |
| Emergence | The response is calculated using the unchanged writer and unchanged readout. The dynamic sufficiency criterion follows from the existing linear quantum framework. | Carrier dimension, sector identification, writer origin, and its next invocation are inherited/supplied; they are not derived here. |
| Sufficiency | A retained internal distinction can determine different subsequent scalar responses under a common operation. One appropriate expectation suffices for this one probability. | The current restricted state alone is insufficient for that operation. Autonomous occurrence, destination selection, and receiver delivery remain unproved. |
| Resource discipline | No additional memory register, reader, selector, physical clock, or fundamental field is introduced into the candidate. | Comparison preparations, diagnostic dephasing/erasure, and the test harness are supplied experimental controls. |

## Prior-result relationship

The relevant existing notes at scientific commit
33710b92f7d89e6bdc73c31d49f0fe50c6010c38 are
DEFECT_HANDOFF_MULTIPLICITY_BOUNDARY.md section 8,
EVENT_COMMUTANT_HANDOFF_BOUNDARY.md sections 3–4, and
MOVING_RECORD_RECURRENCE_NO_GO.md.

They already establish record mixing, static commutant collapse when the writer is included, and the finite exact recurrence obstruction. The additional contribution of this test is an explicit matched-current-readout pair followed by one common writer and one common next readout, with controls distinguishing hidden retention from deletion. The underlying channel physics and operator-system criterion are standard; their application sharpens the candidate's information-access account without a new physical postulate.
