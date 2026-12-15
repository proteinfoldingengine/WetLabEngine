# Event-selected multiplicity, writer collapse, and the recurrence-capacity boundary

**Date:** 2026-12-04 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; scientific_breakthrough=false; no SUPPLIED -> DERIVED promotion.

## 1. Question and answer

The preceding defect-handoff result showed that the full-rank closure contraction

\[
M=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix}
\]

has a canonical oriented complement

\[
N=V\sqrt{I-M^\dagger M},
\]

and that a coherent record-plus-successor handoff needs hidden record multiplicity two.

This note asks whether an enlarged primitive event tuple can select that multiplicity intrinsically as a relative commutant, rather than receiving a named copy label, and whether the same generated algebra can also contain the full-rank writer.

The answer is split.

1. Two primitive corank-one events on one four-dimensional space can canonically select the required accessible algebra
   \[
   (\mathbb C I_2)\oplus M_2
   \]
   as their relative commutant. The record sector is the span of their loss directions and the active carrier is their common fixed subspace. No tensor/direct-sum label is required to recover the decomposition.
2. The multiplicity is still latent capacity: the tuple identifies an already-present two-dimensional sector; it does not create dimensions.
3. If the full-rank cross-sector handoff writer is added to the same generated algebra, the relative commutant collapses to scalars. For the exact closure writer the joint algebra is all of \(M_4\).
4. Preserving one written record while performing one more full-rank handoff requires at least six dimensions.
5. Multiple record sectors can also be recovered from an unlabeled event tuple using its noncommutation graph, but symmetric preallocation creates a fresh-sector selector obstruction.

This isolates a capacity/selector/growth trilemma: fixed one-step capacity, preallocated asymmetric/ordered capacity, or endogenous algebra/Hilbert growth.

## 2. Event tuple selects the record/active split

Let \(\mathcal H\cong\mathbb C^4\) and take

\[
P_0=I-|n_0\rangle\langle n_0|,\qquad
P_1=I-|n_1\rangle\langle n_1|
\]

with

\[
n_0=e_0,\qquad n_1=(e_0+e_1)/\sqrt2.
\]

Define only from the event tuple

\[
R=\operatorname{span}(\ker P_0\cup\ker P_1),
\qquad
A=\operatorname{Ran}P_0\cap\operatorname{Ran}P_1.
\]

Then

\[
\dim R=\dim A=2,\qquad \mathcal H=R\oplus A.
\]

The two event restrictions on \(R\) are distinct noncommuting rank-one projections, so they generate \(M_2(R)\). On \(A\), both events are the identity. Hence

\[
\boxed{\mathcal N=C^*(P_0,P_1)\cong M_2(R)\oplus \mathbb C I_A}
\]

with

\[
\boxed{\dim\mathcal N=5}.
\]

Its relative commutant is

\[
\boxed{\mathcal N'\cong \mathbb C I_R\oplus M_2(A)}
\]

with

\[
\boxed{\dim\mathcal N'=5,\qquad \dim Z(\mathcal N')=2}.
\]

Thus the event tuple itself selects exactly the scalar multiplicity-two record sector plus a full active \(M_2\) factor. The split is covariant under common unitary conjugation and does not require a pre-named copy label.

## 3. Full-rank writer collapses the commutant

Let \(U\) be a unitary writer on \(R\oplus A\), and let

\[
B=Q_R U Q_A:A\to R
\]

be its record-from-active block.

### Theorem

If \(B\) is invertible, then

\[
\boxed{C^*(\mathcal N,U)=M_4(\mathbb C)}
\]

and therefore

\[
\boxed{C^*(\mathcal N,U)'=\mathbb C I_4}.
\]

### Proof

Every \(X\in\mathcal N'\) has the form

\[
X=\lambda I_R\oplus Y_A.
\]

If \(XU=UX\), the \(R\leftarrow A\) block gives

\[
\lambda B=BY_A.
\]

Invertibility of \(B\) forces \(Y_A=\lambda I_A\). Thus the joint commutant is scalar. The finite-dimensional bicommutant theorem then gives the full matrix algebra. \(\square\)

For the canonical oriented handoff, the active-input columns are

\[
\begin{pmatrix}M\\N\end{pmatrix}
\]

and

\[
\det M=1/3\ne0.
\]

The exact finite control gives

\[
\boxed{\dim C^*(P_0,P_1,U_{\rm hand})=16}
\]

and

\[
\boxed{\dim C^*(P_0,P_1,U_{\rm hand})'=1}.
\]

So the same static generated algebra cannot both expose the record through a nontrivial relative commutant and contain the full-rank writer. The writer may exist outside that algebra, but then its origin remains an additional dynamical question.

## 4. Second persistent handoff needs six dimensions

Suppose a two-dimensional record sector \(R_0\) has already been written and must remain exact during the next active cycle. Any unitary preserving \(R_0\) also preserves \(R_0^\perp\). A second full-rank handoff needs inside \(R_0^\perp\):

- a fresh two-dimensional record sector \(R_1\);
- a two-dimensional active successor \(A_2\).

Therefore

\[
\boxed{\dim\mathcal H\ge 2+2+2=6}.
\]

The bound is attained on

\[
\mathcal H=R_0\oplus R_1\oplus A
\]

by acting as identity on \(R_0\) and applying the same canonical four-dimensional writer on \(R_1\oplus A\). The frozen control gives zero commutator with the first record projector and zero unitary error at frozen precision.

More generally, preserving \(k\) prior scalar records with hidden multiplicity two while retaining one two-dimensional active carrier requires

\[
\boxed{\dim\mathcal H\ge2(k+1)}.
\]

This is linear persistent predictive-record capacity, distinct from the exponential capacity required for exact orthogonal ancestry labels.

## 5. Multiple record sectors without copy labels

For two record sectors in \(\mathbb C^6\), use four primitive corank-one events: two noncommuting events whose loss directions span \(R_0\), and two whose loss directions span an orthogonal \(R_1\). All four fix the same active plane \(A\).

Construct the noncommutation graph of the unlabeled event tuple: vertices are events, with an edge when their projectors fail to commute. In the frozen control it has components

\[
\boxed{\{0,1\},\qquad \{2,3\}}.
\]

The kernel span of each component recovers a record block, while the common fixed subspace recovers the active plane. Therefore

\[
\boxed{\mathcal N_2\cong M_2\oplus M_2\oplus\mathbb C I_2}
\]

with

\[
\boxed{\dim\mathcal N_2=9},
\]

and

\[
\boxed{\mathcal N_2'\cong\mathbb C I_2\oplus\mathbb C I_2\oplus M_2}
\]

with

\[
\boxed{\dim\mathcal N_2'=6,\qquad \dim Z(\mathcal N_2')=3}.
\]

This removes named copy labels from the mathematical decomposition, but the six-dimensional capacity remains pre-existing.

## 6. Symmetric preallocation creates a selector obstruction

The two-record control has a unitary symmetry \(S\) that exchanges \(R_0\) and \(R_1\), fixes \(A\), and permutes the primitive event tuple as an unlabeled set:

\[
S Q_{R_0}S^\dagger=Q_{R_1},
\qquad
S Q_A S^\dagger=Q_A.
\]

If both record sectors are initially blank and otherwise equivalent, no deterministic covariant rule can choose exactly one as the first fresh record sector. The two candidates form one symmetry orbit.

Therefore:

- symmetric preallocation gives capacity but no unique fresh-sector selector;
- asymmetric preallocation can select, but the asymmetry is itself an ordering/priority/adjacency/state resource that must be derived;
- endogenous creation of the next multiplicity-two sector avoids preallocation but requires genuine algebra/representation growth.

## 7. Current Genesis boundary

The new chain is

\[
\text{primitive event tuple}
\to
\text{intrinsically selected hidden multiplicity}
\to
\text{full-rank handoff writer}
\to
\text{static commutant collapse}.
\]

For recurrence:

\[
\text{persistent old record}
+
\text{next full-rank handoff}
\to
\text{fresh multiplicity-two sector}.
\]

The next irreducible question is:

> What native event law changes the accessible representation so that a new multiplicity-two record sector becomes available exactly when required, while preserving previous records, without a preallocated ordered register or external writer?

What is not derived: creation of the extra dimensions, the full-rank writer from the static event algebra, algebra descent/superselection after the write, a unique selector among symmetric fresh sectors, single-history actuality, spacetime, curvature, gravity, redshift, or cosmology.

Native bridge status remains **NOT_DERIVED**.

## 8. Next tests

Two routes are now sharply separated.

### State-triggered minimal extension

Test whether the current event/state pair can force a unique covariant extension

\[
\mathcal H_k\to\mathcal H_{k+1}
\]

that adds exactly two dimensions, preserves every prior central record, and canonically extends the common-transport writer without a pre-indexed copy list.

### Relational moving-record alternative

Drop permanent fixed record subspaces and ask whether provenance can persist as an invariant of a moving sequence of event algebras while still retaining a receiver-accessible scalar predictive weight. A successful construction could evade the linear \(2(k+1)\) fixed-record bound.

## 9. Verification

Fresh scoped control:

- Python compilation: PASS
- frozen output comparison: PASS
- focused tests: 6 passed
- repository-wide suite: not run in the working container

The controls cover the event-derived four-dimensional split, algebra/commutant/center dimensions, noncommutation-graph recovery, exact writer blocks \(M,N\), collapse to full \(M_4\), the six-dimensional second handoff preserving the first record, and the swap symmetry of equivalent fresh sectors.
