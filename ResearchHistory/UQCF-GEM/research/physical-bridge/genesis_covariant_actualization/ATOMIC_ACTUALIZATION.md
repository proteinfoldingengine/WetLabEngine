# Atomic repeatability, singular support loss, and the unique covariant primitive-event law

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The previous result reduced the Genesis event package to exact support loss, indecomposable face descent, retained-state nondisturbance, and the shortest internally oriented closure. The largest remaining premise was **sharp actualization itself**.

This note asks:

> Can sharp support-loss actualization and the covariant Grassmannian event law be derived from operational properties of an actual event, rather than inserted as an independent projection postulate?

The answer is conditionally positive.

1. A completely positive branch that is **atomic** in the CP cone has one Kraus amplitude.
2. If that branch is **repeatable as an actual fact**, meaning immediate repetition changes neither its unnormalized state nor its probability, then trace-nonincreasing contractivity forces the amplitude to be an orthogonal projector.
3. If the support loss is also **sequentially primitive**, the projector is corank one.
4. Full unitary covariance then fixes the unique Haar law on corank-one faces and fixes its normalization.
5. Bounded deterministic Lindblad evolution cannot take a faithful state to the boundary in finite parameter. Exact pruning must therefore occur through a selected singular branch, an asymptotic limit, or a non-bounded/discontinuous mechanism.
6. A transverse first singularity of a branch amplitude is automatically corank one.

Thus the projection form, event rank, and covariant instrument law can all follow from a compact **primitive actuality package**. The remaining irreducible content is that one singular branch actually occurs and that its provenance order becomes native.

## 2. Atomic CP branches

Let `CP_d` be the cone of completely positive maps on `M_d(C)`. Under the Choi isomorphism,

\[
\mathcal E\longmapsto J(\mathcal E),
\]

this cone is isomorphic to the positive-semidefinite matrix cone. The extreme rays of a positive-semidefinite cone are exactly its rank-one rays.

### Theorem 2.1 -- CP atomicity

A nonzero CP map lies on an extreme ray of the CP cone if and only if its Choi matrix has rank one. Equivalently,

\[
\boxed{
\mathcal E(\rho)=K\rho K^\dagger
}
\]

for one Kraus amplitude `K`, unique up to a scalar phase.

Interpretation: an atomic branch is not an unresolved classical mixture or sum of distinct CP subbranches. This is additive indecomposability, distinct from sequential indecomposability of its support loss.

## 3. Repeatability forces a projector

Assume the atomic branch is trace-nonincreasing,

\[
K^\dagger K\le I,
\]

and is stable under immediate repetition,

\[
\boxed{
\mathcal E\circ\mathcal E=\mathcal E.
}
\]

This is an unnormalized form of repeatability: after the event occurs, applying the same event branch again changes neither the branch state nor its accumulated probability.

### Theorem 3.1 -- atomic repeatability theorem

Under these conditions there is an orthogonal projector `P` such that

\[
\boxed{
\mathcal E(\rho)=P\rho P.
}
\]

### Proof

Atomicity gives

\[
\mathcal E(\rho)=K\rho K^\dagger.
\]

Idempotence gives equality of the two rank-one Choi matrices for `K^2` and `K`, so

\[
K^2=e^{i\phi}K
\]

for some phase. Define

\[
P=e^{-i\phi}K.
\]

Then

\[
P^2=P.
\]

Trace-nonincreasingness gives

\[
\|P\|=\|K\|\le1.
\]

Every contractive idempotent on a Hilbert space is an orthogonal projector. To see this, let `x` lie in its range and `y` in its kernel. Contractivity applied to `x+t y` gives

\[
\|x\|=\|P(x+t y)\|\le\|x+t y\|
\]

for every complex `t`, forcing `x` and `y` to be orthogonal. Hence the range and kernel are orthogonal and `P=P^\dagger`. The scalar phase cancels from the CP map, so

\[
\mathcal E(\rho)=P\rho P.
\]

`□`

### Control: why contractivity matters

The nonorthogonal idempotent

\[
Q=
\begin{pmatrix}
1&1\\
0&0
\end{pmatrix}
\]

satisfies `Q^2=Q`, but

\[
\|Q\|=\sqrt2,
\]

and the largest eigenvalue of `Q^\dagger Q` is `2`. It therefore cannot be a trace-nonincreasing quantum branch.

### Consequence

Inside the atomic-repeatable class, exact sharp support loss is not another postulate:

\[
\boxed{
\text{CP-atomicity}
+
\text{repeatable actuality}
+
\text{trace-nonincreasingness}
\Longrightarrow
\text{projector branch}.
}
\]

This result is consistent with the standard relationship between repeatability, minimal disturbance, and projective state update, but the theorem here uses the stronger atomic-branch condition and proves the projection form directly.

## 4. Sequential primitivity fixes corank one

The projector rank is not fixed by atomicity: every map `rho -> P rho P` has one Kraus amplitude regardless of `rank P`.

Add the earlier sequential condition that the first exact support loss cannot factor through a strict intermediate face. If

\[
P<Q<I,
\]

then

\[
P(Q\rho Q)P=P\rho P,
\]

so the event is sequentially composite.

Therefore sequential primitivity is equivalent to `P` being a maximal proper projector:

\[
\boxed{
\operatorname{rank}P=d-1.
}
\]

The two notions of primitiveness now have separate jobs:

- **CP atomicity:** no unresolved additive subbranches;
- **face primitivity:** no hidden intermediate support-loss event.

Together with repeatability they imply one atomic, stable, corank-one event.

## 5. Covariance fixes the event instrument

Let the outcomes be all corank-one projectors. They form one transitive unitary orbit,

\[
\operatorname{Gr}(d-1,d),
\]

with one normalized invariant measure `mu`.

Covariance forces every outcome branch density to have the same scalar weight:

\[
\mathcal G_P(\rho)=c\,P\rho P.
\]

Trace preservation after integrating over all outcomes requires

\[
I
=
\int \mathcal G_P^*(I)\,d\mu(P)
=
c\int P\,d\mu(P).
\]

By unitary invariance,

\[
\int P\,d\mu(P)=\frac{d-1}{d}I.
\]

Hence

\[
\boxed{
c=\frac d{d-1}
}
\]

and the unique covariant primitive-event instrument density is

\[
\boxed{
\mathcal G_P(\rho)
=
\frac d{d-1}P\rho P,
\qquad
P\in\operatorname{Gr}(d-1,d).
}
\]

The outcome density for a general state is therefore

\[
\boxed{
p(P\mid\rho)
=
\frac d{d-1}\operatorname{Tr}(P\rho).
}
\]

For the maximally mixed Genesis pin `I/d`, the density is uniform:

\[
p(P\mid I/d)=1.
\]

Thus, once atomicity, repeatability, sequential primitivity, and covariance are accepted, neither the projector form, its rank, the Haar orbit law, nor its normalization remains free.

For `d=3`, the normalization is `3/2`, and the average channel is

\[
\boxed{
\Phi_2(\rho)
=
\frac58\rho+\frac18\operatorname{Tr}(\rho)I.
}
\]

## 6. Smooth deterministic evolution cannot create exact pruning in finite parameter

Write a bounded time-dependent GKSL equation as

\[
\dot\rho
=
G_t\rho+\rho G_t^\dagger
+
\sum_j L_{j,t}\rho L_{j,t}^\dagger,
\]

where

\[
G_t
=
-iH_t-\frac12\sum_jL_{j,t}^\dagger L_{j,t}.
\]

Let `V(t,s)` solve

\[
\partial_tV(t,s)=G_tV(t,s),
\qquad
V(s,s)=I.
\]

For finite parameter and bounded coefficients, `V(t,s)` is invertible. The quantum-jump/Dyson expansion of the deterministic state contains the zero-jump term

\[
V(t,0)\rho_0V(t,0)^\dagger,
\]

plus positive-semidefinite terms from one or more jumps.

If the initial state is faithful,

\[
\rho_0>0,
\]

then the zero-jump term is positive definite, so

\[
\boxed{
\rho_t>0
\quad\text{for every finite }t.
}
\]

### Consequence

A bounded deterministic CP-divisible evolution cannot move a faithful Genesis state onto a proper support face at finite parameter.

Exact support loss requires at least one of:

- selection of a singular conditional branch;
- an infinite/asymptotic limit;
- an unbounded generator;
- or a discontinuous/non-CP-divisible law.

An explicit amplitude-damping control remains full rank at every finite time and reaches the boundary only asymptotically.

This does not derive branch actualization. It shows why exact pruning cannot be hidden inside ordinary smooth ensemble evolution.

## 7. A transverse first singularity is corank one

Let `K(s)` be a differentiable square branch amplitude, invertible before `s_*`, with

\[
\det K(s_*)=0.
\]

Jacobi's formula gives

\[
\frac{d}{ds}\det K(s_*)
=
\operatorname{Tr}\left(
\operatorname{adj}(K(s_*))K'(s_*)
\right).
\]

If `rank K(s_*) <= d-2`, then every `(d-1)`-minor vanishes and

\[
\operatorname{adj}(K(s_*))=0.
\]

Therefore:

\[
\boxed{
\frac{d}{ds}\det K(s_*)\ne0
\Longrightarrow
\operatorname{rank}K(s_*)=d-1.
}
\]

A transverse first singularity is automatically a one-direction loss.

This supplies a second route to the corank-one result:

\[
\boxed{
\text{generic first singular branch}
\Longrightarrow
\text{primitive corank-one pruning}.
}
\]

Transversality is still an added regularity/genericity condition; it is not asserted as an inherited physical law.

## 8. Exact stable-endpoint path

For a corank-one projector `P`, let `N=I-P` and define

\[
K_s=P+(1-s)N,
\qquad
0\le s\le1,
\]

with complement branch

\[
J_s=\sqrt{2s-s^2}\,N.
\]

Then

\[
K_s^\dagger K_s+J_s^\dagger J_s=I.
\]

For `s<1`,

\[
\det K_s=1-s\ne0,
\]

so a faithful input remains faithful on the `K_s` branch.

At `s=1`,

\[
K_1=P,
\qquad
J_1=N.
\]

The idempotence defect is

\[
K_s^2-K_s=-s(1-s)N.
\]

It vanishes only at:

- `s=0`, the identity/no-event endpoint;
- `s=1`, the nontrivial sharp projector endpoint.

Thus the first nontrivial stable event on this minimal covariant path is exactly the transverse support-loss endpoint.

This path is a control, not a derivation of the internal parameter `s` or why the endpoint actualizes.

## 9. Compressed primitive-actuality theorem

Assume the following scoped clauses:

1. **CP event branch:** an event is represented by a trace-nonincreasing CP map;
2. **atomicity:** the first event is an extreme ray of the CP cone;
3. **repeatable actuality:** immediate repetition of that branch leaves the unnormalized branch unchanged;
4. **sequential primitivity:** its exact support loss has no strict intermediate support face;
5. **unitary covariance:** no preferred basis or direction exists before the event.

Then:

\[
\boxed{
\begin{array}{c}
\text{atomic CP branch}
\Rightarrow
\text{single Kraus amplitude},\\[1mm]
\text{repeatability + contractivity}
\Rightarrow
\text{orthogonal projector branch},\\[1mm]
\text{sequential primitivity}
\Rightarrow
\text{corank-one support},\\[1mm]
\text{unitary covariance + normalization}
\Rightarrow
\text{unique Haar Grassmannian Lüders instrument}.
\end{array}
}
\]

Combined with the previous active-closure result, the first shortest internally oriented system has the active qutrit/rank-two structure.

## 10. Updated scientific boundary

The previously supplied phrase **sharp actualization** can now be replaced by a smaller operational package:

\[
\boxed{
\text{atomicity}
+
\text{repeatability}
+
\text{sequential primitivity}
+
\text{covariance}.
}
\]

What remains open is not the form of the branch once these conditions hold. It is:

- why one CP-atomic branch becomes actual;
- what internally selects its corank-one face;
- why actualization is repeatable;
- how the next outcome is generated and provenance order retained;
- whether the event law can be derived without assuming the CP-instrument framework itself;
- and how the resulting projective event geometry becomes physical spacetime.

The next hard question is:

> Can branch actualization and provenance order be generated internally from a closed quantum process, or do they require one irreducible stochastic/causal postulate?

## 11. Reproduce

```bash
python -m py_compile \
  atomic_actualization.py \
  verify_atomic_actualization.py \
  test_atomic_actualization.py

python -B verify_atomic_actualization.py \
  | cmp - atomic_actualization_expected.json

pytest -q test_atomic_actualization.py
```

The frozen controls cover Choi-rank atomicity, exclusion of nonorthogonal contractive idempotents, the stable singular endpoint, covariant corank-one normalization, finite-time faithfulness under amplitude damping, and transverse corank-one loss.

## References

- M.-D. Choi, “Completely positive linear maps on complex matrices,” *Linear Algebra and its Applications* **10**, 285–290 (1975).
- V. Gorini, A. Kossakowski, and E. C. G. Sudarshan, “Completely positive dynamical semigroups of N-level systems,” *Journal of Mathematical Physics* **17**, 821–825 (1976).
- G. Lindblad, “On the generators of quantum dynamical semigroups,” *Communications in Mathematical Physics* **48**, 119–130 (1976).
- R. Gallego, L. E. Würflinger, R. Chaves, A. Acín, and M. Navascués, “The measurement postulates of quantum mechanics are operationally redundant,” *Nature Communications* **10**, 2440 (2019).
