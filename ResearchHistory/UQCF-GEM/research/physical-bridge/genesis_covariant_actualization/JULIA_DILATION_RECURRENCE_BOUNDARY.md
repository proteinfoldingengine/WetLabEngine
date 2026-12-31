# Julia/Halmos dilation, defect succession, and the recurrent-record boundary

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding phase-synchronization result left four bounded questions:

1. can the canonical defect output of the closure contraction become a native successor carrier;
2. can the same finite complement be reused while preserving the previous success/failure record;
3. does exact recurrent history storage require fresh orthogonal capacity;
4. can noncentral holonomy alone determine the record-writing dilation.

The answer is split.

1. **The defect branch is full rank.** Mathematically it can carry another two-dimensional state.
2. **Its polar transport is trivial.** The positive defect branch does not inherit the noncentral orientation of the successful closure.
3. **The canonical Julia/Halmos unitary mixes the two sectors on reuse.** It does not preserve the first success/failure label unless the original contraction was already unitary and generated no defect.
4. **Exact storage of every depth-`n` binary history with a full future carrier requires `2^n` orthogonal labels.** Reusing one two-sector complement necessarily merges, overwrites, or coherently recombines earlier histories.
5. **Holonomy/polar transport alone cannot determine the dilation.** Contractions with the same polar unitary have different defect operators and different Julia unitaries.

Thus the defect output is a possible successor state, but not a self-renewing persistent record architecture.

## 2. Canonical Julia/Halmos dilation

For a contraction `M` on a finite-dimensional Hilbert space, define

\[
D_M=\sqrt{I-M^\dagger M},
\qquad
D_{M^\dagger}=\sqrt{I-MM^\dagger}.
\]

The canonical Julia/Halmos operator is

\[
\boxed{
J_M=
\begin{pmatrix}
M&D_{M^\dagger}\\
D_M&-M^\dagger
\end{pmatrix}.
}
\]

It is unitary on

\[
\mathcal H\oplus\mathcal H.
\]

For an input placed in the first sector,

\[
J_M
\binom{|\psi\rangle}{0}
=
\binom{M|\psi\rangle}{D_M|\psi\rangle}.
\]

The upper component is the selected closure/survival amplitude. The lower component is the orthogonal defect output. This is standard contraction-dilation structure; the project-specific content below is the exact application to the Genesis closure amplitude and the recurrent-record controls.

## 3. Exact closure contraction

Use

\[
M=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix}.
\]

Then

\[
M^\dagger M
=
\begin{pmatrix}
1/4&-1/6\\
-1/6&5/9
\end{pmatrix},
\]

so

\[
D_M^2
=
\begin{pmatrix}
3/4&1/6\\
1/6&4/9
\end{pmatrix}.
\]

Likewise,

\[
D_{M^\dagger}^2
=
\begin{pmatrix}
23/36&2/9\\
2/9&5/9
\end{pmatrix}.
\]

Both defect operators have eigenvalues

\[
\boxed{
\sqrt{\frac{43-\sqrt{265}}{72}},
\qquad
\sqrt{\frac{43+\sqrt{265}}{72}}.
}
\]

Their minimum eigenvalue is approximately

\[
0.609202340541>0.
\]

Therefore

\[
\boxed{\operatorname{rank}D_M=2.}
\]

The defect output has the full carrier dimension.

For the inherited carrier vector

\[
|c\rangle=(0,1)^T,
\]

one cycle gives

\[
\|M c\|^2=\frac59,
\qquad
\|D_Mc\|^2=\frac49.
\]

So the defect is not a zero-dimensional loss sink. Conditioned on that branch, it is a valid two-dimensional successor state.

## 4. The defect branch is orientation-free

`D_M` is positive. Its polar decomposition is therefore

\[
D_M=I\,D_M.
\]

The polar unitary is exactly the identity:

\[
\boxed{V_{D_M}=I.}
\]

The successful closure amplitude contains nontrivial polar transport, but the canonical defect branch does not.

Consequently, treating the defect output as the next geometry-generating carrier requires an additional inheritance rule that copies or transports the event algebra and its orientation structure to the second sector. Full rank alone does not provide that rule.

## 5. Record-preservation versus finite-complement reuse

Let

\[
Q=
\begin{pmatrix}
I&0\\
0&0
\end{pmatrix}
\]

be the projector onto the first Julia sector. The success/failure label is stable under another use of `J_M` only if

\[
[J_M,Q]=0.
\]

But

\[
[J_M,Q]
=
\begin{pmatrix}
0&-D_{M^\dagger}\\
D_M&0
\end{pmatrix}.
\]

Therefore

\[
\boxed{
[J_M,Q]=0
\Longleftrightarrow
D_M=D_{M^\dagger}=0
\Longleftrightarrow
M\text{ is unitary}.
}
\]

For every genuine strict contraction, the canonical Julia unitary necessarily mixes the old record sectors.

For the exact closure amplitude,

\[
\begin{aligned}
\|[J_M,Q]\|_2^2
&=\operatorname{Tr}D_M^2+
  \operatorname{Tr}D_{M^\dagger}^2\\
&=2\left(2-\operatorname{Tr}M^\dagger M\right)\\
&=\frac{43}{18}.
\end{aligned}
\]

Hence

\[
\boxed{
\|[J_M,Q]\|_2
=\sqrt{\frac{43}{18}}
\approx1.545603082583.
}
\]

The Heisenberg change of the record projector has the same Frobenius norm:

\[
\boxed{
\|J_M^\dagger QJ_M-Q\|_2
=\sqrt{\frac{43}{18}}.
}
\]

This is not a small perturbation. Reuse of the same Julia complement actively changes the old record observable.

## 6. Exact two-cycle recombination control

Begin with

\[
|c\rangle\oplus0.
\]

After one use of `J_M`, the sector probabilities are

\[
\boxed{
\left(\frac59,\frac49\right).
}
\]

After applying the same unitary again without measuring or adding a fresh record space, the second-sector probability is

\[
\boxed{
\frac{21+4\sqrt{11}}{477}
\approx0.071837524447.
}
\]

This is not a retained first-cycle failure probability. Amplitudes from the earlier sectors have been coherently recombined by the off-diagonal defect blocks.

The finite complement can therefore serve as:

- a coherent two-sector dilation; or
- a one-cycle success/failure pointer;

but not as an indefinitely persistent sequence of exact records while the same unitary is reused.

## 7. Exact full-history capacity

Suppose every event has `k` outcomes and every depth-`n` history must retain a complete `d`-dimensional future quantum carrier.

There are

\[
k^n
\]

histories. Exact one-shot distinguishability requires mutually orthogonal record sectors. Therefore

\[
\boxed{
\dim\mathcal H_{\min}=d k^n,
}
\]

and the minimum direct-sum observable algebra has dimension

\[
\boxed{
\dim\mathcal A_{\min}=d^2 k^n.
}
\]

For the two-dimensional carrier and binary success/failure closure:

\[
\begin{array}{c|c|c|c}
 n & \text{record labels} & \dim\mathcal H_{\min} & \dim\mathcal A_{\min}\\
\hline
1&2&4&8\\
10&1024&2048&4096
\end{array}
\]

The four-dimensional Julia space saturates the one-cycle bound only. It cannot retain the complete exact binary ancestry of later cycles.

This exponential statement is specifically about **resolved complete outcome histories**. A unitary power dilation that reproduces only the unobserved contraction powers `M^n`, or a derived predictive compression that identifies future-equivalent histories, may require less capacity. Such compression must be proved rather than assumed.

## 8. Holonomy alone does not determine the completion

Write the polar decomposition

\[
M=VA.
\]

For every positive scalar `alpha`,

\[
M_\alpha=\alpha M
\]

has the same polar unitary `V` while its positive factor and defect operator change:

\[
D_{M_\alpha}
=\sqrt{I-\alpha^2M^\dagger M}.
\]

The exact control compares

\[
M_{1/2}=\frac12M,
\qquad
M_{4/5}=\frac45M.
\]

Their polar unitaries agree to frozen precision, but

\[
\boxed{
\|D_{M_{1/2}}-D_{M_{4/5}}\|_2
\approx0.149413175738,
}
\]

and

\[
\boxed{
\|J_{M_{1/2}}-J_{M_{4/5}}\|_2
\approx0.435486617669.
}
\]

Therefore

\[
\boxed{
\text{same polar transport/holonomy}
\not\Rightarrow
\text{same defect branch or unitary dilation}.
}
\]

A gauge-invariant function of holonomy can act on a supplied carrier, but it cannot determine the accessibility magnitude or the off-diagonal defect coupling. The positive factor—or equivalent accessibility data—is independently load-bearing.

## 9. Genesis interpretation

The Julia construction gives the strongest bounded positive result currently available:

\[
\boxed{
\text{ordered closure contraction}
\longrightarrow
\text{canonical coherent success/defect completion}.
}
\]

The defect output has enough dimension to be another carrier.

But exact recurrent use requires choosing among incompatible goals:

### Continue coherently in the same finite complement

The old record sectors are mixed and histories interfere.

### Condition on one sector and reuse it as the carrier

The selected branch can continue, but the old outcome record is discarded or overwritten unless transferred elsewhere.

### Preserve every exact outcome record

Fresh orthogonal capacity is required for each unresolved history refinement.

### Compress records

A future-operational equivalence theorem is required; holonomy alone has already failed as a sufficient compression.

Thus the canonical defect branch is a possible successor state, not a self-contained recurrent provenance system.

## 10. Derived versus supplied

### Derived or exactly controlled

- the Julia/Halmos unitary for the closure contraction;
- full rank of both defect operators;
- exact success/defect weights for the inherited carrier;
- trivial polar transport of the positive defect branch;
- the record-preservation iff zero-defect theorem;
- exact commutator and record-projector-change norms;
- exact two-cycle sector recombination;
- exponential capacity for resolved full histories;
- insufficiency of polar holonomy to determine the defect completion.

### Still supplied or unresolved

- physical existence of the second carrier copy;
- inheritance of the event algebra on the defect sector;
- a native rule selecting success, defect, or coherent continuation;
- transfer or compression of the previous record;
- renewal of record capacity;
- and a recursively stable geometry generated from the successor carrier.

## 11. Next target

The next bounded test should distinguish two recurrence notions that are often conflated.

### Unobserved power-dilation route

Construct the finite-depth Sz.-Nagy shift dilation that reproduces

\[
M^n=P_{\mathcal H}U^n|_{\mathcal H}
\]

without resolving every intermediate success/failure outcome. Determine the minimum number of fresh defect slots through depth `n` and whether the shifted defect profile contains a native geometry record.

### Resolved-history route

Construct the depth-two and depth-three outcome tree explicitly and test every proposed compression—current state, net holonomy, and defect profile—against future operational equivalence.

The comparison will determine whether Genesis Pin needs:

- linear wandering-defect capacity for an unobserved coherent process;
- exponential branch-record capacity for resolved histories;
- or a derived finite predictive quotient that safely compresses both.

## 12. Reproduce

```bash
python -m py_compile \
  julia_recurrence.py \
  verify_julia_recurrence.py \
  test_julia_recurrence.py

python -B verify_julia_recurrence.py \
  | cmp - julia_recurrence_expected.json

pytest -q test_julia_recurrence.py
```

The frozen controls cover Julia unitarity, exact block structure, full-rank defect succession, trivial defect polar transport, record-sector mixing, exact two-cycle probabilities, resolved-history capacity, and the same-holonomy/different-defect counterexample.

## References

- P. R. Halmos, *A Hilbert Space Problem Book*, Springer.
- B. Sz.-Nagy and C. Foiaş, *Harmonic Analysis of Operators on Hilbert Space*, North-Holland.
