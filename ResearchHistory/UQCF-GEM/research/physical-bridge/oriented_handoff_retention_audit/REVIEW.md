# Independent local review: common-transport handoff audit

**Date:** 2026-12-09 (America/Phoenix).  
**Reviewer role:** separate mathematical/code-review agent in this research session. This is not external peer review.  
**Assessment:** PASS for the stated finite-dimensional theorem, exact fixtures, and prospective numerical replication. No native interaction or scientific breakthrough is claimed.  
**Inherited source commit:** `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`.  
**Prospective replication contract:** `3bdb298852406ec680eb0ad461823bf46d3ec2f7`.

## 1. What was independently reviewed

I inspected `audit.py`, `source_manifest.json`, and `results.json`, including the actual source-import path, matrix-order conventions, strict-contraction domain, equality checks, and controls that change the writer, input, contraction, or destination. I independently derived the theorem, reconstructed the sharp qutrit pair, and executed imported archived `defect_handoff.py`, `closure_descent.py`, and `process_phase.py`.

The primary numerical replication has **128 cases**, seed `20261209`, dimensions 2 through 5, and 32 cases per dimension. Singular values are sampled in `[0.15,0.85)`. Its maximum full-state difference is `2.062220843938535e-15`; its maximum reference-formula error is `1.728996578404158e-15`. The exact-source sharp fixture has full-handoff difference `5.701727585675814e-16`. These values are consistent with the proof and the specified `1e-11` gate.

My earlier **250 random controls**, seed `108761`, dimensions 2 through 6, and 50 cases per dimension, were performed **before** the primary replication contract and remain **exploratory**. They are not part of the prospectively registered 128 cases. Their maximum full-state difference was `2.4743587264241827e-15`; maximum formula error `2.3628679556989793e-15`; maximum right-unitary equivariance error `8.782535127431768e-15`.

This review did not expand or repeat the random domain. The portable review script runs the exact/source fixtures and scope counterexample by default; its optional `--include-exploratory-random` flag can reproduce the original exploratory domain. Its current review output explicitly records that those 250 cases were not rerun.

## 2. Mathematical finding

For an invertible contraction with polar form

\[
M=VH,\qquad N=V\sqrt{I-H^2},\qquad W_M=\begin{pmatrix}M\\N\end{pmatrix},
\]

write `T = M M†`. Functional calculus gives

\[
W_M=\begin{pmatrix}\sqrt T\\\sqrt{I-T}\end{pmatrix}V.
\]

It follows that

\[
W_M\frac{I_r}{r}W_M^\dagger
=\frac1r\begin{pmatrix}
T&\sqrt{T(I-T)}\\
\sqrt{T(I-T)}&I-T
\end{pmatrix}.
\]

Thus equality of `M M†` implies equality of the **entire coherent common-transport handoff state**, including its cross-sector blocks, for the maximally mixed active input. The more general identity `W(MR) = W(M) R` holds for unitary `R`; the same output equality follows whenever `R rho R† = rho`.

The matrix product ordering in `audit.py` agrees with the archived primitive closure. The test's reference expression computes the positive square root of `T(I-T)`. This is positive semidefinite because the sampled singular values put the spectrum of `T` strictly inside `(0,1)`. Hermitian symmetrization in the numerical square-root routine removes floating-point antisymmetric residue; it is not a changed mathematical operation.

All future statistics under a fixed common measurement/channel acting solely on identical output states are equal. This universal statement follows from the state identity; it is not inferred from the finite number of probe checks.

## 3. Exact sharp fixture and relational distinction

The inherited active contraction is

\[
M=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix},
\quad
V=\frac1{\sqrt{53}}\begin{pmatrix}7&-2\\2&7\end{pmatrix}.
\]

Reversing the sharp loop and conjugating by `U = 1 direct-sum V` gives

\[
M'=VM^\dagger V^\dagger
=\begin{pmatrix}191/318&-1/53\\-56/159&30/53\end{pmatrix}.
\]

The shared output Gram matrix and normalized active state are

\[
T=\begin{pmatrix}13/36&-2/9\\-2/9&4/9\end{pmatrix},
\qquad
\sigma=\frac1{29}\begin{pmatrix}13&-8\\-8&16\end{pmatrix}.
\]

The record and successor weights are `29/72` and `43/72`. I independently verified these quantities, the distinct products, and the identical full handoff state.

The changed sign of a planar polar or geometric rotation should not alone be called an invariantly different relation: a reflection can conjugate a planar rotation to its inverse. There is, however, an independently verified **exploratory joint-unitary scalar distinction** in the pair consisting of the common final state and the actual penultimate event. For final qutrit state `rho_out = 0 direct-sum sigma`,

\[
\operatorname{Tr}(P_2\rho_{\rm out})=\frac{74}{87},
\qquad
\operatorname{Tr}(UP_1U^\dagger\rho_{\rm out})=\frac{49}{58},
\]

whose difference is `1/174`. These traces are unchanged under a joint unitary change of representation. **The final anchor is the same `P0` in both histories.** The distinction concerns the penultimate event, not the last sharp event. It is additional exploratory analysis, not a preregistered primary scalar.

This establishes that the common output does not determine every relation to its actual earlier event. It does not establish that this earlier event operator is internally retained, that a system must recover it, or that it is needed for future prediction under a fixed law.

## 4. Necessary scope counterexample

The theorem cannot be strengthened to say that equal active outputs imply equal handoff states for every common input. A simple exact counterexample uses

\[
\rho=\begin{pmatrix}4/5&0\\0&1/5\end{pmatrix},
\quad
M_1=I_2/3,
\quad
M_2=\begin{pmatrix}0&-2/3\\1/6&0\end{pmatrix}.
\]

Both matrices are invertible strict contractions, and

\[
M_1\rho M_1^\dagger=M_2\rho M_2^\dagger
=\operatorname{diag}(4/45,1/45).
\]

Their existing common-transport complements are

\[
N_1=\frac{\sqrt8}{3}I_2,
\qquad
N_2=\begin{pmatrix}0&-\sqrt5/3\\\sqrt{35}/6&0\end{pmatrix}.
\]

With `Wj = [Mj; Nj]`, the full output difference satisfies

\[
\|W_1\rho W_1^\dagger-W_2\rho W_2^\dagger\|_F^2
=\frac{1840-64\sqrt{10}-8\sqrt{70}}{2025}>0.
\]

The norm is approximately `0.8807071871202051`. This was checked symbolically and against the imported writer. It preserves the theorem's isotropic-input/right-unitary-stabilizer premise and rejects an otherwise tempting overgeneralization. It is a review control, not a newly derived primitive event history.

## 5. Code issue identified and resolved

The initial code labeled the source-mutation control as a rejected mismatch while checking only that appending a comment changed the hash. I reported this discrepancy. The final code routes both source bytes and deliberately modified bytes through the same `verify_blob` function and catches the expected `ValueError`; it fails explicitly if the modified bytes are accepted. I inspected this correction.

The final code also records the Python version and refuses optimized `python -O` execution, preventing scientific assertion gates from being disabled. No remaining code defect was identified that changes the reported result. The primary domain was rerun by the author after these control changes.

## 6. Remaining scientific limits

- The exact sharp witness uses reversed and conjugated projectors from the general inherited corank-one family. Those rotated projectors are not all members of the original fixed three-projector diagnostic tuple. The family is a premise; their selection and occurrence are not derived.
- The weak-event extension rescales each fixed-length amplitude by a common factor solely to place it in the handoff function's contraction domain. The report correctly identifies this as a diagnostic composition, not an additional primitive law or execution claim.
- The full handoff retains coherence relative to a supplied sector projector: the exact squared commutator is `491/2592`. Therefore it would be wrong to claim that all noncommuting relations disappear. The archived restricted algebra cannot access that cross-sector coherence.
- Equality of these outputs is compatible with sufficient predictive retention. A future response that depends only on the retained state should agree. The result excludes recovery of the tested earlier relation from this writer's output under the stated premises; it does not prove a universal failure of memory or interaction.
- The inspected code accepts the contraction, event tuple, target index, or channel as an argument. Canonical formulas do not by themselves supply a native consumer or autonomous invocation. This audit is confined to the inspected source and is not an exhaustive absence proof for the entire repository.

No additional broad testing is needed for these bounded claims. The next scientific evidence must concern an existing operation that actually carries and consumes a retained operand, with its source and invocation identified.

## 7. Reproduction and reviewed bytes

Run the portable review checks with the pinned source directory:

```bash
python reviewer_math/review_handoff.py --source-dir PATH_TO_PINNED_SOURCES --output reviewer_math/review_results.json
```

The review script verifies the three imported source Git blob hashes before importing them. Add `--include-exploratory-random` only to repeat the separate original exploratory domain.

Reviewed SHA-256 identities:

| File | SHA-256 |
|---|---|
| `audit.py` | `812e024b70af18999686309eb03fa79eebf8c6738532fbde6b934eca62abbba6` |
| `source_manifest.json` | `c15d85bc575e818f3ac61d53005549d048b1b3c109f644696f30dea819d1155d` |
| `results.json` | `fb6afa0c23f8aa5d5df659b751b9447c26d1885173332e8c4c990859afbd4241` |
| `reviewer_math/review_handoff.py` | `e9069b60ff307f8f3f8a781e2c3af6b21a887812f469beb1a984280ed71bcdd2` |

**Final status:** scoped theorem and implementation audit pass; native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`.
