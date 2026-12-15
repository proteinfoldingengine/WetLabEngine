# Finite power dilation, resolved ancestry, and the predictive-state boundary

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The Julia/Halmos result showed that one finite complement can coherently complete a closure contraction, but reuse of that same complement mixes the old success/failure sectors. This note separates three different recurrence requirements:

1. **unobserved coherent powers:** reproduce `M^n` without resolving every intermediate outcome;
2. **resolved exact ancestry:** retain every success/defect word as an orthogonal record with a full future carrier;
3. **future prediction:** retain only the state needed to predict all later outcome statistics.

For the exact Genesis closure contraction, these requirements have sharply different capacities:

- a finite cyclic Schaeffer-style power dilation reproduces the first ten powers in Hilbert dimension `22`;
- exact resolved binary ancestry at depth ten needs `1024` labels and Hilbert dimension at least `2048` if every label retains a full qubit carrier;
- the resolved stochastic process nevertheless has exact linear predictive rank `3`.

Thus:

\[
\boxed{
\text{linear coherent defect memory}
\neq
\text{exponential exact ancestry}
\neq
\text{finite-dimensional predictive state}.
}
\]

The distinction is not merely quantitative. The power dilation stores first-exit amplitudes. It does not implement repeated outcome-resolved evolution after a defect.

## 2. Closure contraction and defects

Use the active-plane closure amplitude

\[
M=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix}.
\]

Define

\[
D_M=\sqrt{I-M^\dagger M},
\qquad
D_{M^\dagger}=\sqrt{I-MM^\dagger}.
\]

Both are full rank. The central Julia block

\[
J_M=
\begin{pmatrix}
M&D_{M^\dagger}\\
D_M&-M^\dagger
\end{pmatrix}
\]

is unitary.

## 3. Finite cyclic power dilation

Fix a tail length `N`. Use the block order

\[
L_N,\ldots,L_1,\mathcal H,R_1,\ldots,R_N,
\]

where every block is a copy of the two-dimensional carrier. At the center, use the Julia block from inputs `(H,R_1)` to outputs `(H,L_1)`. Shift the remaining left blocks outward, shift the right blocks inward, and close the finite chain by mapping `L_N` unitarily into `R_N`.

The resulting operator `U_N` is unitary on

\[
\mathcal K_N
=\mathcal H^{\oplus(2N+1)}.
\]

Starting from the central carrier, the wraparound signal cannot return to `H` until step `2N+1`. Therefore

\[
\boxed{
P_{\mathcal H}U_N^n|_{\mathcal H}=M^n,
\qquad 0\le n\le2N.
}
\]

For `N=5`,

\[
\dim\mathcal K_5=22,
\]

and the frozen calculation reproduces every power through `M^{10}` to numerical precision. At power eleven, the cyclic wrap reaches the carrier and the compression error becomes

\[
\boxed{0.894513454895}.
\]

This is a finite cyclic closure of the standard Schaeffer/Sz.-Nagy power-dilation architecture. It is a constructive control, not a claim that the tail ordering or wrap map is inherited by Genesis Pin.

## 4. Linear first-exit memory

Before wraparound, the dilation state contains the mutually orthogonal components

\[
M^n|\psi\rangle,
\qquad
D_M M^j|\psi\rangle,
\quad j=0,\ldots,n-1.
\]

The norm identity is

\[
\boxed{
\|\psi\|^2
=\|M^n\psi\|^2
+\sum_{j=0}^{n-1}\|D_M M^j\psi\|^2.
}
\]

The term

\[
\|D_M M^j\psi\|^2
\]

is the probability of surviving `j` applications of `M` and then entering the defect channel. Thus the coherent tail stores a **first-defect-time profile**:

\[
\{
F,
SF,
SSF,
\ldots,
S^{n-1}F,
S^n
\}.
\]

It has only `n+1` labels.

For the inherited carrier

\[
|c\rangle=(0,1)^T
\]

at depth ten:

\[
\Pr(F)=\frac49,
\qquad
\Pr(SF)=\frac{67}{324},
\]

and

\[
\boxed{
\Pr(S^{10})
=\frac{1254041590673}{914039610015744}
\approx0.001371977294.
}
\]

All ten first-defect weights plus the survival weight sum exactly to one.

## 5. Why this is not the resolved history tree

The first-exit dilation treats the defect as leaving the active survival process. It does not reapply the same success/defect instrument to the defect output.

To resolve every event recursively, use the normalized two-outcome instrument

\[
K_S=M,
\qquad
K_F=D_M,
\qquad
K_S^\dagger K_S+K_F^\dagger K_F=I.
\]

For a word

\[
w=w_1\cdots w_n\in\{S,F\}^n,
\]

the branch amplitude is

\[
K_w=K_{w_n}\cdots K_{w_1}.
\]

There are `2^n` words. Since both `M` and `D_M` are invertible, every finite word has positive probability for the chosen carrier.

At depth ten, the exact control gives:

\[
\boxed{1024\text{ positive-probability histories}.}
\]

It also finds `1024` distinct normalized rays at that depth. This no-collision statement is a finite control through depth ten, not a proof that the semigroup is free at every depth.

If every word must remain an orthogonal exact record and retain a full two-dimensional future carrier, the minimum capacities are

\[
\boxed{
\dim\mathcal H_{\rm history}=2\cdot2^{10}=2048,
}
\]

\[
\boxed{
\dim\mathcal A_{\rm history}=4\cdot2^{10}=4096.
}
\]

## 6. Same counts do not determine the future

Compare the depth-two words

\[
SF
\qquad\text{and}\qquad
FS.
\]

Each contains one closure-survival operation and one defect operation. Any summary retaining only the counts—or one nontrivial polar transport plus one identity defect transport—identifies them.

But the amplitudes are

\[
K_{SF}=D_M M,
\qquad
K_{FS}=M D_M,
\]

and they differ because `M` and `D_M` do not commute.

For the carrier `c`, their probabilities are

\[
\boxed{
\Pr(SF)=\frac{67}{324},
\qquad
\Pr(FS)=\frac{71}{324}.
}
\]

Their normalized pure states have trace distance

\[
\boxed{
D(\rho_{SF},\rho_{FS})
=
\sqrt{
\frac{2790484-774480\sqrt{11}}{13362413}
}
\approx0.128843419992.
}
\]

The next-success probabilities are

\[
\boxed{
\Pr(S\mid SF)=\frac{1511}{2412}
\approx0.626451077944,
}
\]

and

\[
\boxed{
\Pr(S\mid FS)
=
\frac{74971+3024\sqrt{11}}{135468}
\approx0.627457948490.
}
\]

The gap is approximately

\[
\boxed{0.001006870546}.
\]

Therefore first-defect counts, outcome counts, and the naive polar-transport inventory are not predictively sufficient for the resolved process.

## 7. Exact predictive rank is only three

The exponential ancestry requirement should not be confused with predictive memory.

For every resolved word `h`, define the subnormalized real density matrix

\[
\tau_h=K_h|c\rangle\langle c|K_h^T.
\]

Because all operators are real, `tau_h` lies in the three-dimensional vector space of real symmetric `2 x 2` matrices. Every future-word probability is a linear functional of `tau_h`. Hence the history-to-future Hankel rank is at most three.

Use prefixes

\[
\epsilon,SS,FF
\]

and suffixes

\[
\epsilon,SF,FF.
\]

The corresponding `3 x 3` probability minor has determinant

\[
\boxed{
\frac{52675}{76527504}
\approx0.000688314622152
\neq0.
}
\]

Therefore

\[
\boxed{
\operatorname{rank}H=3.
}
\]

This is an application of established Hankel-rank/predictive-state theory. The project-specific result is the exact rank-three realization for this closure/defect instrument.

Thus the same process has:

- exponentially many exact ancestry labels;
- a continuous three-dimensional linear predictive state;
- and a linearly growing first-exit power-dilation memory when intermediate outcomes remain unresolved.

## 8. Genesis interpretation

The result separates three ontological choices.

### Unobserved coherent process

A linear number of wandering defect slots can reproduce the finite sequence of powers. The slots are coherent and can later recombine. They are not persistent classical histories.

### Resolved actual histories

If every success/defect event is retained exactly, orthogonal history capacity grows exponentially unless histories are merged or erased.

### Predictive-state ontology

If only future statistics matter, the complete subnormalized predictive state has fixed finite dimension. Detailed ancestry is discarded except insofar as it changes that state.

Genesis Pin must derive which notion is physically operative. Standard dilation theory does not choose among them.

The finite cyclic construction also imports an ordered tail of defect slots. Its shift order is a chronology resource. It therefore demonstrates a capacity architecture but does not derive pre-time order from the event relations themselves.

## 9. Derived versus supplied

### Derived or exactly controlled

- a finite cyclic unitary reproducing `M^n` through depth ten;
- the linear first-exit defect profile and telescoping norm identity;
- exact depth-ten survival weight;
- the depth-ten resolved tree with 1024 positive branches;
- 1024 distinct normalized rays in the finite depth-ten control;
- the `SF`/`FS` insufficiency counterexample;
- exact rank-three Hankel realization;
- the linear-versus-exponential capacity comparison.

### Still supplied or unresolved

- the ordered shift register and its wrap coupling;
- the physical interpretation of defect-slot position without prior time/order;
- a native consumer of the defect profile;
- whether the process remains coherent or actualizes intermediate outcomes;
- an internally accessible representation of the subnormalized predictive scale;
- and a derivation of any safe ancestry compression beyond ordinary future prediction.

## 10. Next target

The next bounded question is now more precise:

> Can the rank-three predictive state be represented as a receiver-accessible event algebra generated by the process itself, without importing the ordered defect shift or an external normalization reference?

Two tests should follow.

1. **Native predictive-state consumer:** derive a future geometry operation that acts directly on `tau_h`, including its scale, from the inherited event algebra.
2. **Order-free defect memory:** replace the supplied linear shift register by an event-generated relational structure and test whether first-exit position can be recovered without an external slot index.

A no-go result would isolate either an internal normalization reference or an ordered memory substrate as the next irreducible Genesis postulate.

## 11. Reproduce

```bash
python -m py_compile \
  shift_history.py \
  verify_shift_history.py \
  test_shift_history.py

python -B verify_shift_history.py \
  | cmp - shift_history_expected.json

pytest -q test_shift_history.py
```

The frozen controls cover finite cyclic unitarity, exact power compression through the horizon, wraparound failure after the horizon, first-exit weights, resolved-tree normalization, finite-depth ray uniqueness, `SF`/`FS` future separation, rank-three Hankel realization, and capacity comparison.

## References

- B. Sz.-Nagy and C. Foias, *Harmonic Analysis of Operators on Hilbert Space*, North-Holland.
- R. G. Douglas and C. Liaw, “A Geometric Approach to Finite Rank Unitary Perturbations,” arXiv:1110.4938.
- C. R. Shalizi and J. P. Crutchfield, “Computational Mechanics: Pattern and Prediction, Structure and Simplicity,” arXiv:cond-mat/9907176.
- B. Balle, P. Panangaden, and D. Precup, “Singular Value Automata and Approximate Minimization,” arXiv:1711.05994.
