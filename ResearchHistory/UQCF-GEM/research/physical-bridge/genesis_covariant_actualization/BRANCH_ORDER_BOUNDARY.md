# Intrinsic branch ancestry and the single-outcome boundary

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The previous block derived the form of a primitive event branch from CP atomicity, repeatability, sequential primitivity, and covariance. It still left two apparently separate gaps:

1. why one branch actually occurs;
2. how the resulting events acquire a native order without an external clock or scheduler.

This note separates those gaps.

1. **A deterministic affine selector cannot choose nontrivial definite projector outcomes.** Affinity forces it to be constant; covariance then excludes every proper constant projector.
2. **At the maximally mixed Genesis pin, no deterministic covariant selector exists even without affinity.** A selected proper face would have to be fixed by every unitary, which is impossible.
3. **The covariant instrument already fixes the complete probability kernel and conditioned successor state.** What it does not supply is a single sampled history.
4. **Once a history is realized, its provenance order is canonical.** Strict prefix defines an atemporal ancestry order, and noncommuting event products make that order physically consequential.
5. **A hidden random seed and a stochastic actualization rule are two representations of the same additional content.** If the seed is included in the Genesis state, the original pin was incomplete; if it is not, single-outcome realization remains a new postulate.

Thus the scheduler/order gap is reduced: no numerical time or external sorting rule is required after a trajectory exists. The remaining irreducible issue is **single-outcome realization and recurrence**.

## 2. No affine definite-outcome selector

Let `D_d` be the convex set of density operators on `C^d`, and let `P_r` be the rank-`r` orthogonal projectors, with `0<r<d`.

Suppose

\[
S:\mathsf D_d\to\mathsf P_r
\]

is affine:

\[
S((1-t)\rho_0+t\rho_1)
=(1-t)S(\rho_0)+tS(\rho_1),
\qquad 0\le t\le1.
\]

### Theorem 2.1 -- affine selector no-go

Every affine projector-valued selector `S` is constant.

### Proof

Let

\[
P=S(\rho_0),\qquad Q=S(\rho_1),
\]

and for `0<t<1` define

\[
R_t=(1-t)P+tQ.
\]

Because the output of `S` is a projector, `R_t^2=R_t`. But

\[
R_t-R_t^2
=t(1-t)(P-Q)^2.
\]

The right-hand side is positive semidefinite. It vanishes only when `P=Q`. Since `rho_0,rho_1` were arbitrary, `S` is constant. `□`

### Corollary 2.2 -- covariance removes the constant solution

If `S` is also unitarily covariant,

\[
S(U\rho U^\dagger)=US(\rho)U^\dagger,
\]

then its constant value `P` must obey

\[
UPU^\dagger=P
\quad\text{for every }U.
\]

Hence `P` is scalar. The only scalar orthogonal projectors are `0` and `I`, neither a proper event. Therefore

\[
\boxed{
\text{no nontrivial deterministic affine covariant actualizer exists.}
}
\]

This is stronger than saying a particular measurement model fails. It excludes every definite-outcome selector that remains inside convex-linear quantum state dynamics.

## 3. Symmetric-pin no-selector theorem

The maximally mixed Genesis state is

\[
\tau=I/d.
\]

Let `S` be any deterministic covariant rule assigning a proper projector, without assuming affinity or continuity. Because

\[
U\tau U^\dagger=\tau
\]

for all unitaries,

\[
S(\tau)=US(\tau)U^\dagger
\]

for all `U`. Again the only such projectors are `0` and `I`.

Therefore

\[
\boxed{
\text{one maximally symmetric quantum pin cannot deterministically select one proper face.}
}
\]

A deterministic escape requires an additional asymmetry not contained in `tau`: a hidden microstate, reference object, basis, boundary condition, or explicit covariance violation.

The exact qubit control chooses

\[
P=|0\rangle\langle0|
\]

and the swap unitary `X`. The input `I/2` is unchanged, while

\[
XPX=P^\perp,
\]

with Frobenius separation `sqrt(2)`. A covariant deterministic selector cannot choose either outcome.

## 4. The covariant primitive-event kernel

The earlier atomic-actualization block derived the corank-one instrument density

\[
\mathcal G_P(\rho)
=\frac d{d-1}P\rho P,
\qquad
P\in\operatorname{Gr}(d-1,d),
\]

with invariant Grassmannian measure `mu`. This fixes the transition kernel

\[
\boxed{
K(\rho,dP)
=\frac d{d-1}\operatorname{Tr}(P\rho)\,\mu(dP)
}
\]

and the conditioned successor

\[
\boxed{
T_P(\rho)
=\frac{P\rho P}{\operatorname{Tr}(P\rho)}.
}
\]

For the symmetric pin `I/d`, the outcome density is uniform. The kernel is fully covariant:

\[
K(U\rho U^\dagger,d(UPU^\dagger))=K(\rho,dP),
\]

\[
T_{UPU^\dagger}(U\rho U^\dagger)
=UT_P(\rho)U^\dagger.
\]

Repeated composition of `K` and `T` defines a probability measure on finite or infinite event words. The same law applies after every branch because every conditioned output remains a density operator on the same algebra.

This supplies:

- the possible next events;
- their probabilities;
- the conditioned successor states;
- and the law for extending every history.

It does **not** identify one word as the realized word. A probability measure on histories is not itself one history.

## 5. Single-outcome realization is extra content

Let the path measure determined by the instrument be `P_path`. A single realized trajectory is a sample point

\[
\omega=(P_1,P_2,\ldots)
\]

from that measure.

The previous theorems show that the sample cannot be replaced by a deterministic covariant function of the maximally symmetric density state.

One can introduce a hidden seed `lambda` and write

\[
P_1=f(\tau,\lambda).
\]

But this does not remove the extra content:

- if `lambda` is part of the complete Genesis state, then `tau` was not the complete pin;
- if `lambda` is not part of the pin, it is an additional variable;
- averaging over an invariant distribution of `lambda` is exactly a stochastic kernel representation.

Thus a hidden deterministic seed and intrinsic stochastic actualization are mathematically alternative representations of the same missing ingredient.

The remaining choice is conceptual and physical:

1. **single-history ontology:** add an intrinsic stochastic realization law;
2. **all-history ontology:** retain all branches, making actuality and geometry branch-relative rather than globally unique;
3. **hidden-asymmetry ontology:** enlarge the Genesis state by a nontrivial variable that selects the branch.

The current UQCF-GEM axioms do not choose among these options.

## 6. Realized ancestry generates an atemporal order

Let a finite realized history be

\[
h=(P_1,\ldots,P_n).
\]

Define its strict-prefix relation:

\[
g\prec h
\quad\Longleftrightarrow\quad
\text{`g` is a proper prefix of `h`}.
\]

This relation is irreflexive and transitive. On the set of all possible histories it gives a rooted branching partial order. Along one realized trajectory it becomes a total ancestry order.

No real-valued parameter `t`, clock tick, priority queue, or external scheduler is needed to define this order. The relation means only:

\[
\boxed{
\text{the later record was generated by extending the earlier event word.}
}
\]

The cumulative branch amplitude is

\[
M_h=P_nP_{n-1}\cdots P_1,
\]

and the conditioned state is

\[
\rho_h
=\frac{M_h\rho_0M_h^\dagger}
{\operatorname{Tr}(M_h\rho_0M_h^\dagger)}.
\]

Thus a realized branch automatically carries its own provenance order through composition ancestry.

## 7. Noncommutativity makes ancestry observable

If all event projectors commute, then the cumulative amplitude depends only on the set/multiplicity of records, not their order:

\[
P_n\cdots P_1
=P_{\pi(n)}\cdots P_{\pi(1)}.
\]

The ancestry order then has no operator-level consequence.

For noncommuting records, different words generally produce different amplitudes and conditioned states. In the exact qutrit-plane control from the preceding work, starting from the internally derived carrier:

\[
P_1\to P_2\to P_0
\]

has survival probability

\[
\boxed{5/9},
\]

while

\[
P_2\to P_1\to P_0
\]

has probability

\[
\boxed{4/9}.
\]

The final states have trace distance

\[
\boxed{1/\sqrt5}.
\]

The cumulative-amplitude Frobenius separation for the two orders is

\[
\boxed{1/\sqrt3}.
\]

A commuting control gives exactly zero amplitude separation.

Therefore

\[
\boxed{
\text{actualization supplies ancestry; noncommutativity turns ancestry into physical provenance.}
}
\]

This reduces the earlier order problem. Once a trajectory exists, its order need not be separately assigned. What remains ungenerated is the trajectory itself and the recurrence of realized events.

## 8. Closed-process boundary

Ordinary instruments and quantum trajectories already separate:

- an a priori ensemble law;
- an outcome record;
- and an a posteriori conditioned state.

The present result identifies the Genesis-specific boundary:

\[
\boxed{
\begin{array}{c}
\text{covariant instrument}\\
\Rightarrow\\
\text{law on possible histories},\\[1mm]
\text{one realized sample}\\
\Rightarrow\\
\text{actual event ancestry},\\[1mm]
\text{noncommuting branch composition}\\
\Rightarrow\\
\text{observable provenance order}.
\end{array}
}
\]

Linear quantum mechanics and the instrument law determine the first line. They do not select the sample in the second line. Once the second line is supplied, the third follows without an external clock.

Spontaneous-collapse and Bell-type models address analogous definite-history questions by adding intrinsically stochastic laws or additional ontic variables. That comparison does not derive such a law for UQCF-GEM; it shows that explicit single-history theories add precisely the kind of content isolated here.

## 9. Compressed boundary theorem

Under the current Genesis package:

1. the primitive-event instrument is fixed;
2. its Markov kernel is fixed;
3. deterministic covariant actualization from the symmetric pin is impossible;
4. a realized event word canonically generates prefix order;
5. noncommutativity makes that order measurable.

Hence:

\[
\boxed{
\text{native provenance order is conditional on actualization, not an independent clock postulate.}
}
\]

The irreducible remaining candidate is:

> **Intrinsic Single-Outcome Realization:** from the covariant event kernel, exactly one successor branch becomes actual, and the same law recursively applies to its conditioned state.

This is not yet derived. Mathematically it is a stochastic realization rule. Calling it intrinsic means that no external observer, apparatus, classical randomizer, address, or clock supplies the outcome.

## 10. What remains open

The work still does not derive:

- why one history is actual rather than all histories;
- whether the realization law is genuinely stochastic or hides a deeper variable;
- why the event kernel recursively executes rather than merely describing possible successors;
- whether branch-relative actuality is sufficient for emergent geometry;
- how the event ancestry becomes macroscopic causal order;
- or how the projective event geometry becomes spacetime, curvature, gravity, redshift, or cosmology.

The next decisive question is:

> Can single-outcome realization be derived from a consistency condition on a closed quantum process, or is intrinsic stochastic actualization the irreducible Genesis postulate?

## 11. Reproduce

```bash
python -m py_compile branch_order.py verify_branch_order.py test_branch_order.py
python -B verify_branch_order.py | cmp - branch_order_expected.json
pytest -q test_branch_order.py
```

The frozen controls cover the affine selector obstruction, symmetric-pin covariance obstruction, canonical prefix order, commuting-order blindness, noncommuting amplitude separation, and the exact qutrit forward/reverse branch probabilities.

## References

- A. Barchielli and V. P. Belavkin, “Measurements continuous in time and a posteriori states in quantum mechanics,” arXiv:quant-ph/0512189.
- C. Pellegrini, “Markov chains approximation of jump-diffusion quantum trajectories,” arXiv:1004.3359.
- L. Masanes, T. D. Galley, and M. P. Müller, “The measurement postulates of quantum mechanics are operationally redundant,” *Nature Communications* **10**, 1361 (2019).
- R. Tumulka, “A relativistic version of the Ghirardi-Rimini-Weber model,” arXiv:quant-ph/0406094.
- D. Dürr, S. Goldstein, R. Tumulka, and N. Zanghì, “Bell-Type Quantum Field Theories,” arXiv:quant-ph/0407116.
