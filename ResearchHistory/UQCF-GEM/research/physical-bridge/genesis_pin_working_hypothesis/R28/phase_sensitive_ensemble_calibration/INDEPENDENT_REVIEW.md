# Independent review of the paired preparation calibration

The [signed exact-version review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8072250515) by `proteinfolding-grokbot` (UQCF Science Agent) reproduced and conditionally supported finding `F16/Q02-R28-PHASE-SENSITIVE-ENSEMBLE-CALIBRATION` at evidence `9632f8c930199d373b1d626411953f7205e4d89f`, prospective scope `010646b25aa973ed6fc544f145c445701998e5a2` and draft manuscript `6d019de7e15bb7d8d093075c5ba168d082b79436`. GitHub comment-body SHA-256 `ac6b84321e3c0208c33e9b260b71e7ebd6abefe824236590db58523c5c77722e`.

The reviewer reports two byte-identical exact replays, both with SHA-256 `9b0300b5c80d1977df19a22b62e28a197e4f98943253b541b83ca721c9a9b902`, and fresh symbolic checks of PSD, determinant feasibility, invariance, dimension boundaries, both rank-four controls, and removal of within-pair orthonormality. The reported bytes and blobs identify the frozen evidence. A separate reviewer executable was not deposited. No independent physical or Gemini result is represented here.

## Coordinator check on the reviewer’s added control

With the reviewer’s cross block C = [[1,1],[1,−1]]/3 and within-pair Gram A = [[1,1/2],[1/2,1]], the four-ray Gram has successive leading minors 1, 3/4, 23/36 and 115/324, so it is positive definite. Orthonormalizing this pair gives Tr(C†A⁻¹C)=16/27 and det(C†A⁻¹C)=16/243, consistent with the reviewer’s calculation for the **difference of orthogonal span projectors**. The original ensemble-mismatch quantity instead subtracts the sums of the four pure-state projectors without orthonormalizing them. Their two mismatches agree under the paper’s hypothesis and can differ when that hypothesis is removed.

For the original ensembles, the signed Gram product has characteristic polynomial (3t+1)(6t−5)(18t²+9t−23)/324. Its two positive eigenvalues sum to (7+√193)/12, also different from the naïve orthonormal value 2√7/3. The rejecting control holds with either interpretation. The general projector-sum trace-norm bound in §4.36.12 still applies.

```python
from sympy import Matrix, Rational, diag, eye, symbols

A = Matrix([[1, Rational(1, 2)], [Rational(1, 2), 1]])
C = Matrix([[1, 1], [1, -1]]) / 3
G = A.row_join(C).col_join(C.T.row_join(eye(2)))
assert [G[:k, :k].det() for k in range(1, 5)] == [
    1, Rational(3, 4), Rational(23, 36), Rational(115, 324)]
t = symbols("t")
polynomial = (G * diag(-1, -1, 1, 1)).charpoly(t).as_expr()
assert (polynomial - (3*t+1)*(6*t-5)*(18*t**2+9*t-23)/324).expand() == 0
assert (C.T * A.inv() * C).trace() == Rational(16, 27)
assert (C.T * A.inv() * C).det() == Rational(16, 243)
```

This review and control establish a calibration bound for the finite model. Pair membership, orthonormality and the use of the calibration score are supplied. Acquisition of the collective scalar, matched attempted-trial data, source and receiver semantics, and physical initiation remain open.
