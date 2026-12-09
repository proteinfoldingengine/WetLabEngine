# Branch-weight accessibility, coherent references, and the orthogonal-record boundary

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The subnormalized predictive-state result found that the selected closure word is encoded in

\[
\tau_h=M_h|c\rangle\langle c|M_h^\dagger,
\]

while the normalized branch state

\[
\rho_h=\frac{\tau_h}{\operatorname{Tr}\tau_h}
\]

can erase the scale carrying that code.

This note asks:

> Can a closed realized branch read its own subnormalized weight by a more general branch-local quantum operation, or by retaining a coherent sibling-branch reference?

The answer is sharply bounded.

1. **No branch-local completely positive operation can read the overall scale.** Linearity makes every branch probability and every normalized successor invariant under `tau -> c tau`.
2. **A coherent sibling reference makes the weight globally present but not perfectly readable from one copy.** Distinct weights generally produce nonorthogonal global pure states.
3. **No finite number of identical coherent copies gives exact discrimination when the overlap is nonzero.**
4. **Exact classical readability requires orthogonal physical record states.** Creating those states is the missing record mechanism, not a consequence of normalization alone.

Thus the scale coordinate is mathematically predictive but not an internally exact one-shot observable of the realized branch.

## 2. General completely-positive scale-gauge theorem

Let

\[
\tau\ge0,
\qquad
\operatorname{Tr}\tau>0,
\]

be a subnormalized branch state, and let

\[
\mathcal F_j
\]

be any completely positive trace-nonincreasing branch of a future instrument.

The conditional probability of future outcome `j`, given that the current branch exists, is

\[
\Pr(j\mid\tau)
=
\frac{\operatorname{Tr}\mathcal F_j(\tau)}
{\operatorname{Tr}\tau}.
\]

For every scalar

\[
c>0,
\]

linearity gives

\[
\mathcal F_j(c\tau)=c\mathcal F_j(\tau).
\]

Therefore

\[
\boxed{
\Pr(j\mid c\tau)
=
\Pr(j\mid\tau).
}
\]

The normalized successor is likewise invariant:

\[
\frac{\mathcal F_j(c\tau)}
{\operatorname{Tr}\mathcal F_j(c\tau)}
=
\frac{c\mathcal F_j(\tau)}
{c\operatorname{Tr}\mathcal F_j(\tau)}
=
\boxed{
\frac{\mathcal F_j(\tau)}
{\operatorname{Tr}\mathcal F_j(\tau)}.
}
\]

### Theorem 2.1 — finite adaptive branch-local scale blindness

Any finite adaptive sequence of completely positive branch-local operations has the same conditional outcome probabilities and normalized successor states for `tau` and `c tau`.

### Proof

The one-step result removes the common scale after the first conditioned update. Induct on the future outcome word. `□`

This theorem is standard linear quantum mechanics, not a new general result. Its Genesis relevance is that a subnormalized filtering state can carry information that no operation confined to the normalized branch can recover.

## 3. Exact closure witness

For the reverse closure family,

\[
M_-^nc
=
\left(\frac23\right)^nc.
\]

Hence

\[
\tau_n
=
\left(\frac49\right)^n
|c\rangle\langle c|.
\]

All `tau_n` lie on the same positive ray.

For every branch-local CP experiment,

\[
\boxed{
\tau_n
\sim_{\rm internal}
\tau_m
}
\]

in the sense that all conditioned future statistics agree after normalization.

Yet externally their selected weights are different:

\[
\operatorname{Tr}\tau_n
=
\left(\frac49\right)^n.
\]

Thus exact history decoding from the subnormalized mathematical state does not imply internal branch access to that history.

## 4. Coherent sibling reference

One possible escape is not to actualize and discard the alternative branch. Retain a coherent two-path state

\[
\boxed{
|\Psi_p\rangle
=
\sqrt p\,|0\rangle
+
\sqrt{1-p}\,|1\rangle,
\qquad
0\le p\le1.
}
\]

The weight `p` is now present as a relative amplitude in a normalized global state.

For two values `p` and `q`,

\[
\boxed{
\langle\Psi_p|\Psi_q\rangle
=
\sqrt{pq}
+
\sqrt{(1-p)(1-q)}.
}
\]

For interior values, this overlap is positive. Therefore the two states are not perfectly distinguishable from one copy.

### Exact reverse-history control

Use

\[
p_0=1,
\qquad
p_1=\frac49.
\]

Then

\[
|\Psi_{p_0}\rangle=|0\rangle,
\]

and

\[
|\Psi_{p_1}\rangle
=
\frac23|0\rangle
+
\frac{\sqrt5}{3}|1\rangle.
\]

Their overlap is

\[
\boxed{
\left|\langle\Psi_{p_0}|\Psi_{p_1}\rangle\right|
=
\frac23.
}
\]

For equal priors, the minimum one-copy discrimination error is the Helstrom value

\[
\boxed{
P_{\rm err}^{(1)}
=
\frac12
\left(
1-\sqrt{1-\frac49}
\right)
=
\frac12\left(1-\frac{\sqrt5}{3}\right)
\approx0.127322003750.
}
\]

So a coherent reference makes the scale statistically accessible, but not exactly readable in one shot.

## 5. Finite copies still do not give exact access

For `N` identical copies, the overlap is

\[
\left(\frac23\right)^N.
\]

It remains nonzero for every finite `N`. Consequently,

\[
\boxed{
P_{\rm err}^{(N)}
=
\frac12
\left(
1-\sqrt{1-\left(\frac23\right)^{2N}}
\right)
>0
}
\]

for every finite number of copies.

At ten copies,

\[
\boxed{
P_{\rm err}^{(10)}
\approx7.5187818\times10^{-5}.
}
\]

The weight can be estimated increasingly well from repeated coherent preparations, but exact deterministic access requires an infinite limit or another physical record.

## 6. Orthogonal-record boundary

A set of classical labels is perfectly distinguishable in one shot only when the corresponding quantum record states have mutually orthogonal supports.

Therefore exact storage of `N` distinct history or weight labels requires a record Hilbert space with dimension at least

\[
\boxed{N.}
\]

For example, exact labels for twenty-five distinct reverse-history depths require at least twenty-five orthogonal record states.

This does not mean the active carrier itself must grow by `N`; a separate register or direct-sum center can carry the labels. But that register is precisely additional physical structure.

The alternatives are therefore:

1. **no extra record:** scale is inaccessible inside the normalized branch;
2. **coherent nonorthogonal reference:** scale is statistically/interferometrically accessible but not exactly one-shot readable;
3. **orthogonal history register:** exact accessibility, at the cost of an explicit record degree of freedom;
4. **ensemble or repeated copies:** approximate estimation, not a native single-event record;
5. **nonstandard ontic variable:** exact scale is declared physically real beyond the normalized quantum state.

## 7. Consequence for Genesis Pin

The preceding arithmetic result showed:

\[
\tau_h
\]

can be mathematically history-complete in the selected closure model.

This note shows:

\[
\boxed{
\text{history-complete subnormalized state}
\not\Rightarrow
\text{exact internally readable provenance}.
}
\]

The distinction is not merely epistemic. It follows from the projective normalization structure of branch-local quantum predictions.

If UQCF-GEM requires the system itself to use its branch weight or closure depth to generate the next geometry operation, one of the following must be derived:

- a coherent unactualized sibling structure that later recombines;
- an orthogonal outcome/history register;
- a central archive;
- repeated internal sampling;
- or a new ontic state beyond ordinary normalized quantum mechanics.

Simply pointing to the external subnormalized filter state is insufficient.

## 8. Revised novelty boundary

None of the following is novel in isolation:

- scale invariance under normalization;
- nonorthogonality obstruction to perfect state discrimination;
- Helstrom discrimination bounds;
- orthogonal-state requirements for exact classical records.

The model-specific contribution is their exact alignment with the qutrit closure history:

- `tau_h` has minimal Hankel dimension three;
- `tau_h` injectively encodes the selected word;
- normalized branch operations cannot access the encoding scale;
- a supplied holonomy archive would restore a geometry readout;
- exact restoration requires additional record structure.

The scientific question is now more precise:

> Is the required record structure generated by the Genesis event process, or merely appended to it?

## 9. Next target

The next bounded constructive test should compare two candidate resources.

### Coherent-history route

Retain the forward and reverse closure alternatives coherently and search for an inherited, controller-free recombination that converts their relative amplitude into a later geometry operation.

Required controls:

- no supplied path qubit;
- no externally selected recombination basis;
- no external clock;
- no assumed tensor factor that already labels the alternatives.

### Orthogonal-record route

Derive an outcome register from the event algebra itself and test whether:

- its labels become orthogonal without a supplied measurement apparatus;
- the register remains accessible to a native consumer;
- it does not immediately centralize the active carrier and destroy noncommuting holonomy;
- and its capacity can recur without unbounded growth.

A failure of both routes would identify exact internally readable branch weight as an irreducible additional postulate.

## 10. Reproduce

```bash
python -m py_compile \
  branch_weight_access.py \
  verify_branch_weight_access.py \
  test_branch_weight_access.py

python -B verify_branch_weight_access.py \
  | cmp - branch_weight_access_expected.json

pytest -q test_branch_weight_access.py
```

The frozen controls cover:

- one-step CP scale invariance;
- finite adaptive-sequence scale invariance;
- exact reverse-history weights;
- nonorthogonality of coherent weight states;
- positive finite-copy Helstrom error;
- and the minimum orthogonal-label dimension.

## References

- C. W. Helstrom, *Quantum Detection and Estimation Theory*, Academic Press, 1976.
- A. Barchielli and V. P. Belavkin, “Measurements continuous in time and a posteriori states in quantum mechanics,” arXiv:quant-ph/0512189.
