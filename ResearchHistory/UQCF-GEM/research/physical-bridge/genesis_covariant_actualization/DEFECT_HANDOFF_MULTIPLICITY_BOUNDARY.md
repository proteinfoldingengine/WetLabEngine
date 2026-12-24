# Defect handoff, common polar transport, and the hidden-multiplicity boundary

**Date:** 2026-12-04 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding predictive-consumer result showed that the original qutrit can store and consume a rank-three predictive state once the missing trace has been written into its anchor. It also proved that the qutrit cannot coherently write that lift because the closure defect has rank two while the qutrit has only one direction outside the active plane.

This note tests the next proposal:

> Can the two-dimensional defect become the next active carrier while the old qutrit anchor retains only the scalar predictive weight, without a supplied swap, tensor factor, scheduler, or fresh capacity?

The answer is split.

1. **A canonical orientation-preserving defect successor exists.** If `M=VA` is the polar decomposition of the closure contraction, then

   \[
   N=V\sqrt{I-A^2}
   \]

   is the unique complementary branch with the same polar transport `V` and with effects summing to the identity.
2. **A closed qutrit handoff is impossible.** A one-dimensional scalar anchor cannot coherently carry the complementary full-rank effect `M^*M`; its amplitude has rank at most one while `M^*M` has rank two.
3. **A four-dimensional coherent handoff exists and is minimal.** The required architecture is not an ordinary qutrit but a representation of the accessible algebra

   \[
   (\mathbb C I_2)\oplus M_2,
   \]

   where the scalar record sector has hidden multiplicity two.
4. **Exact scalar-record centrality forces reducibility.** A larger irreducible full matrix algebra has trivial center and cannot simultaneously provide a nontrivial central record and a full successor matrix algebra.
5. **A qutrit CPTP handoff exists only as reduced/open dynamics.** It requires three linearly independent Kraus operators and preserves the scalar anchor only in the nonselective state. It does not produce a closed single-history qutrit writer.
6. **Reusing the same four-dimensional handoff mixes the old record.** Persistent recurrence still needs fresh multiplicity, record transfer, erasure, or a derived compression.

Thus the defect can become an oriented successor carrier, but the scalar record requires hidden multiplicity that the original qutrit does not contain.

## 2. Exact closure polar data

Use the active-plane closure amplitude

\[
M=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix}.
\]

Its polar decomposition is

\[
M=VA,
\]

with

\[
\boxed{
V=\frac1{\sqrt{53}}
\begin{pmatrix}
7&-2\\
2&7
\end{pmatrix}
}
\]

and

\[
\boxed{
A=\frac1{\sqrt{53}}
\begin{pmatrix}
7/2&-1\\
-1&16/3
\end{pmatrix}.
}
\]

The polar rotation angle is

\[
\boxed{\theta=\arctan(2/7)\approx0.278299659005.}
\]

This `V` is the polar transport of the actualized Lüders product. It should not be confused with the separate Kato direct-rotation holonomy `R(pi/12)` used as a lossless comparator in the earlier note.

Define the positive defect

\[
D=\sqrt{I-A^2}=\sqrt{I-M^\dagger M}.
\]

The two effects are

\[
A^2=M^\dagger M
=
\begin{pmatrix}
1/4&-1/6\\
-1/6&5/9
\end{pmatrix},
\]

and

\[
D^2=I-M^\dagger M
=
\begin{pmatrix}
3/4&1/6\\
1/6&4/9
\end{pmatrix}.
\]

Both have rank two:

\[
\det(M^\dagger M)=\frac19>0,
\qquad
\det(D^2)=\frac{11}{36}>0.
\]

## 3. Canonical common-transport complement

Define

\[
\boxed{N=VD.}
\]

Then

\[
N^\dagger N=D^2=I-M^\dagger M,
\]

so

\[
\boxed{M^\dagger M+N^\dagger N=I.}
\]

Both branches have the same polar unitary:

\[
M=VA,
\qquad
N=VD.
\]

### Uniqueness

Suppose `N'` is another invertible complementary branch satisfying

\[
N'^\dagger N'=I-M^\dagger M
\]

and whose polar unitary is `V`. Its positive polar factor is uniquely

\[
|N'|=\sqrt{N'^\dagger N'}=D.
\]

Therefore

\[
\boxed{N'=VD=N.}
\]

Thus `N` is the unique branch completion that shares the closure's polar transport.

The construction is covariant. Under a common unitary change of active representation,

\[
M\mapsto UMU^\dagger,
\]

one has

\[
N\mapsto UNU^\dagger.
\]

This removes the earlier orientation-free defect: the raw positive defect `D` has identity polar transport, while the common-transport successor `VD` inherits the same relational rotation as `M`.

### Claim boundary

The pair

\[
\{M,N\}
\]

is a mathematically canonical cycle-level instrument derived from `M`. It is not one of the original primitive projector branches. Adopting it as physical recurrence remains an additional dynamical proposal.

## 4. Scalar-anchor coherent handoff no-go

Try to realize the defect successor in one qutrit. Let the output split into

\[
\mathbb C|a\rangle\oplus\mathbb C^2_{\rm next},
\]

where the first direction is the scalar anchor and the second summand is the next active carrier.

A coherent isometry with successor branch `N` must have the form

\[
W=\begin{pmatrix}r\\N\end{pmatrix},
\]

where `r` is a `1 x 2` anchor amplitude. Isometry requires

\[
W^\dagger W=I,
\]

hence

\[
\boxed{r^\dagger r=I-N^\dagger N=M^\dagger M.}
\]

But

\[
\operatorname{rank}(r^\dagger r)\le1,
\]

while

\[
\operatorname{rank}(M^\dagger M)=2.
\]

Contradiction.

Therefore

\[
\boxed{
\text{no closed qutrit isometry can make }N\text{ the next carrier while a one-dimensional anchor stores the complementary weight.}
}
\]

### General multiplicity bound

If the scalar record sector is represented with hidden multiplicity `r`, the record amplitude `R` is an `r x d` matrix and must satisfy

\[
R^\dagger R=E_{\rm record}.
\]

Therefore

\[
\boxed{r\ge\operatorname{rank}(E_{\rm record}).}
\]

For this closure,

\[
E_{\rm record}=M^\dagger M
\]

has rank two, so the minimum record multiplicity is

\[
\boxed{r_{\min}=2.}
\]

## 5. Minimal four-dimensional coherent handoff

The minimal isometry is

\[
\boxed{
W_M
=
\begin{pmatrix}
M\\
N
\end{pmatrix}
:
\mathbb C^2\to
\mathbb C^2_{\rm record}\oplus\mathbb C^2_{\rm next}.
}
\]

It obeys

\[
W_M^\dagger W_M=I.
\]

Let

\[
D_{M^\dagger}=\sqrt{I-MM^\dagger}
\]

and use the Julia unitary

\[
J_M=
\begin{pmatrix}
M&D_{M^\dagger}\\
D&-M^\dagger
\end{pmatrix}.
\]

Then

\[
\boxed{
U_{\rm hand}
=
(I_2\oplus V)J_M
}
\]

is unitary and its first input-sector column is exactly `W_M`:

\[
U_{\rm hand}
\binom{|\psi\rangle}{0}
=
\binom{M|\psi\rangle}{VD|\psi\rangle}.
\]

For the inherited carrier `c=(0,1)^T`, the accessible sector weights are

\[
\boxed{q_{\rm record}=\frac59,}
\]

and

\[
\boxed{q_{\rm next}=\frac49.}
\]

The successor has the same polar transport `V` as the closure branch.

## 6. The hidden-multiplicity algebra

If only the scalar weight of the first sector is accessible while all operations on the successor remain accessible, the appropriate algebra is

\[
\boxed{
\mathcal A_{\rm hand}
=
(\mathbb C I_2)\oplus M_2.
}
\]

It acts on

\[
\mathbb C^2_{\rm record}\oplus\mathbb C^2_{\rm next}.
\]

Its dimensions are

\[
\boxed{
\dim\mathcal H=4,
\qquad
\dim_{\mathbb C}\mathcal A_{\rm hand}=1+4=5,
\qquad
\dim Z(\mathcal A_{\rm hand})=2.
}
\]

The record sector is operationally scalar, but its two-dimensional multiplicity retains the state-dependent amplitude `M|psi>` required by unitarity.

This explains the storage/writer gap:

- the abstract predictive algebra `C direct-sum M_2` has a minimal faithful qutrit representation with scalar multiplicity one;
- coherent writing of the full-rank record effect requires scalar multiplicity two.

The qutrit can store the reduced scalar. The four-dimensional representation carries the hidden information that makes the write coherent.

### Irreducible-algebra no-go

A full irreducible matrix algebra has scalar center. Therefore no irreducible `M_D` can contain a nontrivial exact central record projector while also treating the successor block as a complete matrix algebra.

So the larger closed system has a choice:

1. retain the full `M_4` algebra, in which the two sectors can interfere and the record is not central; or
2. restrict accessibility to `(C I_2) direct-sum M_2`, in which the record is exact but the algebra is reducible.

Exact scalar-record formation is therefore an algebra-descent/superselection step, not a consequence of the unitary handoff alone.

## 7. State-level qutrit handoff exists only as open dynamics

A qutrit CPTP map can update the lifted predictive state by taking `N` as the active block and routing the complementary effect `M^*M` into the anchor.

Let

\[
K_0=1\oplus N,
\]

and choose two rows `r_1,r_2` with

\[
\sum_{j=1}^2r_j^\dagger r_j=M^\dagger M.
\]

Define

\[
K_j=|e_0\rangle r_j.
\]

Then

\[
\sum_{j=0}^2K_j^\dagger K_j=I_3,
\]

and

\[
\boxed{
\Phi_{\rm hand}(\widehat\tau)
=
\widehat{N\tau N^\dagger}.
}
\]

The exact implementation has three linearly independent Kraus operators.

For the frozen control

\[
\tau=
\begin{pmatrix}
19/100&-7/100\\
-7/100&31/100
\end{pmatrix},
\]

one obtains

\[
\boxed{
\operatorname{Tr}(M^\dagger M\tau)=\frac{35}{144}
\approx0.243055555556,
}
\]

and

\[
\boxed{
\operatorname{Tr}(N^\dagger N\tau)=\frac{37}{144}
\approx0.256944444444.
}
\]

The previous anchor contributes `1/2`, so the new anchor weight is `107/144` and the successor active weight is `37/144`.

This qutrit channel is a reduced description. Its minimal Kraus rank is three, and a closed realization must place the two-dimensional archived amplitude in complementary multiplicity. The qutrit channel therefore does not evade the coherent multiplicity bound.

### Single-history caveat

The scalar anchor is retained by the **nonselective** channel. If one Kraus outcome is resolved and conditioned, the mixture weight is no longer present as an internal scalar population unless a separate physical record remains. The qutrit lift therefore represents an unresolved/direct-sum predictive state, not by itself a complete solution to single-outcome provenance.

## 8. Same-complement reuse still erases the old record

Let

\[
Q=\begin{pmatrix}I_2&0\\0&0\end{pmatrix}
\]

project onto the record-multiplicity sector. Because `I direct-sum V` commutes with `Q`, the handoff unitary has the same record-mixing norm as the Julia unitary:

\[
\boxed{
\|[U_{\rm hand},Q]\|_2
=
\sqrt{\frac{43}{18}}
\approx1.545603082583.
}
\]

Thus the same four-dimensional handoff cannot be reapplied while preserving the old scalar record. Exact recurrence requires fresh multiplicity, record transfer, record erasure, or a proved predictive compression.

## 9. Genesis interpretation

This result gives the first exact carrier-handoff architecture that preserves the closure's polar orientation:

\[
\boxed{
M=VA
\quad\longrightarrow\quad
\{VA,\,V\sqrt{I-A^2}\}.
}
\]

The two outcomes share one relational transport and divide the accessibility effect.

But the architecture also exposes the physical cost:

\[
\boxed{
\text{scalar predictive record}
+
\text{oriented two-dimensional successor}
\Longrightarrow
\text{hidden record multiplicity two}.
}
\]

The original qutrit lacks that multiplicity. A four-dimensional reducible representation supplies it. A full irreducible four-dimensional algebra removes exact centrality. Reuse removes the old record.

Therefore the remaining Genesis question is not whether a defect can carry a successor state. It can. The remaining question is:

> What native event process creates the required multiplicity and accessibility restriction, and renews it after handoff, without importing a copy label, environment, or chronology?

## 10. Derived versus supplied

### Derived or exactly controlled

- exact polar data of the closure contraction;
- the unique common-transport complement `N=V sqrt(I-|M|^2)`;
- covariance of the complement;
- the scalar-anchor rank no-go;
- minimum hidden record multiplicity two;
- the minimal four-dimensional handoff isometry and unitary;
- exact record and successor weights;
- the reducible accessible algebra `(C I_2) direct-sum M_2`;
- the irreducible-center obstruction;
- the three-Kraus qutrit reduced handoff channel;
- the same-complement reuse obstruction.

### Still supplied or unresolved

- physical creation of the extra multiplicity;
- exact algebra descent making the record central;
- why the common-transport complement is enacted as a physical branch;
- single-history realization and record persistence;
- recurrence or renewal of multiplicity;
- and conversion of repeated handoffs into extended geometry.

## 11. Next target

The next bounded test should ask whether the hidden multiplicity can be **generated as a relative commutant of an enlarged event tuple**, rather than supplied as a copy label.

Requirements:

1. start from one irreducible or symmetry-defined larger state space;
2. let the event tuple itself select a reducible algebra with scalar multiplicity two and one active `M_2` factor;
3. implement the common-transport handoff covariantly;
4. preserve the scalar record under the next active cycle;
5. avoid an externally named direct-sum copy or scheduler.

If no such tuple exists in finite dimension under full covariance, the next irreducible physical postulate is genuine algebra growth or superselection formation.

## 12. Reproduce

```bash
python -m py_compile \
  defect_handoff.py \
  verify_defect_handoff.py \
  test_defect_handoff.py

python -B verify_defect_handoff.py \
  | cmp - defect_handoff_expected.json

pytest -q test_defect_handoff.py
```

The frozen controls cover common-transport completeness and covariance, polar synchronization, the rank/multiplicity no-go, the exact four-dimensional handoff isometry and unitary, accessible record/successor weights, qutrit reduced-channel closure and Kraus rank, and the record-reuse obstruction.

## References

- M. Junge, P. T. Kim, and D. W. Kribs, finite-dimensional C*-algebra multiplicity and commutant structure, arXiv:math/0405032.
- G. Chiribella, G. M. D'Ariano, and P. Perinotti, minimal dilation of quantum operations, arXiv:0810.3211.
- F. vom Ende, “From Kraus Operators to the Stinespring Form of Quantum Maps,” arXiv:2301.05488.
