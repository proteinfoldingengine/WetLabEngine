# Operational center descent, covariance obstruction, and the all-history superselection boundary

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding all-history construction showed that exact branch records with full future quantum dynamics are minimally represented by a growing direct sum

\[
\bigoplus_h M_d(\mathbb C),
\]

whose center contains one projection per history. It left the next question:

> Can a fixed noncommutative factor generate a nontrivial center internally, so that exact history records emerge without algebra growth or a supplied environment split?

The answer is sharply divided.

1. **The algebraic center of a fixed factor cannot change.** A channel changes states or observables; it does not change the fact that `Z(M_d)=C I`.
2. **A branch-relative operational center can appear only after the accessible observable algebra is restricted to a proper block algebra.** For a realized projector `P`, pinching gives
   \[
   \mathcal N_P=P M_dP\oplus(I-P)M_d(I-P),
   \]
   with center `span{P,I-P}`.
3. **Full unitary covariance forbids a nontrivial exact restriction at the symmetric pin.** A fully `U(d)`-covariant unital idempotent map is either the identity or the scalar expectation.
4. **Averaging over all branch-relative centers restores symmetry and destroys the record.** The Haar-averaged pinching channel is depolarizing and has only scalar fixed points.
5. **Several irreducible branch centers cannot coexist as one common exact algebra inside the same factor.** For the prior qutrit event tuple, the common fixed algebra of the three branch pinchings is exactly `C I`.
6. **Bounded deterministic evolution cannot produce an exact proper conditional expectation at finite parameter.** It may select a fixed-point algebra if it already contains the projector datum, but exact elimination of cross-block observables is asymptotic or singular.
7. **Record preservation is not centrality.** Future operations can preserve the event projector while cross-block observables remain available.
8. **Therefore the all-history route still needs either central algebra growth or an exact superselection/observable-descent postulate.** The single-history route can use a branch-relative center, but only after one branch has already supplied the symmetry-breaking projector.

This note distinguishes three often conflated statements:

- a projector is dynamically preserved;
- a block algebra is a fixed/invariant algebra;
- the physical observable algebra has actually descended to that block algebra.

Only the third produces an exact classical record center.

## 2. A state evolution does not alter the center of the full algebra

Let

\[
\mathcal A=M_d(\mathbb C).
\]

Its center is

\[
\boxed{Z(\mathcal A)=\mathbb C I.}
\]

A completely positive map

\[
\Phi:\mathcal A\to\mathcal A
\]

may change a density state in the Schrödinger picture or transform observables in the Heisenberg picture. But as long as the physical observable algebra remains `M_d`, its center remains scalar.

Consequently, saying that a nontrivial center has “emerged inside `M_d`” must mean one of two more precise things:

1. a proper subalgebra with nontrivial center has become dynamically distinguished; or
2. the physically accessible observable algebra has been replaced by that proper subalgebra.

The first is an invariant-structure statement. The second is an exact superselection or algebra-descent statement. They are not equivalent.

## 3. A realized projector defines a branch-relative operational center

Let `P` be a nontrivial orthogonal projector and write

\[
Q=I-P.
\]

Define the pinching map

\[
\boxed{
\Delta_P(X)=PXP+QXQ.
}
\]

It is unital, completely positive, trace preserving, and idempotent:

\[
\Delta_P^2=\Delta_P.
\]

Its range and fixed algebra are

\[
\boxed{
\mathcal N_P
=PM_dP\oplus QM_dQ
=\{X:[X,P]=0\}.
}
\]

If `rank P=r`, then

\[
\boxed{
\dim_{\mathbb C}\mathcal N_P=r^2+(d-r)^2.
}
\]

For `0<r<d`, its center is

\[
\boxed{
Z(\mathcal N_P)=\operatorname{span}\{P,Q\},
}
\]

which has dimension two.

For the qutrit plane event `r=2`,

\[
\dim\mathcal N_P=2^2+1^2=5,
\qquad
\dim Z(\mathcal N_P)=2.
\]

This supplies an exact binary record: the two blocks are distinguishable by the central projections `P` and `Q`.

### Branch relativity

The family is covariant:

\[
\Delta_{UPU^\dagger}(UXU^\dagger)
=U\Delta_P(X)U^\dagger.
\]

But one particular algebra `N_P` is not selected until one particular `P` is available. The law can be symmetric as a family while each realized branch is not.

Thus a nontrivial operational center can follow **after** branch actualization, but it cannot explain which branch actualized.

## 4. Full covariance forbids a nontrivial exact center-generating projection

Consider a unital linear map

\[
E:M_d\to M_d
\]

that is covariant under every unitary conjugation:

\[
E(UXU^\dagger)=UE(X)U^\dagger.
\]

Decompose

\[
X=\frac{\operatorname{Tr}X}{d}I+X_0,
\qquad
\operatorname{Tr}X_0=0.
\]

The scalar and traceless operator spaces are the two irreducible components of the full conjugation action. Covariance and unitality therefore force

\[
\boxed{
E(X)=\frac{\operatorname{Tr}X}{d}I+\lambda X_0
}
\]

for one scalar `lambda`.

If `E` is an exact restriction, so that

\[
E^2=E,
\]

then

\[
\lambda^2=\lambda.
\]

Hence

\[
\lambda\in\{0,1\}.
\]

The only possibilities are

\[
\boxed{
E(X)=X
}
\]

or

\[
\boxed{
E(X)=\frac{\operatorname{Tr}X}{d}I.
}
\]

### Theorem 4.1 -- fully covariant center obstruction

A fully `U(d)`-covariant unital idempotent observable map on `M_d` cannot have a nontrivial proper block algebra as its range.

Equivalently, the maximally symmetric Genesis factor cannot select a nontrivial exact center while preserving its full unitary symmetry.

The same conclusion can be stated at the algebra level: the only unital `*`-subalgebras of `M_d` invariant under every inner automorphism are `C I` and `M_d`.

## 5. Averaging branch centers restores the scalar center

Let `mu_r` be invariant measure on rank-`r` projectors. Average the branch pinching maps:

\[
\overline\Delta_r(X)
=\int\Delta_P(X)\,d\mu_r(P).
\]

The result is the depolarizing channel

\[
\boxed{
\overline\Delta_r(X)
=\lambda_{r,d}X
+(1-\lambda_{r,d})\frac{\operatorname{Tr}X}{d}I,
}
\]

where

\[
\boxed{
\lambda_{r,d}
=1-\frac{2r(d-r)}{d^2-1}.
}
\]

For every proper rank,

\[
0<\lambda_{r,d}<1.
\]

Therefore the fixed points satisfy

\[
X_0=\lambda_{r,d}X_0,
\]

which forces

\[
X_0=0.
\]

Hence

\[
\boxed{
\operatorname{Fix}(\overline\Delta_r)=\mathbb C I.
}
\]

For qutrit planes,

\[
\boxed{
\lambda_{2,3}=\frac12,
\qquad
\overline\Delta_2(X)
=\frac12X+\frac16\operatorname{Tr}(X)I.
}
\]

The branch center exists only conditionally. Averaging over the full symmetric orbit restores the scalar fixed algebra and erases the branch record.

Iterating the averaged channel gives

\[
\overline\Delta_r^{\,n}(X)
=\lambda_{r,d}^{n}
\left(X-\frac{\operatorname{Tr}X}{d}I\right)
+\frac{\operatorname{Tr}X}{d}I,
\]

so every nonscalar distinction decays rather than becoming a stable history label.

## 6. Several branch-relative centers have no common exact center in an irreducible event tuple

For any projector `P`,

\[
\operatorname{Fix}(\Delta_P)=\{P\}'.
\]

For several branch records `P_1,...,P_k`, the common fixed algebra is

\[
\bigcap_j\operatorname{Fix}(\Delta_{P_j})
=\{P_1,...,P_k\}'.
\]

If the event records generate the full matrix algebra,

\[
C^*(P_1,...,P_k)=M_d,
\]

then their joint commutant is

\[
\boxed{
\{P_1,...,P_k\}'=\mathbb C I.
}
\]

The exact qutrit rank-two event tuple from the preceding holonomy work has this property. Each branch pinching separately has a five-dimensional fixed block algebra and a two-dimensional center, but the common fixed algebra of all three branch pinchings has dimension one.

Therefore:

\[
\boxed{
\text{irreducible alternative branch centers cannot coexist as one exact common center inside }M_3.
}
\]

To preserve all alternatives as exact records, the alternatives must be separated into distinct central sectors, as in a direct sum, or the theory must retain coherent amplitudes rather than exact classical branch records.

## 7. Nondemolition is not centrality

Suppose a future unitary `U` preserves a record projector:

\[
UPU^\dagger=P.
\]

Then `U` commutes with `P`. But this does not make `P` central in the full algebra.

For

\[
P=\operatorname{diag}(1,1,0)
\]

and an off-block operator

\[
X=|0\rangle\langle2|,
\]

we have

\[
[P,X]=X\ne0.
\]

A block-diagonal unitary can preserve `P` exactly while evolving `X` into another nonzero off-block observable.

Thus:

\[
\boxed{
\text{event preservation}
\not\Rightarrow
\text{event centrality}.
}
\]

To make `P` an exact classical record, cross-block observables must be removed from the accessible algebra, rendered forever inaccessible, or placed in separate superselection sectors.

Repeatability of the event alone does not perform that observable restriction.

## 8. Exact observable descent cannot arise from bounded finite-parameter deterministic evolution

Let a family of linear observable maps satisfy

\[
\frac{d}{ds}\Phi_s=L_s\Phi_s,
\qquad
\Phi_0=\operatorname{id},
\]

with bounded finite-dimensional generator `L_s`. The propagator `Phi_s` is invertible as a linear map for every finite `s`.

But a proper conditional expectation such as `Delta_P` has a nontrivial kernel: it annihilates the cross-block operator spaces

\[
PM_dQ\oplus QM_dP.
\]

Therefore it is not invertible.

### Theorem 8.1 -- finite-parameter exact-descent obstruction

A bounded deterministic time-local evolution beginning at the identity cannot become an exact proper algebra projection at finite parameter.

It may approach one asymptotically, become singular through an unbounded/discontinuous law, or appear conditionally in a selected branch.

### Exact dephasing control

Define

\[
\Phi_s(X)
=\Delta_P(X)+e^{-\gamma s}\bigl(X-\Delta_P(X)\bigr).
\]

For every positive finite `s`, the map is invertible. It acts as the identity on the block algebra and multiplies each cross-block operator by `e^{-gamma s}`.

For a rank-`r` projector in dimension `d`, the cross-block space has dimension

\[
2r(d-r),
\]

so

\[
\boxed{
\det\Phi_s
=e^{-2r(d-r)\gamma s}>0.
}
\]

For `d=3,r=2,gamma=1,s=2`,

\[
\det\Phi_2=e^{-8}
\approx0.000335462627903.
\]

The exact pinching map has rank five and determinant zero.

A nontrivial fixed-point algebra is already visible for `s>0`, because the generator was built from `P`. But the full observable space still exists at finite `s`; cross-block directions have only been attenuated. Exact algebra descent occurs only at the singular/asymptotic endpoint.

## 9. Fixed-factor record capacity

Let an ambient factor act faithfully on a Hilbert space of dimension `D`. Suppose there are `N` exact central history sectors and each sector must retain a full future quantum factor `M_d`.

Finite-dimensional representation theory gives

\[
\boxed{
D\ge Nd.
}
\]

Equivalently,

\[
\boxed{
N\le\left\lfloor\frac{D}{d}\right\rfloor.
}
\]

The minimum algebra dimension is

\[
\boxed{
Nd^2.
}
\]

Consequences:

- a factor of the same Hilbert dimension as one `d`-dimensional future fiber has capacity one exact full-dynamics record;
- a twelve-dimensional ambient space can contain at most four exact qutrit future fibers;
- sixty-four exact qutrit histories require Hilbert dimension at least `192` and algebra dimension at least `576`.

A fixed finite factor can create a proper block algebra only by dividing its existing quantum capacity among sectors. It cannot retain exponentially many exact histories while preserving the original full future quantum capacity in every branch.

## 10. The exact fork

The results separate four possibilities.

### 10.1 Fixed full factor

Keep the complete algebra `M_d` accessible.

Then

\[
Z(M_d)=\mathbb C I,
\]

and there are no exact stable classical branch records.

### 10.2 Branch-relative operational descent

After one projector `P` becomes actual, restrict future observables to

\[
\mathcal N_P=PM_dP\oplus QM_dQ.
\]

This gives a nontrivial branch-relative center without Hilbert-space growth. But it requires:

- one realized `P`;
- exact exclusion of cross-block observables;
- and a rule stating that future operations respect the descended algebra.

### 10.3 All-history direct-sum growth

Retain all alternatives as central sectors:

\[
\bigoplus_h M_d.
\]

This preserves exact history labels and full future quantum fibers, but requires algebra growth and eventually exponential record capacity.

### 10.4 Coherent alternatives

Do not create exact central records. Retain alternatives as coherent process amplitudes.

This avoids immediate center growth but does not yet produce stable classical branch geometry; it returns to the coherent-provenance and phase-retention obligations.

## 11. Compressed theorem

Within a finite full matrix algebra:

\[
\boxed{
\begin{array}{c}
\text{state/channel evolution in }M_d
\Rightarrow
Z(M_d)=\mathbb C I,\\[1mm]
\text{realized projector }P+\text{exact observable restriction}
\Rightarrow
Z(\mathcal N_P)=\operatorname{span}\{P,I-P\},\\[1mm]
\text{full }U(d)\text{ covariance}
\Rightarrow
\text{no nontrivial idempotent restriction},\\[1mm]
\text{all symmetric branch pinchings averaged}
\Rightarrow
\text{scalar fixed algebra},\\[1mm]
\text{all exact histories + full future fibers}
\Rightarrow
\text{direct-sum/algebra growth or capacity loss}.
\end{array}
}
\]

The strongest current statement is:

\[
\boxed{
\text{a nontrivial exact center is not generated by state evolution alone; it is an observable-algebra decision.}
}
\]

## 12. What remains open

The work does not derive:

- why a realized projector should restrict the future observable algebra;
- why cross-block interference becomes exactly inaccessible rather than merely small;
- whether operational algebra descent is branch-relative or global;
- whether all-history central sectors physically grow;
- how approximate records become effectively exact;
- whether coherent alternatives can generate stable geometry without centralization;
- or how the pre-spatial event algebra becomes spacetime, curvature, gravity, redshift, or cosmology.

The next precise question is:

> Can exact record stability itself derive operational algebra descent from the realized primitive event, or must UQCF-GEM add an irreducible superselection/centralization rule?

## 13. Reproduce

```bash
python -m py_compile \
  center_emergence.py \
  verify_center_emergence.py \
  test_center_emergence.py

python -B verify_center_emergence.py \
  | cmp - center_emergence_expected.json

pytest -q test_center_emergence.py
```

The frozen controls cover branch pinching, block-algebra and center dimensions, the irreducible common-fixed-algebra collapse, Haar-averaged center loss, finite-parameter dephasing invertibility, exact pinching singularity, nondemolition without centrality, and fixed-factor record capacity.
