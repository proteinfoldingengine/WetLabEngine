# Exact record descent and the centrality/holonomy tradeoff

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The previous block showed that a fixed factor `M_d(C)` cannot acquire a nontrivial algebraic center through state evolution alone. A realized projector can distinguish a block algebra, but exact descent of the physically accessible observables remained an open postulate.

This note asks:

> Does exact, stable record accessibility force operational algebra descent; and can such descent coexist with the noncommuting event provenance needed for internally visible holonomy?

The answer is split.

1. **For one record, yes under explicit completeness conditions.** If `P` is an exact central record and every within-sector observable remains available, the future accessible algebra is uniquely
   \[
   P M_d P\oplus(I-P)M_d(I-P).
   \]
   The unique unital completely positive retraction fixing that algebra is the pinching map.
2. **Dynamical preservation alone is not enough.** Merely preserving `P` does not remove cross-block observables and therefore does not make the record classical.
3. **Persistent exact central records commute.** If earlier records remain central while later event projectors are admitted, the record family is commuting and its products are order-blind.
4. **Immediate centralization blocks the prior qutrit holonomy tuple.** After descent on the first rank-two qutrit record, the next two noncommuting projectors are no longer accessible sharp events; pinching turns them into nonprojective effects.
5. Therefore exact classicalization cannot occur after every primitive event if geometry is to arise from noncommuting provenance in the same active factor. Centralization must be delayed, externalized into a growing history center, or replaced temporarily by noncentral quantum memory.

This identifies a **record/geometry tradeoff** rather than deriving the complete Genesis bridge.

## 2. Exact classical record and branch completeness

Let

\[
\mathcal A=M_d(\mathbb C)
\]

and let `P` be a nontrivial orthogonal projector, with

\[
Q=I-P.
\]

Let `N` be the algebra of future physically accessible observables after the event.

We separate two requirements.

### Exact central record

The record is exactly classical relative to future accessibility when

\[
\boxed{P\in Z(\mathcal N).}
\]

Then every future accessible observable commutes with the record.

### Branch completeness

No quantum observable internal to either record sector is discarded:

\[
\boxed{
P M_dP\subseteq\mathcal N,
\qquad
Q M_dQ\subseteq\mathcal N.
}
\]

This means that the record removes coherence *between* sectors but preserves full future quantum dynamics *within* each sector.

These conditions are stronger than nondemolition preservation of `P` by one channel. They characterize an exact accessible record with complete branch-local quantum fibers.

## 3. Operational descent theorem

### Theorem 3.1 -- unique branch-complete record algebra

If `N` is a unital `*`-subalgebra of `M_d`, `P` is central in `N`, and both full corner algebras are contained in `N`, then

\[
\boxed{
\mathcal N
=P M_dP\oplus Q M_dQ
=\{X\in M_d:[X,P]=0\}.
}
\]

### Proof

For any `X in N`, centrality gives

\[
PX=XP.
\]

Multiplying by `P` and `Q` shows

\[
PXQ=0,
\qquad
QXP=0.
\]

Hence every `X in N` is block diagonal and

\[
\mathcal N\subseteq P M_dP\oplus Q M_dQ.
\]

Branch completeness gives the reverse inclusion. `□`

### Dimension

If `rank P=r`, then

\[
\boxed{
\dim_{\mathbb C}\mathcal N=r^2+(d-r)^2.
}
\]

For a qutrit rank-two record,

\[
\dim\mathcal N=2^2+1^2=5.
\]

The theorem shows that once exact centrality and complete within-sector accessibility are declared, the block algebra is not a discretionary choice.

## 4. Unique completely positive descent map

Define the pinching map

\[
\boxed{
\Delta_P(X)=PXP+QXQ.
}
\]

It is unital, completely positive, trace preserving, and idempotent, with range equal to the block algebra in Theorem 3.1.

### Theorem 4.1 -- unique CP retraction

Let

\[
E:M_d\to\mathcal N_P
\]

be unital and completely positive, with

\[
E^2=E,
\qquad
E(N)=N\quad\text{for every }N\in\mathcal N_P.
\]

Then

\[
\boxed{E=\Delta_P.}
\]

### Proof

Every element of the range algebra is fixed by `E`. For `N in N_P`, equality holds in the Schwarz inequalities

\[
E(N^\dagger N)=E(N)^\dagger E(N),
\qquad
E(NN^\dagger)=E(N)E(N)^\dagger.
\]

Thus `N_P` lies in the multiplicative domain of `E`, so

\[
E(N_1XN_2)=N_1E(X)N_2.
\]

In particular,

\[
E(PXQ)=PE(X)Q=0,
\]

because `E(X)` is block diagonal. Similarly `E(QXP)=0`. The diagonal blocks are fixed, so

\[
E(X)=PXP+QXQ.
\]

`□`

Therefore:

\[
\boxed{
\text{exact central record}
+
\text{complete branch dynamics}
+
\text{nondisturbing CP retraction}
\Longrightarrow
\text{pinching descent}.
}
\]

The physical question is not which retraction to use. It is why the accessible algebra is required to descend at all.

## 5. Exact nondisturbing readability implies block-diagonal state access

The Schrödinger-picture pinching is the same formula,

\[
\Delta_P(\rho)=P\rho P+Q\rho Q.
\]

If reading the record is required to leave every future accessible state unchanged,

\[
\Delta_P(\rho)=\rho,
\]

then

\[
P\rho Q=Q\rho P=0,
\]

so every accessible state commutes with `P`.

If the accessible state space contains all density operators supported in each sector and their mixtures, its linear span is exactly the block algebra predual. Thus exact nondisturbing readability and branch completeness are dual versions of the same operational descent.

This is stronger than merely requiring a future channel to preserve the expectation of `P`.

## 6. Preservation is not centrality

A future unitary can satisfy

\[
UPU^\dagger=P
\]

while cross-block observables remain physically available.

For example, with

\[
P=\operatorname{diag}(1,1,0),
\qquad
X=|0\rangle\langle2|,
\]

one has

\[
[P,X]=X\ne0.
\]

A block-diagonal unitary preserves `P`, but does not remove `X` from `M_3`.

Therefore

\[
\boxed{
\text{repeatability or nondemolition preservation}
\not\Rightarrow
\text{operational algebra descent}.
}
\]

The descent theorem requires exact central accessibility, not merely dynamical conservation of the record projector.

## 7. Persistent-center theorem

Consider a sequence of future accessible algebras

\[
\mathcal N_0\supseteq\mathcal N_1\supseteq\cdots
\]

and event records `P_1,P_2,...`. Suppose every earlier exact record remains central in every later algebra:

\[
P_j\in Z(\mathcal N_t)
\qquad(j\le t),
\]

and each later event projector belongs to the algebra in which it occurs.

### Theorem 7.1 -- persistent exact records commute

For every `i,j`,

\[
\boxed{[P_i,P_j]=0.}
\]

### Proof

Assume `i<j`. Both `P_i` and `P_j` belong to `N_j`, and `P_i` is central there. Hence `P_iP_j=P_jP_i`. `□`

### Consequence for event words

For commuting projectors,

\[
P_n\cdots P_1
=P_{\pi(n)}\cdots P_{\pi(1)}
\]

for every permutation `pi`. If the persistent records are nested, the product is simply the smallest retained projector.

Hence exact central ancestry inside a fixed descending algebra is order-blind:

\[
\boxed{
\text{persistent exact central records}
\Longrightarrow
\text{no noncommuting provenance among those records}.
}
\]

Since the prior event-geometry construction obtains orientation and holonomy from noncommuting record order, the same records cannot simultaneously be persistent central labels in one fixed accessible algebra.

## 8. Exact qutrit obstruction

Use the rank-two projectors from the internally visible holonomy construction:

\[
P_0=I-|e_0\rangle\langle e_0|,
\]

\[
P_1=I-|n_1\rangle\langle n_1|,
\qquad
n_1=\frac{e_0+e_1}{\sqrt2},
\]

\[
P_2=I-|n_2\rangle\langle n_2|,
\qquad
n_2=\frac{e_0+e_1+e_2}{\sqrt3}.
\]

Their pairwise commutator norms are

\[
\boxed{
\|[P_0,P_1]\|_2=\frac1{\sqrt2},
}
\]

\[
\boxed{
\|[P_0,P_2]\|_2
=\|[P_1,P_2]\|_2
=\frac23.
}
\]

Therefore `P_1` and `P_2` do not belong to the exact descended algebra

\[
\mathcal N_{P_0}=\{P_0\}'.
\]

### Pinched images are no longer sharp events

Pinching `P_1` through the first record gives

\[
\Delta_{P_0}(P_1)
=\operatorname{diag}\left(\frac12,\frac12,1\right),
\]

with spectrum

\[
\boxed{\left\{\frac12,\frac12,1\right\}}
\]

and projector defect

\[
\boxed{
\|\Delta_{P_0}(P_1)^2-\Delta_{P_0}(P_1)\|_2
=\frac{\sqrt2}{4}.
}
\]

Similarly,

\[
\operatorname{spec}\Delta_{P_0}(P_2)
=\left\{\frac13,\frac23,1\right\},
\]

and

\[
\boxed{
\|\Delta_{P_0}(P_2)^2-\Delta_{P_0}(P_2)\|_2
=\frac{2\sqrt2}{9}.
}
\]

Thus exact descent immediately after `P_0` does not merely hide the later events. It turns the next two sharp projectors into unsharp block effects.

The original primitive Grassmannian event law and the noncommuting qutrit holonomy tuple cannot both survive immediate branch centralization in the same factor.

## 9. Record/geometry tradeoff theorem

The preceding results combine into the following boundary.

### Theorem 9.1 -- exact record/holonomy incompatibility

Inside one fixed finite factor, assume:

1. every realized event is immediately converted into an exact persistent central record;
2. complete future quantum observables remain available within each central sector;
3. later event effects belong to the descended accessible algebra.

Then all persistent event records commute, their cumulative products are order-insensitive, and the event sequence cannot generate holonomy from their noncommuting provenance.

Conversely, a geometry-generating noncommuting record tuple cannot be immediately centralized while preserving its original sharp event law inside the same factor.

### Interpretation

The mathematical alternatives are:

1. **Delayed descent:** retain the first events as noncentral quantum records until an oriented closure forms, then centralize a completed history or holonomy class.
2. **Externalized archive:** copy the history label into a separate direct-sum center while keeping a full active quantum fiber for later noncommuting events.
3. **Quantum provenance:** retain earlier events as noncentral, nonbroadcastable memory rather than exact classical records.
4. **Approximate records:** allow finite dephasing or coarse graining rather than exact centrality.
5. **Capacity descent:** accept progressively smaller active fibers, sacrificing indefinite recurrence of the same event law.

Each option has a distinct physical cost. None is yet derived from the inherited UQCF-GEM axioms.

## 10. Revised Genesis boundary

The chain is now:

\[
\boxed{
\begin{array}{c}
\text{one realized projector}\
+\text{exact central readability}\
+\text{complete branch dynamics}\\
\Downarrow\\
\text{unique block algebra and pinching descent},\\[2mm]
\text{persistent descent after every event}\\
\Downarrow\\
\text{commuting, order-blind classical ancestry},\\[2mm]
\text{noncommuting event geometry}\\
\Downarrow\\
\text{centralization must be delayed or externalized}.
\end{array}
}
\]

The remaining question is no longer simply whether a record center can appear. It is:

> **What intrinsic closure condition determines when quantum provenance has completed enough relational structure to undergo exact algebra descent without erasing the holonomy that generated the geometry?**

A natural bounded candidate is triadic closure, because it is the first orientation-bearing event cell. But no law has yet been derived that makes a completed triad trigger descent or chooses the resulting central history label.

## 11. Reproduce

```bash
python -m py_compile \
  record_tradeoff.py \
  verify_record_tradeoff.py \
  test_record_tradeoff.py

python -B verify_record_tradeoff.py \
  | cmp - record_tradeoff_expected.json

pytest -q test_record_tradeoff.py
```

The frozen controls cover the qutrit commutator norms, sharpness loss under pinching, unique block-algebra dimensions, exact history-capacity bounds, order blindness of nested persistent records, and incompatibility of the prior holonomy tuple with immediate exact descent.
