"""Finite checks for PRESERVATION.md. All states share both group marginals.
Basis 00,01,10,11. No physical state preparation or measurement is simulated.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from math import sqrt
from fractions import Fraction
import numpy as np

seed = 16122700
rng = np.random.default_rng(seed)
tol = 1e-10
errors = []
I = np.eye(2)
J = np.eye(4)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
kron = np.kron
pauli = [X, Y, Z]
basis = np.array([kron(u, v) for u in pauli for v in pauli])
K = (kron(Z, I) - kron(I, Z)) / 2
P = K @ K
S = kron(Y, Y)


def check(label, x, y=0):
    e = float(np.max(np.abs(np.asarray(x)-y)))
    if not np.isfinite(e) or e > tol:
        raise AssertionError((label, e))
    errors.append(e)


def upper(label, x, y):
    check(label, max(float(x-y), 0.0))


def outer(v):
    return np.outer(v, np.conj(v))


def expect(m, rho):
    return np.trace(m @ rho).real


def norm(difference):
    return np.sum(np.abs(np.linalg.eigvalsh(difference))) / 2


def marginals(rho):
    t = rho.reshape(2, 2, 2, 2)
    return np.trace(t, axis1=1, axis2=3), np.trace(t, axis1=0, axis2=2)


def product(a):
    return kron(np.diag([1-a, a]), np.diag([a, 1-a]))


def valid(rho, a):
    check("Hermitian", rho, rho.conj().T)
    upper("PSD", 0, np.linalg.eigvalsh(rho)[0])
    left, right = marginals(rho)
    check("left", left, np.diag([1-a, a]))
    check("right", right, np.diag([a, 1-a]))
    upper("radius from fixed product", norm(rho-product(a)),
          a*(1-a) + sqrt(a*(1-a)))


def sharp(a, phase=1):
    return outer([0, sqrt(1-a), phase*sqrt(a), 0])


def aligned_mixture(a, sign, phi=0):
    # Two explicit convex combinations of product states.
    v = lambda k: [sqrt(1-a), k*sqrt(a)*np.exp(1j*phi)]
    w = lambda k: [k*sqrt(a)*np.exp(-1j*phi), sqrt(1-a)]
    return sum(outer(kron(v(k), w(k*sign))) for k in (1, -1)) / 2


def random_extension(pi, edge):
    # A line through the product in a random zero-marginal direction.
    d = np.einsum("i,ijk->jk", rng.normal(size=9), basis)
    inv = np.diag(1/np.sqrt(np.diag(pi)))
    scale = -np.linalg.eigvalsh(inv @ d @ inv)[0]
    return pi + (1 if edge else rng.uniform()) * d / scale


def examine(u, v, a):
    for x in (u, v):
        valid(x, a)
    e, vectors = np.linalg.eigh(u-v)
    d = np.sum(abs(e))/2
    # Compute sign with a common +1 assignment on the numerical kernel.
    H = (vectors * np.where(e < -1e-12, -1., 1.)) @ vectors.conj().T
    check("involution", H @ H, J)
    check("even sign", S @ H.conj() @ S, H)
    check("odd cancellation", expect(K @ H + H @ K, u-v))
    check("witness", expect(H, u-v), 2*d)
    r = 1-2*a
    h = expect(P, (u+v)/2)
    upper("diameter", d, 2*sqrt(a*(1-a)))
    # When r=h=0 take the K coefficient to be zero.
    c = r/h if r else 0
    sq = 0.
    for sign, x in [(1, u), (-1, v)]:
        op = J - c*K - sign*d*H
        sq += expect(op @ op, x)/2
    check("square identity", sq, 1-c*r-d*d)
    upper("leakage", 0, 1-c*r-d*d)
    # Signed SVD gives a second evaluation of trace distance.
    C = np.array([expect(q, u-v) for q in basis]).reshape(3, 3)
    sv = np.linalg.svd(C, compute_uv=False)
    check("correlation SVD", d, max(sv[0]/2, sv.sum()/4))
    return d


def family(a):
    b = 1-a
    g = a*b
    t = 2*sqrt(g)
    pi = product(a)
    if np.linalg.matrix_rank(pi) != 4:
        raise AssertionError("full support lost")
    check("variance at product", expect(J-P, pi), 2*g)
    check("diagonal phase symmetry", (kron(Z, I) @ pi @ kron(Z, I)), pi)
    pure = sharp(a)
    sp, sm = (aligned_mixture(a, s) for s in (1, -1))
    check("separable pair", examine(sp, sm, a), 4*g)
    check("one separable", examine(pure, sm, a), sqrt(g)+2*g)
    check("one product", examine(pi, pure, a), sqrt(g)+g)
    for n in range(256):
        u, v = (random_extension(pi, (n+k)%3 == 0) for k in (0, 1))
        examine(u, v, a)
        sep = aligned_mixture(a, 1, 2*np.pi*n/256)
        valid(sep, a)
        upper("separable companion", norm(u-sep), sqrt(g)+2*g)
        upper("both separable", norm(sm-sep), 4*g)
    for k in range(33):
        phase = np.exp(2j*np.pi*k/33)
        plus, minus = sharp(a, phase), sharp(a, -phase)
        check("opposite phases", examine(plus, minus, a), t)
        p = k/32
        u, v = [(1-p)*pi+p*x for x in (plus, minus)]
        check("scaled distance", examine(u, v, a), p*t)
        check("product range", examine(pi, u, a), p*(g+sqrt(g)))
        for x in (u, v):
            check("variance", expect(J-P, x), (1-p)*2*g)
            if k < 32 and np.linalg.matrix_rank(x) != 4:
                raise AssertionError("strict submaximum should allow rank four")
    print(f"a={a:.9f} random=256 mixtures=33 phases=33 "
          f"both_sep={4*g:.9f} product={g+sqrt(g):.9f} "
          f"one_sep={2*g+sqrt(g):.9f} diameter={t:.9f}")


def site_reduction(rho, g, h):
    def blocks(w):
        return np.diag([1., sqrt(w)]), np.array([[0., sqrt(1-w)], [0., 0.]])
    ans = np.zeros((4, 4), dtype=complex)
    for l in blocks(g):
        for r in blocks(h):
            m = kron(l, r)
            ans += m @ rho @ m.T
    return ans


def direct_trace(n, split):
    def embed(weights):
        nsites = len(weights)
        V = np.zeros((2**nsites, 2))
        V[0, 0] = 1.
        for i, w in enumerate(weights):
            V[2**(nsites-1-i), 1] = sqrt(w/sum(weights))
        return V
    a, b = sum(n[:split]), sum(n[split:])
    V = kron(embed(n[:split]), embed(n[split:]))
    check("isometry", V.T @ V, J)
    N = len(n)
    for k in range(16):
        rho = random_extension(product(a), k%2)
        full = (V @ rho @ V.T).reshape([2]*(2*N))
        for i in range(split):
            for j in range(split, N):
                order = [i, j] + [s for s in range(N) if s not in (i, j)]
                perm = order + [s+N for s in order]
                arranged = full.transpose(perm).reshape(4, -1, 4, 2**(N-2))
                pair = np.trace(arranged, axis1=1, axis2=3)
                check("direct pair", pair, site_reduction(rho, n[i]/a, n[j]/b))
    print(f"Direct {N}-site partial traces = {16*split*(N-split)}")


def large_cut():
    count = sum(i*i for i in range(1, 34))
    weights = [Fraction(i*i, count) for i in range(1, 34)]
    if sum(weights[:16]) != Fraction(8, 67):
        raise AssertionError("wrong cut")
    a = 8/67
    b = 1-a
    pi = product(a)
    x, y = sharp(a, 1j), sharp(a, -1j)
    diag = np.diag([0., b, a, 0.])
    u, v = random_extension(pi, True), random_extension(pi, False)
    cases = [(pi, diag), (x, y), (u, v), (u, pi)]
    for w in weights[:16]:
        for z in weights[16:]:
            g, h = float(w)/a, float(z)/b
            local_pi = site_reduction(pi, g, h)
            l, r = marginals(local_pi)
            check("independent", local_pi, kron(l, r))
            for k, (m, n) in enumerate(cases):
                diff = site_reduction(m-n, g, h)
                d = norm(diff)
                # Dephasing convex averages, only a matrix identity.
                A, B = kron(Z, I), kron(I, Z)
                reduced = (1+sqrt(g))*diff/2+(1-sqrt(g))*A@diff@A/2
                reduced = (1+sqrt(h))*reduced/2+(1-sqrt(h))*B@reduced@B/2
                check("recovery identity", reduced, g*h*(m-n))
                upper("local lower bound", g*h*norm(m-n), d)
                if d <= tol:
                    raise AssertionError("a nonzero difference vanished")
                if k == 0:
                    check("tight diagonal", d, g*h*norm(m-n))
                if k == 1:
                    check("diameter pair reduced", d, 2*sqrt(float(w*z)))
    print("33-site analytic reduction, 272 pairs x 4 differences, product check on all")


if __name__ == "__main__":
    print(f"seed={seed} tolerance={tol:g}")
    for a in (1/50, 8/67, 2/7, 9/20, 1/2):
        family(a)
    bell = [outer([1/sqrt(2), 0, 0, s/sqrt(2)]) for s in (1, -1)]
    check("balanced exception", examine(*bell, 0.5), 1)
    for rho in bell:
        check("outside sharp sector", expect(P, rho), 0)
    print("Balanced Bell exception, distance=1 outside exact-one sector")
    direct_trace(np.arange(1., 6)**2/55, 2)
    large_cut()
    print(f"Maximum absolute residual {max(errors):.3g}")
    print("PASS")
