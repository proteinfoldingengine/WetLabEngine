"""Coordinator's numerical stress test. Run with OPENBLAS_NUM_THREADS=1.
No tolerance or baseline is passed to the division rule. Numerical tolerances
below only check the solver and replay. Use verify.py for exact algebra.
"""
import numpy as np
from scipy.optimize import nnls
from scipy.spatial.transform import Rotation

if not __debug__:
    raise RuntimeError("Replay requires assertions.")

pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def rays(orthogonal):
    w = np.exp(2j*np.pi/3)
    R = np.diag([1, w])
    T = np.array([[1, np.sqrt(2)], [np.sqrt(2), -1]]) / np.sqrt(3)
    frames = [np.eye(2), T, R@T, R@R@T]
    zero, one = np.eye(2)
    return np.stack([(np.sqrt(3)*np.kron(U[:, 0], zero) +
                      w**k*np.kron(U[:, orthogonal], one))/2
                     for U in frames for k in range(3)], axis=1)


def solve(V):
    # Nearest nonnegative combination to I. On any mixture ray cM, the best
    # c is 1/Tr(M^2), giving squared error 4 - 1/Tr(M^2). Normalize afterwards.
    P = np.einsum('in,jn->ijn', V, V.conj())
    design = P.reshape(16, -1)
    rhs = np.eye(4).ravel()
    x = nnls(np.vstack([design.real, design.imag]), np.r_[rhs, rhs*0], maxiter=200)[0]
    M = np.einsum('ijn,n->ij', P, x/x.sum())
    MV = M@V
    a = np.sum(V.conj()*MV, axis=0).real
    assert np.min(a) >= np.vdot(M, M).real - 5e-11
    values, frames = np.linalg.eigh(M)
    assert values[2] > values[1]
    high, low = frames[:, 2:], frames[:, :2]

    def coords(W):
        return np.einsum('in,aij,jn->an', W.conj(), pauli, W).real / np.sqrt(2)
    K = coords(low.conj().T@V) @ coords(high.conj().T@V).T / V.shape[1]
    left, sv, right = np.linalg.svd(K)
    assert sv[-1] > 0
    polar = left@right
    O = np.sign(np.linalg.det(polar))*polar
    assert abs(abs(np.trace(O.T@K)) - sv.sum()) < 1e-12
    q = Rotation.from_matrix(O).as_quat()
    L = np.eye(2)*q[3] - 1j*np.einsum('i,ijk->jk', q[:3], pauli)
    assert np.max(abs(coords(L)-O@coords(np.eye(2)))) < 1e-12
    for j in range(3):
        assert np.max(abs(L@pauli[j]@L.conj().T - np.einsum('i,ijk->jk', O[:, j], pauli))) < 1e-12

    # Materialize common block algebra C and compute its actual partial traces.
    U = np.column_stack((high, low@L))
    assert np.max(abs(U.conj().T@U-np.eye(4))) < 1e-12
    t = MV - V*a
    t /= np.linalg.norm(t, axis=0)
    def marginal(W):
        blocks = (U.conj().T@W).reshape(2, 2, -1)
        return np.einsum('ain,bin->nab', blocks, blocks.conj())
    X = marginal((V+t)/np.sqrt(2)) - marginal((V-t)/np.sqrt(2))
    distances = np.abs(np.linalg.eigvalsh(X)).sum(axis=1)/2
    witness = X[:, 0, 0].real
    assert (distances >= witness - 1e-12).all()
    assert (witness > 0).all()
    # Orthogonal projection onto C in Hilbert-Schmidt operator space.
    basis = np.array([(U@np.kron(A, np.eye(2))@U.conj().T).ravel()/2
                      for A in [np.eye(2), *pauli]]).T
    return basis@basis.conj().T, distances, witness, sv[-1]


def equivariance(V, fit, D, witness, least):
    # Independent changes of phases, a permutation and a joint basis change.
    perm = [8, 2, 3, 7, 0, 4, 9, 6, 1, 11, 5, 10]
    phases = np.exp(2j*np.pi*np.arange(12)/13)
    Q = np.fft.fft(np.eye(4), norm='ortho')
    alternate = Q @ (V[:, perm] * phases)
    alt, d2, witness2, s2 = solve(alternate)
    ad = np.kron(Q, Q.conj())
    assert abs(s2-least) < 1e-8
    assert np.max(abs(alt-ad@fit@ad.conj().T)) < 1e-8
    assert np.max(abs(d2-D[perm])) < 1e-8
    assert np.max(abs(witness2-witness[perm])) < 1e-8


def experiment():
    rng = np.random.default_rng(24122026)
    print("family  delta  sets  min_D  min_witness  min_singular  max_projector_change")
    for j, label in enumerate(["equal", "orthogonal"]):
        V = rays(j)
        old, D, witness, sigma = solve(V)
        assert np.allclose(D, [1, np.sqrt(3)/2][j], atol=1e-12, rtol=0)
        assert np.allclose(witness, np.sqrt(3)/2, atol=1e-12, rtol=0)
        assert abs(sigma-1/32) < 1e-12
        for delta in [1e-6, 1e-4, 1e-2, 1e-1]:
            sample = []
            for _ in range(64):
                W = rng.normal(size=V.shape) + 1j*rng.normal(size=V.shape)
                W -= V*np.sum(V.conj()*W, axis=0)
                W /= np.linalg.norm(W, axis=0)
                changed = np.sqrt(1-delta**2)*V + delta*W
                fit, D, witness, sigma = solve(changed)
                equivariance(changed, fit, D, witness, sigma)
                if delta == 1e-6:
                    assert min(witness) > .85
                sample.append([min(D), min(witness), sigma,
                               np.linalg.norm(fit-old, ord=2)])
            a = np.array(sample)
            print(label, f"{delta:g}", len(sample), *(f"{v:.8f}" for v in
                  [*a[:, :3].min(axis=0), a[:, 3].max()]))


if __name__ == "__main__":
    experiment()
