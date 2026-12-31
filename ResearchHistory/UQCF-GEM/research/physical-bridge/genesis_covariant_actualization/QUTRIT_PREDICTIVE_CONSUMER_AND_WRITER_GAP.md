# Native qutrit predictive-state consumption and the coherent-writer dimension gap

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The previous result established that the resolved closure/defect process has an exact rank-three subnormalized predictive state, while a normalized realized branch cannot access its overall scale. The open question was:

> Can that predictive state be represented and consumed internally by the original qutrit event structure, without an external normalization reference or an ordered shift register?

The answer separates **storage/consumption** from **coherent writing**.

1. **Yes for representation.** A subnormalized real-symmetric active-plane state can be normalized by storing its missing trace in the original qutrit anchor direction. No Hilbert-space dimension beyond the qutrit is required.
2. **Yes for operational consumption.** The same three rank-two event projectors separate every state in this lifted predictive family, and the original ordered qutrit closure branch consumes the full state—including scale—through an ordinary Born weight.
3. **No for a closed coherent qutrit writer.** The exact closure contraction has rank-two defect. One qutrit anchor direction cannot coherently absorb a rank-two defect while leaving the active block equal to the closure contraction. The minimum coherent writer codomain has dimension four.
4. **A qutrit CPTP state-level update exists**, but it requires three linearly independent Kraus operators and therefore represents open-system/complementary dynamics rather than a closed unitary generated inside the qutrit alone.

Thus the original qutrit can be a **native predictive-state carrier and consumer** once the lifted state exists, but it is not by itself the coherent writer that creates that lifted state after a selected nonunitary event.

## 2. Canonical lift into the original qutrit

Let the active retained plane be

\[
P_0\mathcal H=\operatorname{span}\{e_1,e_2\},
\]

and let the complete subnormalized predictive state be

\[
\tau=
\begin{pmatrix}
a&b\\
b&d
\end{pmatrix}
\ge0,
\qquad
p=\operatorname{Tr}\tau=a+d\le1.
\]

Define the normalized qutrit lift

\[
\boxed{
\widehat\tau=
\begin{pmatrix}
1-a-d&0&0\\
0&a&b\\
0&b&d
\end{pmatrix}.
}
\]

The qutrit anchor direction `e0`, which is removed by the first primitive retained-plane event, stores the missing trace

\[
\boxed{
\langle e_0|\widehat\tau|e_0\rangle
=1-\operatorname{Tr}\tau.
}
\]

The active projector reads the absolute predictive weight:

\[
\boxed{
\operatorname{Tr}(P_0\widehat\tau)
=\operatorname{Tr}\tau=p.
}
\]

This is a normalized physical state representation of all three real predictive coordinates `(a,b,d)` without an ordered tail or history label.

### Minimal storage dimension under active-block faithfulness

Suppose an affine normalized lift `iota(tau)` preserves the active block exactly:

\[
P\,\iota(\tau)\,P=\tau.
\]

At `tau=0`, positivity forces all active--complement cross terms to vanish. Since the total trace is one, a nonzero complement must remain. Therefore a faithful normalized lift of a two-dimensional subnormalized state requires ambient dimension at least three.

The qutrit construction saturates this storage lower bound.

## 3. The original event tuple separates the full predictive state

Use the previously derived qutrit normals

\[
n_0=e_0,
\qquad
n_1=\frac{e_0+e_1}{\sqrt2},
\qquad
n_2=\frac{e_0+e_1+e_2}{\sqrt3},
\]

with retained projectors

\[
P_j=I-|n_j\rangle\langle n_j|.
\]

Define the event expectations

\[
y_j=\operatorname{Tr}(P_j\widehat\tau).
\]

Direct calculation gives

\[
\boxed{
y_0=a+d,
}
\]

\[
\boxed{
y_1=\frac{1+d}{2},
}
\]

\[
\boxed{
y_2=\frac23-\frac{2b}{3}.
}
\]

These relations invert exactly:

\[
\boxed{
d=2y_1-1,
}
\]

\[
\boxed{
b=1-\frac32y_2,
}
\]

\[
\boxed{
a=y_0-2y_1+1.
}
\]

The Jacobian determinant of the affine map from `(a,b,d)` to `(y0,y1,y2)` is `1/3`, so the event tuple separates all states on the lifted predictive manifold.

This is **not** a claim of exact one-shot classical tomography from one qutrit. Expectation values are operational statistics. The stronger single-process statement is below: the ordered closure itself supplies a positive effect whose probability depends on the complete lifted state.

## 4. The ordered qutrit closure is a native consumer

The full qutrit branch amplitude is

\[
\boxed{
B=P_0P_2P_1P_0
=
\begin{pmatrix}
0&0&0\\
0&1/2&-1/3\\
0&0&2/3
\end{pmatrix}.
}
\]

Its active block is exactly the closure contraction

\[
M=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix}.
\]

Therefore the ordinary qutrit Born weight of the already-derived ordered closure effect is

\[
\boxed{
\operatorname{Tr}(B^\dagger B\,\widehat\tau)
=
\operatorname{Tr}(M^\dagger M\,\tau).
}
\]

The process does not need to estimate `(a,b,d)` and then classically calculate the next weight. Its own ordered event product consumes the lifted predictive state directly.

For completeness, the same weight can be reconstructed from the three event expectations:

\[
\boxed{
\operatorname{Tr}(M^\dagger M\tau)
=
\frac14y_0
+
\frac{11}{18}y_1
+
\frac12y_2
-
\frac{23}{36}.
}
\]

For the exact control

\[
\tau=
\begin{pmatrix}
19/100&-7/100\\
-7/100&31/100
\end{pmatrix},
\]

one obtains

\[
(y_0,y_1,y_2)
=
\left(
\frac12,
\frac{131}{200},
\frac{107}{150}
\right),
\]

and

\[
\boxed{
\operatorname{Tr}(B^\dagger B\widehat\tau)
=
\operatorname{Tr}(M^\dagger M\tau)
=
\frac{35}{144}.
}
\]

Thus the original qutrit event structure is sufficient to **consume** the complete rank-three predictive state once the missing trace has been retained in the anchor direction.

## 5. Why the original qutrit cannot coherently write the lift

Let a coherent writer be an isometry

\[
V:\mathbb C^2\to\mathbb C^2\oplus\mathbb C^r
\]

whose active compression is the closure contraction `M`. Write

\[
V=
\begin{pmatrix}
M\\
R
\end{pmatrix}.
\]

The isometry condition requires

\[
V^\dagger V=I,
\]

so

\[
\boxed{
R^\dagger R=I-M^\dagger M.
}
\]

Consequently,

\[
\boxed{
r\ge\operatorname{rank}(I-M^\dagger M).
}
\]

For the exact closure,

\[
I-M^\dagger M
=
\begin{pmatrix}
3/4&1/6\\
1/6&4/9
\end{pmatrix},
\]

with

\[
\boxed{
\det(I-M^\dagger M)=\frac{11}{36}>0.
}
\]

Hence

\[
\boxed{
\operatorname{rank}(I-M^\dagger M)=2.
}
\]

The minimum coherent writer codomain dimension is therefore

\[
\boxed{
2+2=4.
}
\]

The original qutrit has only one direction outside the active plane. It is large enough to store one scalar missing-trace coordinate, but too small to coherently absorb the two-dimensional defect of `M`.

This yields the central distinction:

\[
\boxed{
\text{minimum normalized storage dimension}=3,
}
\]

while

\[
\boxed{
\text{minimum coherent writer dimension}=4.
}
\]

## 6. A qutrit state-level channel exists, but it is open-system dynamics

Although no closed qutrit isometry can have active block `M`, a qutrit CPTP channel can update the canonical lifted family.

Let

\[
\Delta=I-M^\dagger M.
\]

Choose rows `r_1,r_2` satisfying

\[
\sum_{j=1}^2r_j^\dagger r_j=\Delta.
\]

Define

\[
A=
\begin{pmatrix}
1&0\\
0&M
\end{pmatrix},
\]

and two active-to-anchor Kraus operators

\[
B_j=|e_0\rangle r_j.
\]

Then

\[
A^\dagger A+\sum_jB_j^\dagger B_j=I_3,
\]

and the resulting qutrit channel satisfies

\[
\boxed{
\Phi_M(\widehat\tau)
=
\widehat{M\tau M^\dagger}.
}
\]

The exact control has three linearly independent Kraus operators: one block-survival operator plus two defect rows.

This proves that the lifted predictive state is dynamically closed under a normalized qutrit **channel**. It does not derive a closed qutrit unitary or remove the complementary environment required by a Kraus/Stinespring realization. Standard Stinespring theory guarantees such an enlarged unitary realization and relates minimal environment capacity to the channel's minimal Kraus/Choi support; that is inherited quantum-channel mathematics, not a new UQCF-GEM theorem.

## 7. Scale accessibility control

Take one normalized active ray `rho` and two subnormalized versions

\[
\tau_A=0.7\rho,
\qquad
\tau_B=0.3\rho.
\]

Their normalized active branch states are identical:

\[
\frac{\tau_A}{\operatorname{Tr}\tau_A}
=
\frac{\tau_B}{\operatorname{Tr}\tau_B}
=\rho.
\]

No branch-local normalized operation can distinguish them.

But their qutrit lifts obey

\[
\operatorname{Tr}(P_0\widehat\tau_A)=0.7,
\qquad
\operatorname{Tr}(P_0\widehat\tau_B)=0.3.
\]

The original retained-plane event therefore turns the previously inaccessible scale into an ordinary operational probability, with gap

\[
\boxed{0.4}.
\]

Again, this requires the anchor population to have been written and retained. It does not explain the coherent writer.

## 8. Genesis interpretation

This result partially closes the previous target.

### Representation and consumption

The qutrit already contains the minimal extra direction needed to normalize the rank-three predictive state. The original event tuple separates the lifted family, and the original ordered closure effect consumes the full state directly.

No ordered shift register is needed for this predictive representation. Order-sensitive consequences are encoded in the active matrix through noncommuting event products.

### Writing

The selected closure branch does not route its missing trace into the anchor. A coherent routing with active block `M` needs two defect dimensions, not one. The qutrit CPTP completion hides those dimensions in an environment/Kraus index.

Therefore the current boundary is:

\[
\boxed{
\text{native predictive carrier and consumer: conditionally obtained,}
}

but

\[
\boxed{
\text{native coherent predictive-state writer: not derived.}
}

The remaining question is narrower than before:

> What event-generated mechanism routes the two-dimensional closure defect into a persistent scale/reference record while returning a two-dimensional active carrier, without importing a fourth coherent dimension, an environment, or an external branch archive?

## 9. Derived versus supplied

### Derived or exactly controlled

- the canonical normalized qutrit lift;
- minimal dimension three for active-block-faithful normalized storage;
- exact separation/inversion by the original qutrit event tuple;
- exact consumption by the original ordered qutrit closure effect;
- exact next-weight formula from event expectations;
- rank-two closure defect and minimum coherent writer dimension four;
- a three-Kraus qutrit absorbing channel preserving the lifted family;
- the scale-accessibility control.

### Still supplied or unresolved

- the physical mechanism that writes missing trace into the qutrit anchor;
- the environment implicit in the qutrit channel;
- single-history versus all-history realization;
- a reset/renewal rule for repeated writes;
- and whether a larger closed event system can recycle the two-dimensional defect without importing chronology or apparatus.

## 10. Next target

The next bounded investigation should test whether the **two-dimensional defect itself can be identified with the next active carrier while the qutrit anchor retains only the scalar predictive weight**.

This requires an explicit dimension accounting:

1. preserve the scalar anchor record;
2. transfer the defect state into a new active plane;
3. preserve or regenerate the event tuple on that plane;
4. avoid a supplied swap, tensor factor, or scheduler;
5. test whether one larger irreducible event algebra can implement this carrier handoff covariantly.

A no-go theorem would show that the storage/writer dimension gap forces genuine algebra growth or latent multiplicity.

## 11. Reproduce

```bash
python -m py_compile \
  predictive_consumer.py \
  verify_predictive_consumer.py \
  test_predictive_consumer.py

python -B verify_predictive_consumer.py \
  | cmp - predictive_consumer_expected.json

pytest -q test_predictive_consumer.py
```

The frozen controls cover native event-state reconstruction, qutrit normalization, exact native closure consumption, next-weight recovery, defect rank, coherent-writer lower bound, qutrit absorbing-channel closure, Kraus rank, and scale accessibility.

## References

- M. M. Wolf, *Quantum Channels & Operations: Guided Tour*, 2012 lecture notes, arXiv:0810.3536.
- F. vom Ende, “From Kraus Operators to the Stinespring Form of Quantum Maps,” arXiv:2301.05488.
