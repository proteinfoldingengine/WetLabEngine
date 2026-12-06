# Intrinsic triadic closure, holonomy descent, and the quantum-capacity tradeoff

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding record/geometry result showed that immediate centralization after every primitive event destroys the noncommuting provenance required for holonomy. It left a bounded candidate:

> Delay exact algebra descent until the first internally oriented event closure has formed.

This note asks two questions.

1. Can a completed event loop determine its own exact record algebra and descent map without an external basis, clock, observer, or selected readout?
2. Can that descent preserve both the loop orientation and the full noncommutative quantum carrier that generated it?

The answer is split.

1. **Yes, a completed loop determines a canonical exact descent.** Its polar holonomy `V_h` determines the largest algebra in which that holonomy is central, namely the commutant `{V_h}'`. The trace-preserving conditional expectation onto that algebra is spectral pinching by the holonomy eigenspaces.
2. **No, exact orientation centralization is not free.** If the holonomy is noncentral on an active matrix block, no accessible algebra can both contain the full active matrix algebra and make the holonomy central. Exact orientation recording consumes noncommutative capacity.
3. **Angle-only descent can preserve the active block, but loses orientation.** The Hermitian part of the qutrit holonomy is scalar on the active plane and is identical for forward and reverse loops.
4. **Orientation-exact descent splits the active plane.** The normalized anti-Hermitian orientation operator has three distinct eigenvalues in the exact qutrit control. Its commutant is abelian, and the next noncommuting sharp events become unsharp effects.

Thus triadic closure can determine *when* and *how* a canonical descent could occur, but it cannot preserve exact holonomy orientation and the original active quantum fiber inside the same fixed factor.

## 2. Intrinsic oriented-closure detector

Let a closed ordered history of equal-rank retained projectors be

\[
h=(P_0,P_1,\ldots,P_{n-1}),
\]

where the canonical direct rotation returns from `P_{n-1}` to `P_0`. Let

\[
V_h
=
U_{P_{n-1}\to P_0}
\cdots
U_{P_1\to P_2}
U_{P_0\to P_1}
\]

be its direct-rotation holonomy. It preserves the initial retained support:

\[
V_hP_0V_h^\dagger=P_0.
\]

If `r=rank P_0`, define the support-restricted noncentrality

\[
\boxed{
\chi(h)
=
\left\|
P_0V_hP_0
-
\frac{\operatorname{Tr}(P_0V_hP_0)}{r}P_0
\right\|_2.
}
\]

This quantity is:

- invariant under a common unitary change of representation;
- zero exactly when the holonomy is scalar on the retained carrier;
- positive when the loop acts noncentrally and is therefore internally visible on that carrier.

The **first oriented closure** along an ancestry is the shortest closed prefix with

\[
\chi(h)>0.
\]

No real-valued time or external scheduler is needed. “First” means minimal proper-prefix depth in the event ancestry.

For two retained records, the direct rotations cancel:

\[
U_{P_1\to P_0}U_{P_0\to P_1}=I,
\]

so

\[
\chi(P_0,P_1)=0.
\]

The exact qutrit triad from the prior work has

\[
\boxed{
\chi(P_0,P_1,P_2)
=
\frac{\sqrt3-1}{2}
\approx0.366025403784.
}
\]

Thus the triad is the first oriented closure in that construction.

## 3. Maximal holonomy-central algebra

Let `V` be a unitary holonomy in `M_d(C)`. Define its commutant

\[
\boxed{
\mathcal C_V
=
\{V\}'
=
\{X\in M_d:XV=VX\}.
}
\]

### Theorem 3.1 -- largest algebra with central holonomy

If `N` is any unital `*`-subalgebra of `M_d` such that

\[
V\in Z(\mathcal N),
\]

then

\[
\boxed{
\mathcal N\subseteq\mathcal C_V.
}
\]

Conversely,

\[
V\in Z(\mathcal C_V).
\]

Therefore `C_V` is the unique largest accessible algebra in which the completed holonomy itself is an exact central observable.

### Proof

If `V` is central in `N`, then every `X in N` commutes with `V`, so `X in {V}'`. Conversely, every element of `{V}'` commutes with `V`, and `V` belongs to its own commutant. `□`

This gives a basis-free record algebra directly from the completed event history.

## 4. Canonical holonomy descent

Let the spectral resolution of the unitary holonomy be

\[
V=\sum_\alpha e^{i\theta_\alpha}R_\alpha,
\]

where the `R_alpha` are the distinct spectral projectors. Define

\[
\boxed{
\mathbb E_V(X)
=
\sum_\alpha R_\alpha X R_\alpha.
}
\]

Then:

- `E_V` is unital, completely positive, trace preserving, and idempotent;
- its range and fixed algebra are exactly `{V}'`;
- it fixes the holonomy,
  \[
  \mathbb E_V(V)=V;
  \]
- it is covariant,
  \[
  \mathbb E_{UVU^\dagger}(UXU^\dagger)
  =
  U\mathbb E_V(X)U^\dagger.
  \]

In finite dimensions this is the unique trace-preserving conditional expectation onto the holonomy commutant.

The same map can be written as a twirl over the compact group generated by `V`:

\[
\mathbb E_V(X)
=
\int_{\overline{\langle V\rangle}}
UXU^\dagger\,dU.
\]

Thus the loop does not merely signal that closure occurred. It supplies a canonical exact descent map.

## 5. Capacity theorem

Suppose the distinct eigenvalues of `V` have multiplicities

\[
m_1,\ldots,m_s.
\]

Then

\[
\boxed{
\mathcal C_V
\cong
\bigoplus_{\alpha=1}^{s}M_{m_\alpha}(\mathbb C),
}
\]

so

\[
\boxed{
\dim_{\mathbb C}\mathcal C_V
=
\sum_\alpha m_\alpha^2,
\qquad
\dim Z(\mathcal C_V)=s.
}
\]

### Theorem 5.1 -- branch completeness versus exact holonomy centrality

Let `P` be an active retained carrier and suppose the accessible algebra contains its full matrix algebra,

\[
PM_dP\subseteq\mathcal N.
\]

If a holonomy `V` preserving `P` is central in `N`, then

\[
\boxed{
PVP=\lambda P
}
\]

for some scalar `lambda`.

### Proof

Centrality gives

\[
[V,X]=0
\quad
\text{for every }X\in PM_dP.
\]

The commutant of the full matrix algebra on `P H` is scalar on that block. `□`

Therefore a noncentral holonomy cannot become an exact central record while the entire active quantum fiber remains available in the same fixed algebra.

This is the closure version of the earlier record/geometry tradeoff.

## 6. Exact qutrit closure

Use the prior rank-two qutrit records

\[
P_j=I-|n_j\rangle\langle n_j|,
\]

with

\[
n_0=e_0,
\qquad
n_1=\frac{e_0+e_1}{\sqrt2},
\qquad
n_2=\frac{e_0+e_1+e_2}{\sqrt3}.
\]

The direct-rotation holonomy is

\[
\boxed{
H
=
1\oplus R(\pi/12)
=
\begin{pmatrix}
1&0&0\\
0&\cos(\pi/12)&-\sin(\pi/12)\\
0&\sin(\pi/12)&\cos(\pi/12)
\end{pmatrix}.
}
\]

Its eigenvalues are

\[
1,
\qquad
e^{i\pi/12},
\qquad
e^{-i\pi/12}.
\]

They are all distinct. Hence

\[
\boxed{
\dim\{H\}'=3.
}
\]

The holonomy commutant is a maximal abelian algebra.

Before holonomy descent, the branch-complete block algebra associated with the initial rank-two retained plane has dimension

\[
\boxed{
2^2+1^2=5.
}
\]

Therefore exact orientation centralization changes the available algebraic capacity as

\[
\boxed{
M_2\oplus\mathbb C
\quad\longrightarrow\quad
\mathbb C\oplus\mathbb C\oplus\mathbb C.
}
\]

The noncommutative two-dimensional carrier is consumed into three classical spectral sectors.

## 7. Angle-only descent preserves capacity but loses orientation

Define the Hermitian part

\[
C_H
=
\frac{H+H^\dagger}{2}.
\]

For the qutrit rotation,

\[
\boxed{
C_H
=
(I-P_0)+\cos(\pi/12)P_0.
}
\]

It is scalar on the active rank-two plane, so

\[
\boxed{
\dim\{C_H\}'=5.
}
\]

The full `M_2` carrier survives.

But reversing the loop gives `H^dagger`, and

\[
\boxed{
\frac{H+H^\dagger}{2}
=
\frac{H^\dagger+H}{2}.
}
\]

Thus an exact record of the Hermitian closure invariant retains the angle magnitude but cannot distinguish the two loop orientations.

More generally, every central observable in the branch-complete algebra

\[
M_2\oplus\mathbb C
\]

is scalar on the active `M_2` block. It cannot encode a noncentral orientation acting within that block.

## 8. Orientation-exact descent consumes the carrier

Define the normalized self-adjoint orientation operator

\[
\boxed{
J_H
=
\frac{H-H^\dagger}
{2i\sin(\pi/12)}.
}
\]

Its spectrum is

\[
\boxed{
\{-1,0,+1\}.
}
\]

It reverses sign under loop reversal:

\[
J_{H^\dagger}=-J_H.
\]

Therefore it is an exact orientation observable. But its eigenvalues are distinct, so

\[
\boxed{
\dim\{J_H\}'=3.
}
\]

Making orientation central again abelianizes the active plane.

The qutrit control therefore gives the exact alternative:

\[
\boxed{
\begin{array}{ll}
\text{preserve }M_2\text{ carrier}
&\Rightarrow
\text{retain angle only, lose orientation},\\[1mm]
\text{retain exact orientation centrally}
&\Rightarrow
\text{split }M_2\text{ into one-dimensional sectors}.
\end{array}
}
\]

## 9. Holonomy descent terminates the original sharp event law

Apply the holonomy pinching `E_H` to the next two projectors from the same qutrit event tuple.

For `P_1`,

\[
\operatorname{spec}\mathbb E_H(P_1)
=
\left\{
\frac12,
\frac34,
\frac34
\right\},
\]

with projector defect

\[
\boxed{
\|\mathbb E_H(P_1)^2-\mathbb E_H(P_1)\|_2
=
\frac{\sqrt{34}}{16}
\approx0.364434493428.
}
\]

For `P_2`,

\[
\mathbb E_H(P_2)
=
\frac23I,
\]

and

\[
\boxed{
\|\mathbb E_H(P_2)^2-\mathbb E_H(P_2)\|_2
=
\frac{2\sqrt3}{9}
\approx0.384900179460.
}
\]

Thus exact closure descent does not permit the original noncommuting sharp Grassmannian event law to continue unchanged on the same active qutrit.

The descent is a mathematically consistent terminal record operation, not yet a recurrent Genesis mechanism.

## 10. Closure-descent trilemma

Inside one fixed finite factor, after a noncentral oriented closure, one may choose at most two of the following:

1. **exact central orientation record;**
2. **full noncommutative active quantum fiber;**
3. **continued use of the same sharp noncommuting event law.**

The qutrit control shows that all three cannot coexist.

The available routes are:

### A. Closure consumption

At the first noncentral closure, apply `E_V`. The completed active quantum carrier is consumed into an exact classical holonomy record. A new active quantum carrier would be required for further geometry generation.

### B. Angle-only record

Descend only with respect to a scalar-on-carrier class function such as `(V+V^dagger)/2`. The active fiber survives, but orientation is lost.

### C. Externalized holonomy archive

Store the completed loop in a new central sector while retaining a full active quantum fiber. This is the direct-sum/algebra-growth route.

### D. Noncentral quantum provenance

Do not descend exactly. Retain holonomy as noncentral quantum memory and accept that the record is not classical or broadcastable.

### E. Approximate descent

Use finite dephasing so that orientation remains weakly accessible and the active carrier is only approximately classicalized.

None of these routes is yet derived from the inherited UQCF-GEM axioms.

## 11. Revised Genesis boundary

The triadic closure candidate now has a mathematically canonical detector and descent:

\[
\boxed{
\begin{array}{c}
\text{closed support-return word}\\
+\chi(h)>0\\
\Downarrow\\
\text{first internally visible oriented closure}\\[1mm]
\Downarrow\\
\mathcal C_{V_h}=\{V_h\}'\\[1mm]
\Downarrow\\
\mathbb E_{V_h}\text{ spectral pinching}.
\end{array}
}
\]

But the physical cost is unavoidable:

\[
\boxed{
\text{exact orientation centralization}
\Longrightarrow
\text{loss of active noncommutative capacity}.
}
\]

The remaining question is therefore sharper than “does closure trigger descent?”

> **What native mechanism replaces or regenerates the active quantum carrier after a completed loop is consumed into a stable holonomy record?**

Without such regeneration, triadic descent can produce one exact pre-spatial geometric record but cannot recursively build an extended geometry.

## 12. Reproduce

```bash
python -m py_compile \
  closure_descent.py \
  verify_closure_descent.py \
  test_closure_descent.py

python -B verify_closure_descent.py \
  | cmp - closure_descent_expected.json

pytest -q test_closure_descent.py
```

The frozen controls cover:

- the zero two-record and nonzero three-record closure witness;
- the exact qutrit noncentrality `(sqrt(3)-1)/2`;
- the holonomy, angle, and orientation commutant dimensions `3`, `5`, and `3`;
- spectral-pinching idempotence and covariance controls;
- orientation reversal;
- and exact sharpness loss of the next event projectors.

## References

- T. Kato, *Perturbation Theory for Linear Operators*, Springer.
- D. W. Kribs, J. Levick, R. Pereira, and M. Rahaman, “Operator Algebra Generalization of a Theorem of Watrous and Mixed Unitary Quantum Channels,” arXiv:2306.04077.
- D. W. Kribs, “Quantum Channels, Wavelets, Dilations and Representations of `O_n`,” arXiv:math/0309390.
