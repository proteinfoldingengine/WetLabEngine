# Finite moving-record recurrence no-go

**Date:** 2026-12-04 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result not claimed; scientific_breakthrough=false.

## 1. Question

The event-commutant handoff result leaves one possible escape from linear growth of fixed record sectors:

> Can a finite closed system reuse a moving/relational record, rather than adding a fresh orthogonal multiplicity-two sector after every handoff?

For the exact closure contraction, a fixed finite closed unitary cannot do this indefinitely if its active compression must reproduce the same strict contraction exactly.

## 2. Theorem — a stable strict contraction has no finite exact unitary power dilation

Let H be a nonzero finite-dimensional Hilbert space, K a finite-dimensional Hilbert space, J:H->K an isometry, and U a unitary on K.

Suppose a contraction M on H obeys

\[
J^\dagger U^n J=M^n
\qquad\text{for every }n\ge0.
\]

If

\[
M^n\to0
\]

in operator norm, no such finite-dimensional U exists.

### Proof

Choose nonzero \(x\in H\) and define

\[
a_n=\langle Jx,U^nJx\rangle.
\]

Because U is finite-dimensional and unitary, it has finitely many eigenvalues \(\lambda_j\) on the unit circle. Hence

\[
a_n=\sum_{j=1}^r c_j\lambda_j^n
\]

for fixed coefficients \(c_j\ge0\) after combining equal eigenvalues.

The assumed compression identity gives

\[
a_n=\langle x,M^n x\rangle\to0.
\]

For each distinct \(\lambda_k\),

\[
\frac1N\sum_{n=0}^{N-1}a_n\overline{\lambda_k}^n
\to c_k,
\]

because every cross term has zero Cesaro mean. But \(a_n\to0\), so the same Cesaro average tends to zero. Therefore every \(c_k=0\).

Thus \(a_0=0\). On the other hand,

\[
a_0=\|Jx\|^2=\|x\|^2>0,
\]

a contradiction. \(\square\)

## 3. Application to the Genesis closure

The active closure amplitude is

\[
M=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix}.
\]

Its eigenvalues are

\[
1/2,\qquad2/3,
\]

so

\[
\rho(M)=2/3<1
\]

and therefore

\[
M^n\to0.
\]

Hence:

\[
\boxed{
\text{no fixed finite-dimensional closed unitary can satisfy }
J^\dagger U^nJ=M^n
\text{ for all }n\ge0.
}
\]

This explains the earlier finite cyclic Schaeffer control: it can reproduce a finite horizon exactly, but wraparound must eventually contaminate the active compression. The observed finite-horizon failure is not merely a bad choice of cyclic closure; indefinite exact recurrence requires more than a fixed finite closed carrier.

## 4. Consequence for a moving-record proposal

A moving relational record could still avoid fixed orthogonal record accumulation only by relaxing at least one assumption:

1. **unbounded/infinite capacity:** use an infinite unitary dilation or grow the representation;
2. **open/reduced dynamics:** discard complementary information into inaccessible degrees of freedom;
3. **changing unitary:** use a different closed operation at different ancestry steps;
4. **changing compression/algebra:** move what counts as the active/record observable sector;
5. **approximation/finite horizon:** reproduce the contraction only up to controlled error or depth.

The last two are not automatically failures, but they return the Genesis question in a sharper form: what native state/event relation determines the next unitary or next accessible algebra without importing an external step counter, scheduler, or ordered shift register?

## 5. Combined recurrence boundary

Together with the event-commutant result:

\[
\text{fixed exact record sectors}
\Rightarrow
\dim H\ge2(k+1)
\]

for \(k\) persistent multiplicity-two records, while

\[
\text{fixed finite moving closed carrier}
\not\Rightarrow
\text{indefinite exact strict-contraction recurrence}.
\]

Therefore exact indefinite recurrence has only three broad mathematical routes left:

\[
\boxed{
\text{unbounded/growing capacity}
\quad\text{or}\quad
\text{open reduction}
\quad\text{or}\quad
\text{state-generated change of dynamics/algebra}.
}
\]

This does not derive which route is physical. It narrows the next first-principles target.

## 6. Next target

Test whether the event/state pair can generate a **moving algebra orbit** without an externally supplied chronology:

\[
\mathcal A_0\to\mathcal A_1\to\mathcal A_2\to\cdots
\]

such that:

- the predictive scalar remains receiver-accessible;
- the active contraction is exact at each step;
- previous provenance is retained relationally rather than in fixed orthogonal sectors;
- the successor algebra is determined covariantly from the current state/event data;
- no step index, preordered tail, dispatcher, or external clock is supplied.

A symmetry no-go for such a successor-algebra map would isolate endogenous representation growth or open reduction as the next irreducible postulate.
