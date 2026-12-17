"""Numerical checks of the three-factor, site and extension calculations."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations
from math import sqrt, comb
import numpy as np

seed, tol = 16122702, 1e-10
rng = np.random.default_rng(seed)
errors = []
a, b = 8/67, 59/67
u = a*b
alpha, beta = np.diag([b, a]), np.diag([a, b])
pi = np.kron(beta, beta)


def check(label, actual, expected=0.):
    e = float(np.max(abs(np.asarray(actual)-expected)))
    if not np.isfinite(e) or e > tol:
        raise ArithmeticError((label, e))
    errors.append(e)


def need(label, ok):
    if not ok:
        raise ArithmeticError(label)


def valid(r):
    check("unit trace", np.trace(r), 1)
    check("Hermitian", r, r.conj().T)
    need("PSD", np.linalg.eigvalsh(r)[0] > -tol)


def outer(v):
    return np.outer(v, np.conj(v))


def keep(r, sites):
    n = r.shape[0].bit_length()-1
    order = list(sites)+[i for i in range(n) if i not in sites]
    t = r.reshape([2]*2*n).transpose(order+[n+i for i in order])
    dim, rest = 2**len(sites), 2**(n-len(sites))
    return np.trace(t.reshape(dim, rest, dim, rest), axis1=1, axis2=3)


def pt(r):
    return r.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def D(r, t):
    return np.sum(abs(np.linalg.eigvalsh(r-t)))/2


def triples():
    d, z = .11935, .081
    y = a-d
    # BC columns t0, t1, t2, singlet.
    f = 1/sqrt(2)
    S = np.kron(np.eye(2), np.array([[0, 0, 1, 0], [0, f, 0, f],
                                     [0, f, 0, -f], [1, 0, 0, 0]]))
    check("BC basis", S.T @ S, np.eye(8))
    examples = []
    M = np.diag([b-7*d/4, 5*d/4, d/4, d/4, a-3*y/2, y/2, y/2, y/2])
    M[1, 4] = M[4, 1] = sqrt(2)*z
    examples.append(("joint", S @ M @ S.T, d, z, False))
    for tag, h, w, r in [("diagonal BC", d, z, .001), ("d only", d, 0., a*a),
                         ("weaker Z", d, .05, a*a), ("previous", .119, .05, a*a)]:
        y1 = a-h
        one = np.array([a-3*y1/2, y1/2, y1/2, y1/2])
        total = np.array([1-2*a+r, a-r, r, a-r])
        M = np.diag(np.r_[total-one, one])
        M[1, 4] = M[4, 1] = sqrt(2)*w
        examples.append((tag, S @ M @ S.T, h, w, r == a*a))
    r = a*a/4
    M = np.diag([b*b-a+r, u-r, a*a, u, a-r, r, 0., 0.])
    M[1, 4] = M[4, 1] = sqrt((u-r)*(a-r))
    M[2, 5] = M[5, 2] = a*sqrt(r)
    t = sqrt(2)*z/(M[1, 4]+M[2, 5])
    need("mixture", 0 < t < 1)
    examples.append(("Z only", t*S @ M @ S.T+(1-t)*np.kron(alpha, pi), None, z, True))
    for tag, R, h, w, prod in examples:
        valid(R)
        floor = np.linalg.eigvalsh(R)[0]
        need("full rank", floor > tol)
        for j in range(13):
            phases = np.zeros(3) if j == 0 else rng.uniform(0, 2*np.pi, 3)
            U = np.eye(1)
            for p in phases:
                U = np.kron(U, np.diag([1, np.exp(1j*p)]))
            rho = U @ R @ U.conj().T
            for i in range(3):
                check("singles", keep(rho, [i]), alpha if i == 0 else beta)
            for i in (1, 2):
                pair = keep(rho, [0, i])
                if h is not None:
                    check("pair d", pair[0, 0], h)
                    check("pair 11", pair[3, 3], h)
                check("pair Z", abs(pair[0, 3]), w)
                check("exchange", pair[1, 2])
                if tag in ("weaker Z", "previous", "joint", "diagonal BC"):
                    need("AB, AC entangled", np.linalg.eigvalsh(pt(pair))[0] < 0)
            bc = keep(rho, [1, 2])
            dist = D(bc, pi)
            if prod:
                check("independence", dist)
            else:
                need("BC margin", dist > .002)
            if tag == "diagonal BC":
                check("classical", bc, np.diag(np.diag(bc)))
        print(f"{tag:12} minimum eigenvalue {floor:.8g} BC distance {dist:.9f}")
    print("Six full-rank examples x 13 phase conventions")


def site_checks():
    weights = np.arange(1., 34)**2
    d, Z = .119, .05
    x, y = b-d, a-d
    P = np.diag([d, x, y, d]).astype(complex)
    P[0, 3] = P[3, 0] = Z
    valid(P)

    def reduce(r, g, k):
        def factors(t):
            return (np.diag([1., sqrt(t)]), np.array([[0., sqrt(1-t)], [0., 0.]]))
        ans = np.zeros((4, 4), complex)
        for l in factors(g):
            for h in factors(k):
                f = np.kron(l, h)
                ans += f @ r @ f.T
        return ans

    def embed(w):
        E = np.zeros((2**len(w), 2))
        E[0, 0] = 1
        for j, v in enumerate(w):
            E[2**(len(w)-1-j), 1] = sqrt(v/sum(w))
        return E
    V = np.kron(embed(weights[:2]), embed(weights[2:5]))
    n = 0
    for trial in range(128):
        # Saturate a random complex direction partway to the positive boundary.
        R = P.copy()
        R[0, 3] *= np.exp(1j*rng.uniform(0, 2*np.pi))
        R[3, 0] = R[0, 3].conj()
        l, m, w = rng.normal(size=3)+1j*rng.normal(size=3)
        H = np.array([[0, l, m, 0], [0, 0, w, -m], [0, 0, 0, -l], [0, 0, 0, 0]])
        H = H+H.conj().T
        eig, B = np.linalg.eigh(R)
        F = (B*eig**(-.5)) @ B.conj().T
        R -= rng.uniform()*H/np.linalg.eigvalsh(F @ H @ F)[0]
        valid(R)
        check("retained A", keep(R, [0]), alpha)
        check("retained B", keep(R, [1]), beta)
        if trial < 12:
            full = V @ R @ V.T
            for i in range(2):
                for j in range(2, 5):
                    g = weights[i]/sum(weights[:2])
                    k = weights[j]/sum(weights[2:5])
                    check("direct five-site trace", keep(full, [i, j]), reduce(R, g, k))
        i, j = 1+trial%16, 17+trial%17
        g, k = i*i/1496, j*j/11033
        need("pair PPT", np.linalg.eigvalsh(pt(reduce(R, g, k)))[0] > 0)
        for k0 in (1., k):
            T = pt(reduce(R, g, k0))
            check("principal minor", np.linalg.det(T[1:3, 1:3]),
                  g*k0*((b-g*d)*(a-k0*d)-Z**2))
        n += 1
    for i in range(1, 17):
        for j in range(17, 34):
            T = reduce(P, i*i/1496, j*j/11033)
            need("all pairs PPT", np.linalg.eigvalsh(pt(T))[0] > 0)
        T = reduce(P, i*i/1496, 1.)
        need("collective entanglement", np.linalg.eigvalsh(pt(T))[0] < 0)
    print("Site checks", n, "complex completions, 72 direct traces, 272 pairs, 16 collective")


def sectors():
    count = 0
    for k in range(1, 8):
        basis = np.arange(2**k)
        for l in range(1, k+1):
            def dicke(m):
                return np.array([k-int(j).bit_count() == m for j in basis])/sqrt(comb(k, m))
            v = np.r_[dicke(l), dicke(l-1)]/sqrt(2)
            r = outer(v)
            for i in range(1, k+1):
                p = keep(r, [0, i])
                check("sector coherence", p[0, 3], sqrt(l*(k-l+1))/(2*k))
                check("sector diagonal", np.diag(p), np.array([l, k-l, l-1, k-l+1])/(2*k))
                count += 1
    print("Explicit symmetric-register pair checks", count)


if __name__ == "__main__":
    print(f"seed={seed} tolerance={tol:g}")
    triples()
    site_checks()
    sectors()
    print(f"Maximum absolute residual {max(errors):.3g}")
    print("PASS")
