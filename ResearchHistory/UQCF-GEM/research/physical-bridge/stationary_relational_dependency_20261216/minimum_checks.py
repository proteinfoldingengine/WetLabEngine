"""Finite controls for MINIMUM.md. Python 3 and NumPy only."""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from math import sqrt
import numpy as np

seed, tol = 16122701, 1e-10
rng = np.random.default_rng(seed)
err = []
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
I = np.eye(2)
basis = np.array([np.kron(i, j) for i in (X, Y, Z) for j in (X, Y, Z)])


def check(tag, actual, expected=0):
    r = float(np.max(abs(np.asarray(actual)-expected)))
    if not np.isfinite(r) or r > tol:
        raise AssertionError((tag, r))
    err.append(r)


def require(tag, ok):
    if not ok:
        raise AssertionError(tag)


def vec(v):
    return np.outer(v, np.conj(v))


def D(rho, sigma):
    return np.sum(abs(np.linalg.eigvalsh(rho-sigma)))/2


def pt(rho):
    return rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def valid(rho, a, b):
    check("Hermitian", rho, rho.conj().T)
    require("positivity", np.linalg.eigvalsh(rho)[0] >= -tol)
    t = rho.reshape(2, 2, 2, 2)
    check("left", np.trace(t, axis1=1, axis2=3), np.diag([1-a, a]))
    check("right", np.trace(t, axis1=0, axis2=2), np.diag([1-b, b]))


def state(a, b, delta=0., z=0., w=0.):
    m = np.diag([1-a-b+delta, b-delta, a-delta, delta]).astype(complex)
    m[1, 2], m[2, 1] = z, np.conj(z)
    m[0, 3], m[3, 0] = w, np.conj(w)
    valid(m, a, b)
    return m


def partial(rho, g, k):
    def blocks(x):
        return np.diag([1., sqrt(x)]), np.array([[0, sqrt(1-x)], [0, 0]])
    out = np.zeros((4, 4), complex)
    for A in blocks(g):
        for B in blocks(k):
            L = np.kron(A, B)
            out += L @ rho @ L.T
    return out


def sweep(a, n):
    b = 1-a
    u = a*b
    R = 2*u*u/(a*a+b*b)
    pi = state(a, b, u)
    inv = np.diag(np.diag(pi).real**(-.5))
    if a < .5:
        x = (a*a+R/2)/2
        ent = state(a, b, u+x, w=x)
        check("entanglement distance", D(pi, ent), 2*x)
        require("NPT outside", np.linalg.eigvalsh(pt(ent))[0] < 0)
    for _ in range(n):
        d = np.einsum("i,ijk->jk", rng.normal(size=9), basis)
        rho = pi - d/np.linalg.eigvalsh(inv @ d @ inv)[0]
        valid(rho, a, b)
        check("singular", np.linalg.eigvalsh(rho)[0])
        dist = D(pi, rho)
        require("support radius", dist >= R-tol)
        ball = pi+(R/dist)*(rho-pi)
        valid(ball, a, b)
        require("PPT on closed ball", np.linalg.eigvalsh(pt(ball))[0] >= -tol)
    print(f"a={a:.8f}, singular directions and boundary PPT checks {n}, R={R:.9f}")


def cut():
    a, b = 8/67, 59/67
    u = a*b
    d = u*u/(a*a+b*b)
    pi = state(a, b, u)
    r3 = state(a, b, u+d, d)
    check("radius", D(pi, r3), 2*d)
    check("rank-three endpoint", np.linalg.eigvalsh(r3)[0])
    mixed = state(a, b)
    theta, phi, lam = .23, 1.97, .013
    pure = lambda t: state(a, b, z=sqrt(u)*np.exp(-1j*t))
    U, V = pure(theta), pure(phi)
    UD = np.kron(np.diag([1., np.exp(1j*(phi-theta))]), I)
    check("one rephasing", UD @ U @ UD.conj().T, V)
    check("common rephasing", D(UD @ U @ UD.conj().T, UD @ V @ UD.conj().T), D(U, V))
    check("phase distance", D(U, V), 2*sqrt(u)*abs(np.sin((phi-theta)/2)))
    check("distance to product", D(U, pi), u+sqrt(u))
    weights = np.arange(1., 34)**2/12529
    count = 0
    for p in weights[:16]:
        for q in weights[16:]:
            g, k = p/a, q/b
            m = p+q
            A, B, C, F, G = [partial(x, g, k) for x in (U, V, r3, pi, mixed)]
            for T, rank in [(A, 2), (B, 2), (C, 4), (F, 4), (G, 3)]:
                valid(T, p, q)
                require("site ranks", np.linalg.matrix_rank(T, tol=1e-12) == rank)
            for T, W, phase in [(A, B, theta), (B, A, phi)]:
                w = np.array([0, sqrt(p), -np.exp(1j*phase)*sqrt(q), 0])/sqrt(m)
                check("zero", T @ w)
                require("other allowed", np.vdot(w, W @ w).real > 0)
                check("positive contrast", np.vdot(w, W @ w), g*k*D(U, V)**2/m)
                check("determinant", abs(np.linalg.det(w.reshape(2, 2))), sqrt(p*q)/m)
                check("shared null", W[:, 3])
                require("one-way", np.vdot(w, G @ w).real > 0)
                S = (1-lam)*T+lam*F
                require("mixing removes zeros", np.linalg.eigvalsh(S)[0] > 0)
                check("filled", np.vdot(w, S @ w), lam*p*q*(2-m)/m)
            count += 1
    print(f"Cross pairs {count}, phase, rank-three, one-way, rephasing and admixture controls")


def small():
    # Build five-site states directly and trace out all but two sites.
    def embed(w):
        V = np.zeros((2**len(w), 2))
        V[0, 0] = 1
        for i, p in enumerate(w):
            V[2**(len(w)-i-1), 1] = sqrt(p/sum(w))
        return V
    count = 0
    for mean in [1., .8]:
        n = mean*np.arange(1., 6)**2/55
        a, b = sum(n[:2]), sum(n[2:])
        V = np.kron(embed(n[:2]), embed(n[2:]))
        for theta in np.arange(12)*np.pi/6:
            rho = state(a, b, z=sqrt(a*b)*np.exp(-1j*theta))
            check("purity at varied mean", np.trace(rho @ rho), mean**2+(1-mean)**2)
            full = (V @ rho @ V.T).reshape([2]*10)
            for i in range(2):
                for j in range(2, 5):
                    order = [i, j]+[h for h in range(5) if h not in (i, j)]
                    tensor = full.transpose(order+[h+5 for h in order]).reshape(4, 8, 4, 8)
                    pair = np.trace(tensor, axis1=1, axis2=3)
                    check("direct", pair, partial(rho, n[i]/a, n[j]/b))
                    require("same pair rank", np.linalg.matrix_rank(pair, tol=1e-12) == 2)
                    count += 1
    print(f"Direct partial traces {count}, total means 1 and 0.8")


if __name__ == "__main__":
    print(f"seed={seed}, tolerance={tol:g}")
    for a in [1/50, 8/67, 2/7, 9/20, 1/2]:
        sweep(a, 256)
    cut()
    small()
    print(f"Maximum absolute residual {max(err):.3g}")
    print("PASS")
