# Soft holonomy descent, cyclic record compression, and the fixed-capacity boundary

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding carrier-succession result showed that exact holonomy centralization can support several geometry-generating cycles only by consuming pre-existing quantum multiplicity. Every exact oriented qutrit-style closure costs two active dimensions.

This note asks:

> Can approximate descent or record compression recycle a fixed amount of quantum capacity while preserving enough accumulated holonomy for indefinitely extensible event geometry?

The answer is split.

1. **Approximate descent preserves the full factor at every finite strength.** A canonical soft pinching contracts every noncentral component by a factor `eta`, fixes the holonomy angle and orientation operators, and remains invertible for every `eta>0`. It can therefore be iterated indefinitely without an exact algebra-capacity loss.
2. **Approximate descent is not an exact classical record.** The algebra remains the full factor, its center remains scalar, and later sharp effects become unsharp in the Heisenberg pullback. Exact centrality occurs only at `eta=0` or asymptotically after infinitely many finite descents.
3. **The exact qutrit holonomy admits finite aggregate compression.** Because `H=1 direct-sum R(pi/12)` has order `24`, an arbitrary word of forward/reverse copies compresses exactly to one residue in `Z_24` if only the cumulative holonomy is retained.
4. **A fixed archive can preserve cumulative holonomy and a full future qutrit.** The minimal exact central archive is `direct_sum_{m in Z_24} M_3`, with center dimension `24`, faithful Hilbert dimension `72`, and algebra dimension `216`.
5. **Compression loses ancestry.** Distinct event words with the same residue become operationally identical to every future law that sees only the compressed archive. Full provenance is not recycled; it is discarded.

Thus fixed-capacity recurrence is possible only after weakening at least one demand:

- exact centrality becomes approximate/noncentral; or
- complete ancestry becomes a cumulative sufficient statistic.

Exact stable retention of every history still requires growth, erasure, or single-history realization.

## 2. Canonical soft descent

Let `V` be a unitary closure holonomy with spectral resolution

\[
V=\sum_\alpha e^{i\theta_\alpha}R_\alpha.
\]

The exact spectral pinching is

\[
\mathbb E_V(X)=\sum_\alpha R_\alpha X R_\alpha.
\]

For `0 <= eta <= 1`, define

\[
\boxed{
\Phi_{\eta,V}(X)
=\eta X+(1-\eta)\mathbb E_V(X)
=\mathbb E_V(X)+\eta(I-\mathbb E_V)(X).
}
\]

This is a convex combination of the identity channel and the holonomy conditional expectation. It is unital, completely positive, trace preserving, and covariant under common unitary conjugation.

The endpoints are:

\[
\Phi_{1,V}=I,
\qquad
\Phi_{0,V}=\mathbb E_V.
\]

The family is the bounded dephasing semigroup written in multiplicative parameter `eta`.

## 3. Exact soft-descent identities

Because `E_V` is idempotent,

\[
\boxed{
\Phi_{\eta,V}\Phi_{\xi,V}
=\Phi_{\eta\xi,V}.
}
\]

Hence

\[
\boxed{
\Phi_{\eta,V}^{n}
=\Phi_{\eta^n,V}.
}
\]

Define the off-commutant component

\[
X_\perp=(I-\mathbb E_V)(X).
\]

Then

\[
\boxed{
(I-\mathbb E_V)\Phi_{\eta,V}(X)
=\eta X_\perp.
}
\]

Therefore the Hilbert--Schmidt centrality defect satisfies

\[
\boxed{
\|\Phi_{\eta,V}^{n}(X)-\mathbb E_V(X)\|_2
=\eta^n\|X-\mathbb E_V(X)\|_2.
}
\]

Since every element of the pinched range commutes with `V`, one also has

\[
\boxed{
[V,\Phi_{\eta,V}(X)]
=\eta[V,X].
}
\]

Thus `eta` is an exact noncentrality-retention parameter.

## 4. Fixed algebra, invertibility, and exactness boundary

Suppose the distinct spectral multiplicities of `V` are `m_alpha`. The range of `E_V` has dimension

\[
\sum_\alpha m_\alpha^2.
\]

On that range, `Phi_eta` has eigenvalue `1`. On its Hilbert--Schmidt orthogonal complement, it has eigenvalue `eta`. Therefore

\[
\boxed{
\det\Phi_{\eta,V}
=\eta^{d^2-\sum_\alpha m_\alpha^2}.
}
\]

For every `eta>0`, the map is invertible as a linear map:

\[
\Phi_{\eta,V}^{-1}
=\mathbb E_V+\eta^{-1}(I-\mathbb E_V).
\]

The inverse is generally not completely positive, but invertibility means no observable direction has been exactly removed.

For `0<=eta<1`, the fixed algebra is exactly

\[
\boxed{
\operatorname{Fix}(\Phi_{\eta,V})=\{V\}'.
}
\]

This is a dynamically distinguished algebra, not yet the declared physical observable algebra. The full algebra remains available at finite `eta`, and its center remains scalar.

If `eta=e^{-gamma t}`, then exact descent occurs only at `t=infinity`. This is the approximate counterpart of the earlier finite-time invertibility obstruction.

## 5. Exact qutrit soft-descent control

For the closure holonomy

\[
H=1\oplus R(\pi/12),
\]

all three eigenvalues are distinct. Hence

\[
\dim\{H\}'=3,
\]

and the off-commutant operator space has dimension

\[
9-3=6.
\]

Therefore

\[
\boxed{
\det\Phi_{\eta,H}=\eta^6.
}
\]

At `eta=1/2`,

\[
\boxed{
\det\Phi_{1/2,H}=\frac1{64}=0.015625.
}
\]

The channel remains full rank. Exact pinching has superoperator rank `3`.

After twenty half-descents, the noncentral component is reduced by

\[
\boxed{
2^{-20}
=9.5367431640625\times10^{-7},
}
\]

but is not exactly zero.

The angle observable

\[
C_H=\frac{H+H^\dagger}{2}
\]

and normalized orientation observable

\[
J_H=\frac{H-H^\dagger}{2i\sin(\pi/12)}
\]

are functions of `H`, so

\[
\boxed{
\Phi_{\eta,H}(C_H)=C_H,
\qquad
\Phi_{\eta,H}(J_H)=J_H.
}
\]

They remain exact fixed quantum observables, but they are not classical central records in the full factor.

## 6. Soft record versus sharp-event tradeoff

Let `P_1,P_2` be the next two rank-two projectors from the exact qutrit closure tuple. In the Heisenberg pullback through the soft descent, their effective effects are

\[
P_j(\eta)=\Phi_{\eta,H}(P_j).
\]

For `P_1`, the projector defect is

\[
\boxed{
\|P_1(\eta)^2-P_1(\eta)\|_2^2
=\frac{(1-\eta)^2(25\eta^2+34\eta+17)}{128}.
}
\]

For `P_2`,

\[
\boxed{
\|P_2(\eta)^2-P_2(\eta)\|_2^2
=\frac{2(1-\eta)^2(3\eta^2+4\eta+2)}{27}.
}
\]

At `eta=1`, both defects vanish and the original sharp event law is unchanged. At `eta=0`, the prior exact-descent defects are recovered. At `eta=1/2`,

\[
\boxed{
\delta_1=0.280380600702,
\qquad
\delta_2=0.296585507001.
}
\]

Thus stronger approximate centralization makes the effective continuation law progressively less sharp relative to the pre-descent algebra.

The channel can continue indefinitely in the full factor, but it does not simultaneously provide an exact classical record and the unchanged primitive event law.

## 7. Exact cyclic holonomy compression

The qutrit holonomy satisfies

\[
\boxed{H^{24}=I}
\]

and no smaller positive power is the identity. Therefore it generates the cyclic group

\[
\langle H\rangle\cong\mathbb Z_{24}.
\]

For a sequence of closure orientations

\[
\sigma=(\sigma_1,\ldots,\sigma_n),
\qquad
\sigma_j\in\{-1,+1\},
\]

the cumulative holonomy is

\[
H_{\rm net}(\sigma)
=H^{m(\sigma)},
\]

where

\[
\boxed{
m(\sigma)=\sum_j\sigma_j\pmod{24}.}
\]

The residue `m` is an exact sufficient statistic for every future operation that depends only on the cumulative holonomy.

## 8. Minimal exact archive for the cumulative residue

Assume all `24` powers of `H` must remain exactly distinguishable and every compressed sector must retain a full future copy of `M_3`.

Then an exact central archive requires at least `24` central atoms, faithful Hilbert dimension at least

\[
24\times3=72,
\]

and algebra dimension at least

\[
24\times3^2=216.
\]

These bounds are achieved by

\[
\boxed{
\mathcal B_{24}
=\bigoplus_{m\in\mathbb Z_{24}}M_3(\mathbb C).
}
\]

Its dimensions are

\[
\boxed{
\dim Z(\mathcal B_{24})=24,
\quad
\dim\mathcal H_{\mathcal B}=72,
\quad
\dim\mathcal B_{24}=216.
}
\]

Once an orientation `sigma=+/-1` is known, the archive update is the central cyclic shift

\[
z_m\longmapsto z_{m+\sigma}.
\]

This update can be iterated indefinitely without additional algebra growth.

### General finite-order theorem

If a holonomy `V` has finite order `q`, the exact cumulative-product archive with full `M_d` future fibers is minimally

\[
\bigoplus_{m\in\mathbb Z_q}M_d,
\]

provided all `q` powers are operationally distinguishable.

If `V` has infinite order, no finite-dimensional center can retain every cumulative power as a distinct exact classical record.

## 9. Compression collision and ancestry loss

The words

\[
(+,+,-)
\]

and

\[
(+,-,+)
\]

are different ancestry records but have the same residue

\[
1+1-1
=1-1+1
=1\pmod{24}.
\]

Therefore both compress to the same cumulative holonomy `H`.

More generally, through depth `23` there are

\[
\sum_{n=0}^{23}2^n
=2^{24}-1
=16,777,215
\]

binary orientation histories, but only `24` reachable residue classes.

The compression is exact for the net holonomy and maximally lossy for the detailed word. Any later process that receives only the residue cannot reconstruct the event ancestry or distinguish histories that share the same product.

This is acceptable only if the future geometry law is genuinely Markov-sufficient in the cumulative holonomy.

## 10. Recycling theorem and boundary

The two constructive routes now separate cleanly.

### Approximate/noncentral recycling

`Phi_eta` with `eta>0` preserves the full fixed factor and can be iterated indefinitely. It retains angle and orientation as quantum observables and approaches a classical record asymptotically. It never creates an exact nontrivial center at finite strength.

### Exact aggregate recycling

The `Z_24` archive preserves the cumulative qutrit holonomy exactly and retains a full future qutrit in every sector. It requires a pre-existing `24`-sector center and discards all ancestry beyond the net product.

### No exact full-provenance recycling

Neither construction preserves all of:

1. exact central classicality;
2. full detailed provenance;
3. fixed finite algebraic capacity;
4. unchanged noncommuting continuation law.

At least one demand must be weakened.

The present result therefore gives the first bounded affirmative answer to the recycling target:

\[
\boxed{
\text{fixed-capacity recurrence is possible for approximate records or compressed holonomy,}
}
\]

but also the exact limitation:

\[
\boxed{
\text{it is not fixed-capacity retention of complete event history.}
}
\]

## 11. Physical status and next question

The mathematics does not derive:

- why a particular soft-descent strength `eta` is selected;
- why the qutrit closure angle should remain exactly `pi/12` in a recurrent physical process;
- why the `24`-sector archive exists before the first closure;
- why future dynamics depend only on cumulative holonomy rather than the full history;
- how an archive update occurs without the unresolved single-outcome realization rule;
- or how the compressed event geometry becomes physical spacetime and cosmology.

The next decisive question is:

> **Can the event law itself make cumulative holonomy a sufficient statistic for future geometry, so that ancestry may be consistently quotiented rather than physically erased by assumption?**

A positive result would give an endogenous renormalization/compression rule. A negative result would show that recursively extensible geometry requires either growing memory or approximate loss of provenance.

## 12. Reproduce

```bash
python -m py_compile \
  soft_descent.py \
  verify_soft_descent.py \
  test_soft_descent.py

python -B verify_soft_descent.py \
  | cmp - soft_descent_expected.json

pytest -q test_soft_descent.py
```

The frozen controls cover:

- the exact soft-descent semigroup law;
- commutator contraction;
- superoperator spectrum and determinant;
- exact fixation of angle and orientation observables;
- qutrit sharpness-defect formulas;
- holonomy order `24`;
- residue reachability;
- minimal archive dimensions;
- and an explicit ancestry-collision control.
