# Subnormalized predictive state, exact history decoding, and the internal-access obstruction

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Why this follow-up was necessary

The prior cumulative-holonomy control correctly showed that the `Z_24` net holonomy does not determine the next primitive-event statistics. A reviewer then made two important corrections:

1. future-equivalence of histories is established predictive-state mathematics, not a new principle;
2. for a standard Markov quantum instrument, the normalized conditioned state is sufficient for later instrument statistics by construction.

The correct question is therefore not whether predictive sufficiency exists in the abstract. It is:

> What exact state is sufficient for the present closure calculation, and which parts of that state are internally accessible to one realized branch?

The answer separates **mathematical predictive state** from **branch-internal physical record**.

## 2. Scope of the finite control

On the active rank-two carrier plane of the qutrit closure, use the exact forward and reverse selected closure amplitudes

\[
M_+
=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix},
\qquad
M_-
=
\begin{pmatrix}
1/2&0\\
-1/3&2/3
\end{pmatrix},
\]

with initial carrier vector

\[
c=(0,1)^T.
\]

For a word

\[
w=(s_1,\ldots,s_n),
\qquad s_j\in\{+,-\},
\]

write

\[
M_w=M_{s_n}\cdots M_{s_1},
\qquad
v_w=M_wc.
\]

The selected-word weight is

\[
f(w)=\|v_w\|^2.
\]

These two selected closure amplitudes are not asserted here to form an exhaustive normalized two-outcome instrument on every active-plane state. The formal series `f(w)` records exact selected-branch weights inherited from the closure construction. The continuous primitive Grassmannian event law remains the event-probability law used elsewhere.

## 3. Exact three-dimensional predictive representation

Write

\[
v_w=(x_w,y_w)^T
\]

and define the subnormalized symmetric state coordinates

\[
\boxed{
q_w=(x_w^2,\;x_wy_w,\;y_w^2)^T.
}
\]

The branch weight is linear in `q_w`:

\[
\boxed{
f(w)=(1,0,1)q_w.
}
\]

Appending a forward closure updates `q_w` by

\[
q_{w+}=T_+q_w,
\]

where

\[
\boxed{
T_+
=
\begin{pmatrix}
1/4&-1/3&1/9\\
0&1/3&-2/9\\
0&0&4/9
\end{pmatrix}.
}
\]

Appending a reverse closure updates it by

\[
q_{w-}=T_-q_w,
\]

where

\[
\boxed{
T_-
=
\begin{pmatrix}
1/4&0&0\\
-1/6&1/3&0\\
1/9&-4/9&4/9
\end{pmatrix}.
}
\]

Thus every continuation weight is a linear functional of a three-component current state.

### Hankel-rank result

Define the history-to-future Hankel matrix

\[
\mathsf H_{u,v}=f(uv).
\]

The three-dimensional representation gives

\[
\operatorname{rank}\mathsf H\le3.
\]

An exact `3 x 3` minor using prefixes

\[
\varnothing,\quad +,\quad ++
\]

and suffixes

\[
\varnothing,\quad +,\quad -
\]

has determinant

\[
\boxed{
\frac{245}{157464}\ne0.
}
\]

Therefore

\[
\boxed{
\operatorname{rank}\mathsf H=3.
}
\]

This is an application of standard weighted-automata / predictive-state / Hankel-rank realization theory. It is not a new general principle. The model-specific statement is that the selected qutrit-closure weight series has exact minimal linear dimension three.

## 4. The normalized state erases provenance

The reverse amplitude fixes the carrier ray:

\[
M_-c=\frac23c.
\]

Consequently,

\[
M_-^nc=\left(\frac23\right)^nc,
\]

so every reverse-only history has the same normalized density state:

\[
\boxed{
\rho_{-^n}=|c\rangle\langle c|.
}
\]

But its selected branch weight is

\[
\boxed{
f(-^n)=\left(\frac49\right)^n,
}
\]

and its direct-holonomy archive residue is

\[
\boxed{
m(-^n)=-n\pmod{24}.
}
\]

The empty history and one reverse closure therefore have:

- identical normalized carrier state;
- weights `1` and `4/9`;
- residues `0` and `23`.

The empty history and twenty-four reverse closures have:

- identical normalized carrier state;
- identical residue `0 mod 24`;
- weights
  \[
  1
  \quad\text{and}\quad
  \left(\frac49\right)^{24}.
  \]

So the pair `(rho_h,m_h)` is still insufficient if the admissible future question includes absolute path weight.

For ordinary conditional future quantum measurements, however, this loss is expected: the normalized conditioned state is the standard Markov state.

## 5. The subnormalized state exactly encodes the whole closure word

The surprising finite-model result is that the subnormalized branch state does not merely predict future selected weights. It is injective on histories.

Scale the amplitudes by six:

\[
A=6M_+
=
\begin{pmatrix}
3&-2\\
0&4
\end{pmatrix},
\qquad
B=6M_-
=
\begin{pmatrix}
3&0\\
-2&4
\end{pmatrix}.
\]

For a word of length `n`, define

\[
u_w=6^nv_w=(X_w,Y_w)^T\in\mathbb Z^2.
\]

Starting from

\[
u_\varnothing=(0,1)^T,
\]

the reachable residue classes modulo three have the following exact form:

\[
\boxed{
\begin{array}{ll}
\text{last symbol }+:
&(X_w,Y_w)\equiv(a,a)\pmod3,\\[1mm]
\text{last symbol }-:
&(X_w,Y_w)\equiv(0,a)\pmod3,
\end{array}
\qquad a\in\{1,2\}.
}
\]

### Proof of the residue invariant

If a reachable residue is either `(0,a)` or `(a,a)` with `a != 0 mod 3`, then

\[
A(X,Y)\equiv(Y,Y)\pmod3,
\]

which is always plus-type, while

\[
B(X,Y)\equiv(0,X+Y)\pmod3,
\]

which is always minus-type and has nonzero second coordinate.

Thus the final symbol is read from `X_w mod 3`.

Also,

\[
Y_w\not\equiv0\pmod3.
\]

Since

\[
y_w=\frac{Y_w}{6^n},
\]

the reduced denominator of `y_w` contains exactly `3^n`. Therefore the word length is recovered from the three-adic denominator exponent of `y_w`.

After recovering the final symbol, invert the corresponding integer map:

\[
A^{-1}(X,Y)
=
\left(
\frac{X+Y/2}{3},
\frac Y4
\right),
\]

or

\[
B^{-1}(X,Y)
=
\left(
\frac X3,
\frac{Y+2X/3}{4}
\right),
\]

on the reachable lattice. Repeating the procedure returns uniquely to `(0,1)`.

Hence

\[
\boxed{
w\longmapsto v_w
\text{ is injective.}
}
\]

Moreover, every reachable `y_w` is positive. The subnormalized density

\[
\tau_w=v_wv_w^T
\]

therefore recovers

\[
y_w=\sqrt{(\tau_w)_{22}}>0,
\qquad
x_w=\frac{(\tau_w)_{12}}{y_w}.
\]

Thus

\[
\boxed{
w\longmapsto\tau_w
\text{ is also injective.}
}
\]

The executable verifier decodes all `2047` words through depth ten exactly.

## 6. Predictive sufficiency is not internal accessibility

The injectivity result could be misread as solving provenance. It does not.

For a nonzero subnormalized state `tau` and an effect `E`, the branch-conditioned probability is

\[
\Pr(E\mid\tau)
=
\frac{\operatorname{Tr}(E\tau)}
{\operatorname{Tr}\tau}.
\]

For every positive scalar `c`,

\[
\boxed{
\Pr(E\mid c\tau)
=
\Pr(E\mid\tau).
}
\]

Therefore no measurement performed only on the normalized realized branch can recover the overall scale

\[
p_h=\operatorname{Tr}\tau_h.
\]

The reverse-only histories are an exact witness:

\[
\tau_{-^n}
=
\left(\frac49\right)^n
|c\rangle\langle c|,
\]

while every branch-local conditioned observable gives the same statistics for all `n`.

So the model has two distinct statements:

\[
\boxed{
\begin{array}{l}
\text{External mathematical state: }\tau_h
\text{ predicts weights and encodes the history};\\[1mm]
\text{Internal normalized branch state: }\rho_h
\text{ cannot access the scale that carries that code}.
\end{array}
}
\]

This is the present Genesis-relevant obstruction.

The scale is available only if some additional physical structure retains it, for example:

- a coherent relation to sibling branches;
- an outcome or history register;
- an external ensemble/frequency reference;
- a central archive;
- or a nonstandard ontic/nonlinear state variable.

None of those is derived here.

## 7. A supplied archive can distinguish equal normalized states

If the previously proposed holonomy archive `m in Z_24` is physically retained, then a geometry probe can distinguish histories that the normalized carrier state cannot.

On a fresh active-plane probe, let the archive apply

\[
R\!\left(m\frac{\pi}{12}\right).
\]

For residues `0` and `-1`, a fixed basis-state return test differs by

\[
\boxed{
1-\cos^2\frac{\pi}{12}
=
\frac{2-\sqrt3}{4}
\approx0.066987298108.
}
\]

Thus the empty and one-reverse histories have the same `rho_h` but different archive-controlled geometry readouts.

This does not derive the archive. It shows exactly what additional record would be needed to make the lost provenance operational.

## 8. Correct scientific conclusion

For this selected closure model:

1. the normalized state is sufficient for ordinary branch-conditioned Markov measurements;
2. the three-component subnormalized state is a minimal linear predictor of selected continuation weights;
3. unusually, that subnormalized state injectively encodes the entire finite closure word;
4. the encoded scale is not measurable from within one normalized branch;
5. an additional archive can make the provenance operational, but its physical creation remains open.

Therefore this control does **not** demonstrate that a hidden retained state is mathematically required beyond the complete subnormalized state.

It does demonstrate the sharper physical issue:

\[
\boxed{
\text{mathematical state-completeness}
\not\Rightarrow
\text{receiver-side accessibility}.
}
\]

This recovers, in finite quantum form, the access distinction repeatedly encountered in the earlier UQCF-GEM receiver-delivery work.

## 9. Revised next target

The next task is not another generic sufficiency construction. It is:

> **Can a closed quantum process create an internally accessible record of branch scale or equivalent provenance without importing an external ensemble, observer, history register, or pre-existing branch center?**

A clean no-go target is:

- begin with pre-event states having different branch weights but the same normalized post-event state;
- prove that no branch-local completely positive operation on one copy can distinguish those weights;
- classify the smallest additional coherent or algebraic resource that makes them distinguishable.

A constructive target is:

- retain a coherent sibling-branch reference;
- identify a native interference operation that reads relative branch amplitude;
- and test whether that record survives long enough to generate the next geometry operation without a supplied controller.

## 10. Reproduce

```bash
python -m py_compile \
  internal_access_state.py \
  verify_internal_access_state.py \
  test_internal_access_state.py

python -B verify_internal_access_state.py \
  | cmp - internal_access_state_expected.json

pytest -q test_internal_access_state.py
```

The frozen controls cover:

- normalized-state history collisions;
- exact three-dimensional state updates;
- exact Hankel rank three;
- the nonzero rank-three minor;
- exact history decoding through depth ten;
- branch-local scale invariance;
- the twenty-four-reverse same-state/same-residue control;
- and the supplied archive geometry-probe gap.

## References and inherited mathematics

- C. R. Shalizi and J. P. Crutchfield, “Computational Mechanics: Pattern and Prediction, Structure and Simplicity,” arXiv:cond-mat/9907176.
- M. L. Littman, R. S. Sutton, and S. Singh, “Predictive Representations of State,” NeurIPS 2001.
- B. Balle, P. Panangaden, and D. Precup, “A Canonical Form for Weighted Automata and Applications to Approximate Minimization,” arXiv:1711.05994.
- A. Barchielli and V. P. Belavkin, “Measurements continuous in time and a posteriori states in quantum mechanics,” arXiv:quant-ph/0512189.
