"""Reproduce R29 capacity and access controls. Run with Python 3, NumPy and SymPy.
Source: WetLabEngine 898e7c0, retained_relational_consequentiality §§79,83–84.
Order z,x,u. Two-record index is first outcome times five plus second.
Integer ranks are exact. Distances and constructed channels are numerical checks.
"""
import numpy as np
from sympy import Matrix
K = [np.kron(np.eye(9, dtype=int), np.array(x).reshape(3, 3)) for x in [[6, 0, 0, 0, 0, 0, 0, 0, 0], [0, 3, 0, 0, 3, 0, 0, 0, 0], [0, 0, 2] * 3, [0, -3, -2, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 3, -2, 0, 0, 4]]]
R = np.eye(27, dtype=int)
R[[21, 5]] = R[[5, 21]]
assert np.array_equal(sum((a.T @ a for a in K)), 36 * np.eye(27))
expected = iter([3, 3, 3, 6, 6, 5, 10, 19])
for r in [np.eye(27, dtype=int), R]:
    for ix in [[3, 22], [4, 21], [3, 4, 21, 22], list(range(27))]:
        M = np.array([(a @ r @ b[:, ix]).T.flatten() for b in K for a in K])
        rank = Matrix(M.tolist()).rank()
        assert rank == next(expected)
        print('input', ix[:4], 'dimension', len(ix), 'rank', rank)
        if ix != [3, 22] or r is not R:
            continue
        N = M.T @ M
        assert not N[:27, 27:].any()
        A, B = (N[:27, :27], N[27:, 27:])
        assert Matrix(A.tolist()).rank() == 1 and Matrix(B.tolist()).rank() == 5
        assert A.trace() == B.trace() == 1296
        print('block ranks', Matrix(A.tolist()).rank(), Matrix(B.tolist()).rank())
        print('traces', A.trace(), B.trace())
        print('char', Matrix(B.tolist()).charpoly().as_expr().factor())
        w, v = np.linalg.eigh(B / 1296)
        C = v[:, -4:] * w[-4:] @ v[:, -4:].T / sum(w[-4:])
        J = N / 2592
        J5 = J.copy()
        J5[27:, 27:] = C / 2
        assert np.allclose(np.trace(J5.reshape(2, 27, 2, 27), axis1=1, axis2=3), np.eye(2) / 2)
        assert np.linalg.eigvalsh(J5).min() > -1e-12
        assert np.linalg.matrix_rank(J5) == 5
        assert abs(sum(abs(np.linalg.eigvalsh(J - J5))) / 2 - w[-5] / 2) < 1e-12
        assert 0.0126 < w[-5] / 2 < 0.0127
        print('new rank, distance, lower bound', np.linalg.matrix_rank(J5), sum(abs(np.linalg.eigvalsh(J - J5))) / 2, w[-5] / 2)
        V = M.reshape(5, 5, 2, 27) / 36
        for phase in [0, 0.38, 1.9, np.pi]:
            X = V[:, :, 0, :] + np.exp(1j * phase) * V[:, :, 1, :]
            rho = X.reshape(25, 27) @ X.reshape(25, 27).conj().T / 2
            if phase == 0:
                start = rho
            diff = (rho - start).reshape(5, 5, 5, 5)
            for j in [0, 1]:
                assert np.allclose(np.trace(diff, axis1=j, axis2=j + 2), 0)
            assert np.isclose(sum(abs(np.linalg.eigvalsh(rho - start))) / 2, abs(np.sin(phase / 2)) / 3)

        # Joint record recoding leaves the reduced channel unchanged.
        T = V[:, :, 0, :].reshape(25, 27) @ V[:, :, 1, :].reshape(25, 27).T
        b = 3 * T[0]
        a = np.eye(25)[1]
        u = (b - a) / np.sqrt(2)
        H = np.eye(25) - 2 * np.outer(u, u)
        assert np.allclose(H @ H, np.eye(25)) and np.allclose(H @ T @ H, np.outer(np.eye(25)[0], a) / 3)
        assert np.allclose((H @ M).T @ (H @ M), N)
        for phase in [0, 0.38, 1.9, np.pi]:
            X = H @ (V[:, :, 0, :] + np.exp(1j * phase) * V[:, :, 1, :]).reshape(25, 27)
            rho = X @ X.conj().T / 2
            if phase == 0:
                start = rho
            diff = (rho - start).reshape(5, 5, 5, 5)
            assert np.allclose(np.trace(diff, axis1=1, axis2=3), 0)
            assert np.isclose(sum(abs(np.linalg.eigvalsh(np.trace(diff, axis1=0, axis2=2)))) / 2, abs(np.sin(phase / 2)) / 3)
print('PASS')
