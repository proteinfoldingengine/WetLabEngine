"""Static sharing checks. Python 3 and NumPy, no randomness or dynamics.

C_H maximizes the absolute covariance of two Hermitian local operators
at unit variance. Represent each algebra on its marginal support, remove
the scalar direction, then whiten with the real symmetrized covariance.
I is mutual information in bits. All quantities refer to a single state.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import numpy as np

TOL = 1e-10


def require(test, message):
    if not test:
        raise AssertionError(message)


def close(actual, expected):
    e = np.max(np.abs(np.asarray(actual) - expected))
    require(np.isfinite(e) and e < TOL, ("residual", e))


def projector(v):
    return np.outer(v, np.conj(v))


def marginals(rho, m, n):
    t = rho.reshape(m, n, m, n)
    return np.trace(t, axis1=1, axis2=3), np.trace(t, axis1=0, axis2=2)


def support(rho):
    lam, V = np.linalg.eigh(rho)
    require(lam[0] > -TOL, "negative eigenvalue")
    close(lam.sum(), 1.)
    return V[:, lam > TOL]


def orthonormal(rho):
    """Real Hermitian basis, centered and unit covariance in rho."""
    d = len(rho)
    require(d > 1, "zero-variance algebra")
    eye = np.eye(d, dtype=complex)
    basis = [projector(v) for v in eye[:-1]]
    for i in range(d):
        for j in range(i):
            a = np.outer(eye[i], eye[j])
            basis.extend([a+a.T, 1j*(a-a.T)])
    H = np.array(basis)
    H -= np.einsum("ij,kji->k", rho, H).real[:, None, None]*eye
    gram = np.einsum("ij,ajk,bki->ab", rho, H, H).real
    l, Q = np.linalg.eigh(gram)
    require(l[0] > TOL, "degenerate Gram matrix")
    G = np.einsum("ab,bij->aij", (Q.T/np.sqrt(l)[:, None]), H)
    close(np.einsum("ij,ajk,bki->ab", rho, G, G).real, np.eye(len(G)))
    close(np.einsum("ij,kji->k", rho, G), 0.)
    return G


def c_h(rho, m, n):
    A, B = marginals(rho, m, n)
    U, V = support(A), support(B)
    K = np.kron(U, V)
    R = K.conj().T @ rho @ K
    close(np.trace(R), 1.)
    m, n = U.shape[1], V.shape[1]
    F1, F2 = map(orthonormal, marginals(R, m, n))
    C = np.einsum("ijkl,aki,blj->ab", R.reshape(m, n, m, n), F1, F2)
    close(C.imag, 0.)
    return np.linalg.svd(C.real, compute_uv=False)[0]


def entropy(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > TOL]
    return -w @ np.log2(w)


def fixed_cut():
    a, b = 8/67, 59/67
    u = a*b
    N = np.diag([0., 1., 1., 2.])
    pi = np.diag([u, b*b, a*a, u])
    print("Fixed cut                Var(N)      I(bits)   D(product)         C_H")
    # Entries z=00,11 and w=01,10. Cases have no other off-diagonals.
    cases = [("product", u, 0., 0.), ("diagonal", .119, 0., 0.),
             ("exchange", u, 0., 1j*u/2), ("joint", .119, .05, 0.),
             ("sharp-mixture", 0., 0., 0.), ("sharp-pure", 0., 0., sqrt(u))]
    for name, d, z, w in cases:
        R = np.diag([d, b-d, a-d, d]).astype(complex)
        R[0, 3], R[3, 0] = z, np.conj(z)
        R[1, 2], R[2, 1] = w, np.conj(w)
        support(R)
        A, B = marginals(R, 2, 2)
        close(np.kron(A, B), pi)
        mean = np.trace(R @ N).real
        var = np.trace(R @ N @ N).real - mean**2
        close([mean, var], [1., 2*d])
        D = np.sum(np.abs(np.linalg.eigvalsh(R-pi)))/2
        I = entropy(A)+entropy(B)-entropy(R)
        close(I, -entropy(R)-np.diag(R).real @ np.log2(np.diag(pi)))
        ch = c_h(R, 2, 2)
        close(ch, max(abs(d-u)/u, 2*(abs(z)+abs(w))))
        require((D < TOL) == (I < TOL) == (ch < TOL) == (name == "product"),
                "independence")
        require((abs(ch-1) < TOL) == (d == 0), "perfect sharing")
        if d == 0:
            close(I, entropy(A)*(1 if w == 0 else 2))
        print(f"{name:18} {var:12.9f} {I:12.9f} {D:12.9f} {ch:12.9f}")


def ordered_pair(R, A, B, omitted):
    n = len(A)+len(B)+len(omitted)
    order = A+B+omitted
    tensor = R.reshape([2]*(2*n)).transpose(order+[j+n for j in order])
    m, h = 2**(len(A)+len(B)), 2**len(omitted)
    return np.trace(tensor.reshape(m, h, m, h), axis1=1, axis2=3)


def five_sites():
    n = 5
    sites = range(n)
    weights = np.arange(1., n+1)**2
    weights /= weights.sum()
    rays = np.eye(2**n)[[2**(n-1-j) for j in sites]]
    left = np.sqrt(weights[:2]) @ rays[:2]
    right = np.sqrt(weights[2:]) @ rays[2:]
    mixed = projector(left)+projector(right)
    for name, R in [("pure W", projector(left+right)),
                    ("two-group mixture", mixed),
                    ("partial complex exchange", (mixed+projector(left+1j*right))/2)]:
        support(R)
        counts = [0, 0]
        max_ratio = 0.
        for mask in product(range(3), repeat=n):
            A, B, E = [[i for i in sites if mask[i] == t] for t in range(3)]
            if not A or not B:
                continue
            p, q, r = (weights[S].sum() for S in (A, B, E))
            close(p+q+r, 1.)
            reduced = ordered_pair(R, A, B, E)
            ch = c_h(reduced, 2**len(A), 2**len(B))
            # Independent check using the occupied excitation blocks.
            # For a mixed state, local vacuum-to-excitation variances vary
            # with direction. Whiten by vacuum mass plus the local block.
            def whiten(S, mass):
                w, U = np.linalg.eigh(rays[S] @ R @ rays[S].conj().T)
                return (U/np.sqrt(1-mass+w)) @ U.conj().T
            off = rays[A] @ R @ rays[B].conj().T
            G = whiten(A, p) @ off @ whiten(B, q)
            exchange = 2*np.linalg.svd(G, compute_uv=False)[0]
            require(exchange <= 2*sqrt(p*q)+TOL, "exchange bound")
            envelope = max(sqrt(p*q/((1-p)*(1-q))), exchange)
            close(ch, envelope)
            if E:
                require(ch <= 1-r+TOL and ch < 1-TOL, "omission bound")
                max_ratio = max(max_ratio, ch/(1-r))
            else:
                close(ch, 1.)
            counts[bool(E)] += 1
        require(counts == [30, 150], "ordered pair count")
        print(f"Five sites, {name}: 30 complements at 1, 150 omissions pass;"
              f" max omitted C_H/(1-r)={max_ratio:.9f}")


def equal_partition():
    A = {2, 6, 25, 28, 29, 30, 31, 32, 33}
    B = set(range(2, 34)) - A
    total = sum(i*i for i in range(1, 34))
    p, q, r = [F(sum(i*i for i in S), total) for S in (A, B, {1})]
    require(p == q == F(6264, 12529) and 4*p*q == (1-r)**2, "exact partition")
    # The pure W reduction on the local vacuum and occupied directions.
    R = np.diag([float(r), 0., 0., 0.])
    R += projector([0., sqrt(q), sqrt(p), 0.])
    ch = c_h(R, 2, 2)
    close(ch, float(1-r))
    print(f"33-site pure W, site 1 omitted: p=q={p}, C_H=1-r={1-r} ({ch:.12f})")


if __name__ == "__main__":
    fixed_cut()
    five_sites()
    equal_partition()
    print("PASS")
