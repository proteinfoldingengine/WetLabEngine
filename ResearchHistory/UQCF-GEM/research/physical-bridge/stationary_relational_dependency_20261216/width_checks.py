"""Fixed-spectrum tests on the tensor product of two marginal supports.

Run with Python 3 and NumPy. P_s always denotes a whole spectral projector.
The auxiliary probabilities p parameterize matrices, not physical occupations.
"""
import numpy as np


R = 51 / 67
TOL = 2e-9
SEED = 2026121708
MAGIC = np.array([[1, 1j, 0, 0], [0, 0, 1, 1j],
                  [0, 0, 1, -1j], [-1, 1j, 0, 0]]) / np.sqrt(2)


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def near(x, y, label):
    err = np.max(abs(np.asarray(x) - y))
    check(err < TOL, (label, err))


def local(H):
    T = H.reshape(2, 2, 2, 2)
    return np.array([T.trace(axis1=1, axis2=3), T.trace(axis1=0, axis2=2)])


def analyze(H, w, r):
    """Descending w includes multiplicities. Return unnormalized gaps."""
    near(H, H.conj().T, 'Hermitian')
    near(H.trace(), 1, 'trace')
    b, a = (1 + r) / 2, (1 - r) / 2
    near(local(H), [np.diag([b, a]), np.diag([a, b])], 'marginals')
    vals, U = np.linalg.eigh(H)
    near(vals[::-1], w, 'spectrum')
    check(vals[0] >= -TOL, 'positive semidefinite')
    U = U[:, ::-1]
    bands = np.split(np.arange(4), np.flatnonzero(abs(np.diff(vals[::-1])) > 1e-10) + 1)
    projectors = [U[:, s] @ U[:, s].conj().T for s in bands]
    gaps = np.array([np.diff(np.linalg.eigvalsh(local(P)), axis=1)[:, 0]
                     for P in projectors])
    near(gaps[:, 0], gaps[:, 1], 'both sides')
    g = gaps[:, 0]
    check(np.all(g <= 1 + TOL), 'projector upper bound')
    if len(bands[0]) == 1:
        check(r*r <= (w[0]*g[0])**2 + (1-w[0])**2 + TOL, 'largest ray bound')
        if r > .5:
            alpha, beta = w[:2]
            lower = r*(r-beta)/(alpha*(alpha-beta))
            check(g[0]**2 >= lower-TOL and lower>=r*r-TOL, 'largest ray bound')
            check(g[0] >= r-TOL, 'largest ray is strong')
    return g


def aligned(w, r):
    d, z = (w[1] + w[2])/2, (w[1] - w[2])/2
    k = np.sqrt(max((w[0]-w[3])**2 - r*r, 0))/2
    H = np.diag([d, (1+r)/2-d, (1-r)/2-d, d])
    H[0, 3] = H[3, 0] = z
    H[1, 2] = H[2, 1] = k
    return H


def masses(roots, r, q):
    """Solve Var(lambda)=r^2/4 for p=(1-t,t*q); q sums to one."""
    delta = roots[0] - roots[1:]
    A, B = q @ (delta**2), q @ delta
    discriminant = A*A - r*r*B*B
    check(discriminant > 0, 'strict variance feasibility')
    t = r*r / (2*(A + np.sqrt(discriminant)))
    p = np.r_[1-t, t*q]
    check(np.min(p) >= 0, 'nonnegative masses')
    near(p.sum(), 1, 'mass sum')
    return p


def construct(w, r, q):
    """One component per distinct eigenvalue suffices, even for repeats."""
    indices = np.r_[0, np.where(np.diff(w) != 0)[0] + 1]
    p = masses(w[indices], r, np.asarray(q))
    v = np.zeros(4)
    v[indices] = np.sqrt(p)
    u = 2*(w - (v*v) @ w)*v/r
    near([v @ u, u @ u], [0, 1], 'variance identity')
    complement = np.linalg.qr(np.column_stack((v, u)), mode='complete')[0][:, 2:]
    O = np.column_stack((complement, v, u))
    V = np.eye(4) + (1j-1)*np.outer(v, v)
    U = MAGIC @ O.T @ V
    near(U.conj().T @ U, np.eye(4), 'unitary')
    H = (U*w) @ U.conj().T
    g = analyze(H, w, r)
    near(g, 2*np.sqrt(p*(1-p)), 'whole-projector gap formula')
    return H, g


def weak(g, r):
    return (g > TOL) & (g < r-TOL)


def sweep():
    rng = np.random.default_rng(SEED)
    patterns = [(1, 1, 1, 1), (1, 2, 1), (2, 1, 1), (1, 1, 2),
                (1, 3), (3, 1), (2, 2)]
    cases = examples = 0
    for counts in patterns:
        n = len(counts)
        for trial in range(48):
            roots = np.cumsum(rng.uniform(.2, 1, n))[::-1]
            if trial % 2 == 0:
                roots -= roots[-1]
            roots /= roots @ counts
            w = np.repeat(roots, counts)
            width = w[0] - w[-1]
            for r in [width, width*rng.uniform(.2, .995)]:
                if r >= 1:
                    continue
                g = analyze(aligned(w, r), w, r)
                check(np.sum(g > TOL) == 2 and not weak(g, r).any(), 'aligned')
                near(g[[0, -1]], [r/width]*2, 'endpoint gaps')
                cases += 1
                if n >= 3 and width > r:
                    eta = 0.001*(1-r/width)
                    q = np.r_[np.full(n-2, eta/(n-2)), 1-eta]
                    _, g = construct(w, r, q)
                    check(np.all(weak(g[1:-1], r)), 'weak at every interior level')
                    examples += 1
    print('Random spectra including repeats and kernels: '
          f'{cases} aligned controls, {examples} weak constructions: PASS')


def matched_counts():
    w = np.array([.87, .07, .04, .02])
    print('Common descending spectrum', w)
    for k, q in enumerate([[0, 0, 1], [.05, 0, .95], [0, .5, .5], [1/3]*3]):
        _, g = construct(w, R, q)
        check(weak(g, R).sum() == k, 'number of weak rays')
        print(f'{k} weak, gaps', np.round(g, 8))


def held_diagonal():
    """Hold the earlier matched triple's spectrum and all four diagonal entries."""
    d, e = (1-R)/4, .01
    h = 2*e*e / (np.hypot(R, 2*e) + R)
    w = np.array([d+R+h, d+e, d-h, d-e])
    # Zero of this expression fixes trace on span(01,10) at w[0]+w[2].
    coeff = (w[:, None]-w)**2 * (w[:, None]+w-w[0]-w[2])
    coeff[0, 2] = coeff[2, 0] = 0  # Exactly zero algebraically.
    print('Earlier matched triple with the same diagonal and spectrum')
    for eps in [.001, .00001, .0000001]:
        def proportions(x):
            return np.array([eps, 1-eps-x, x])

        def residual(x):
            p = masses(w, R, proportions(x))
            return p @ coeff @ p

        lo, hi = 0., 2*eps
        check(residual(lo) > 0 > residual(hi), 'bracket')
        for _ in range(64):
            x = (lo+hi)/2
            if residual(x) > 0:
                lo = x
            else:
                hi = x
        H, g = construct(w, R, proportions((lo+hi)/2))
        near(np.diag(H), [d, d+R, d, d], 'joint diagonal')
        check(np.array_equal(weak(g, R), [False, True, False, True]), 'two weak')
        print(f'eps={eps:g} gaps', np.round(g, 8))


def general():
    """Check the top-ray bound beyond the spin-flip family."""
    rng = np.random.default_rng(SEED + 1)
    X = np.array([[0., 1.], [1., 0.]])
    Z = np.diag([1., -1.])
    pauli = (X, 1j*X@Z, Z)
    basis = np.array([np.kron(L, M) for L in pauli for M in pauli])
    b, a = (1+R)/2, (1-R)/2
    pi = np.kron(np.diag([b, a]), np.diag([a, b]))
    W = np.diag(1/np.sqrt(pi.diagonal()))
    for i in range(128):
        T = np.einsum('i,ijk->jk', rng.normal(size=9), basis)
        H = pi - T*(1 if i % 2 else .75)/np.linalg.eigvalsh(W@T@W)[0]
        analyze(H, np.linalg.eigvalsh(H)[::-1], R)
    print('128 additional fixed-marginal matrices, including 64 boundary cases: PASS')


if __name__ == '__main__':
    print(f'seed={SEED} tolerance={TOL:g} eigenvalue grouping=1e-10')
    sweep()
    matched_counts()
    held_diagonal()
    general()
    print('PASS')
