# Saved-matrix diagnosis of the singular Julia endpoint failure

## Status and permitted scope

This is a **post-failure diagnostic on a saved snapshot**, performed after the frozen source replay failed its numerical gate. It is not an additional scientific parameter case, a rerun of the archived source, or an implemented fix.

The sole numerical scientific input was `results.json["julia_certificates"]["J:g=1"]["unitary"]`, an 18x18 matrix already saved by the diagnostic collection. The input snapshot SHA256 is `bbbf052bad702b34c06c39d1df1cf0c441f34542b99119a4a4c8f4765f2ba610`.

`diagnose_saved_julia.py` reproduces these calculations without importing any archived scientific module. `numerical_diagnosis.json` and `numerical_diagnosis.log` preserve the output. The archived source gate remains **RED**. The paired-SVD alternative below is a paper-only, untested proposal.

## 1. Block extraction and the failed identity

The saved matrix has the Julia form

\[
U=\begin{pmatrix}M&D_{\rm out}\\D_{\rm in}&-M^\dagger\end{pmatrix}.
\]

The saved defects are exactly Hermitian at the recorded floating-point values, and the bottom-right block is exactly `-M.conj().T`. Three identities are needed for unitarity:

\[
D_{\rm in}^2=I-M^\dagger M,\qquad
D_{\rm out}^2=I-MM^\dagger,\qquad
D_{\rm out}M=MD_{\rm in}.
\]

The observed Frobenius norms are:

| Saved-matrix diagnostic | Value |
| --- | ---: |
| Input defect square residual | `0.0` |
| Output defect square residual | `9.947464308101407e-16` |
| Intertwining residual `D_out M - M D_in` | `4.364449140029383e-09` |
| Right unitarity residual `U†U-I` | `6.172263166117231e-09` |
| Left unitarity residual `UU†-I` | `6.172263138527835e-09` |

Thus the individually accurate squares do not certify an accurate Julia unitary. The dominant failure is the relationship between the two independently calculated positive roots.

For Hermitian defects and the displayed block form, exact arithmetic gives

\[
\|U^\dagger U-I\|_F^2
=\|D_{\rm in}^2-(I-M^\dagger M)\|_F^2
+\|D_{\rm out}^2-(I-MM^\dagger)\|_F^2
+2\|D_{\rm out}M-MD_{\rm in}\|_F^2.
\]

Evaluating the right side from the saved blocks predicts a residual of `6.172263166117225e-09`, differing from the directly recomputed right-unitarity norm by only `6.617444900424222e-24`. The intertwining term accounts for `0.9999999999999739` of this squared block residual. This quantitatively identifies the failed gate; it is not merely a proposed explanation based on the error scale.

## 2. Endpoint spectra explain the amplification

At the exact partial-isometry endpoint `M=J`, three eigenvalues of each positive defect are zero and six are one. The saved floating-point input and output defect matrices have the following three small eigenvalues:

| Defect | Three small eigenvalues |
| --- | --- |
| `D_in` | `1.4901161193847656e-08`, `1.4901161193847656e-08`, `1.4901161193847656e-08` |
| `D_out` | `1.0536712058417663e-08`, `1.4901161193847656e-08`, `1.4901161193847656e-08` |

The remaining six eigenvalues are one to ordinary floating-point accuracy. The corresponding matrices `I-M†M` and `I-MM†`, recomputed from the saved M block, have small eigenvalues:

- input: three copies of `2.220446049250313e-16`;
- output: `1.1102230246251564e-16`, followed by two copies of `2.220446049250313e-16`.

The archive's `julia_recurrence.defect_operators()` independently diagonalizes these two matrices. Its square-root helper clips negative eigenvalues but retains small positive ones. Taking their square roots amplifies near-zero discrepancies to order `1e-08`. One of the shared endpoint amplitudes consequently differs between the two independently constructed roots. The measured intertwining residual records the effect of that difference on M.

The same source pattern appears in the cyclic shift builder, where `defect_operator()` and `_adjoint_defect_operator()` independently calculate the two roots. This diagnosis directly quantifies only the saved Julia `J:g=1` matrix; it does not replace a separate analysis of any other recorded failure.

## 3. Paper-only proposal: calculate both defects from one SVD

For a square contraction, write

\[
M=L\Sigma R^\dagger,\qquad d=\sqrt{I-\Sigma^2}.
\]

Use the same diagonal d in both positive defects:

\[
D_{\rm in}=RdR^\dagger,\qquad D_{\rm out}=LdL^\dagger.
\]

This is mathematically the same Julia formula, including at singular M. It couples the positive roots through the same singular values. The intertwining identity follows from `d Sigma = Sigma d`; equivalently,

\[
U=\operatorname{diag}(L,R)
\begin{pmatrix}\Sigma&d\\d&-\Sigma\end{pmatrix}
\operatorname{diag}(R^\dagger,L^\dagger).
\]

A candidate implementation would obtain `left, singular, right_h` in one SVD, form shared gaps `(1-singular)*(1+singular)`, retain the existing rejection of significant negative gaps, and use the shared square-root vector in both reconstructed defects. No such implementation was executed or inserted into the archived source for this report.

### Limits of that proposal

The shared construction is expected to improve Julia unitarity in a backward-error sense. It does **not** automatically make each defect agree with its ideal endpoint projector to an `O(epsilon)` matrix norm. A singular value slightly below one still generates a positive defect amplitude of order `sqrt(epsilon)`. Tight direct comparisons of a numerical defect to an exact endpoint projector may therefore remain sensitive even when paired unitarity improves.

No singular value should be snapped to one solely to turn an existing gate green. Any endpoint recognition, input projection or snapping rule would need explicit analytical justification and a separately recorded implementation/validation scope. Degenerate singular vectors themselves do not introduce a new physical orientation: the exact positive defects depend only on the spectral function, which is constant on each exactly degenerate singular subspace.

## 4. Consequence for the present result

The saved numerical failure is localized and quantitatively explained by independent square-root errors at a singular endpoint. The underlying exact Julia block identities remain the relevant mathematical comparison. This report does not claim the implementation is repaired, the source campaign is now green, or the archived operations have gained native resource access or initiation.
