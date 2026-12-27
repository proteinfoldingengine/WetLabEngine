"""Independent point controls using the complete Gram and eigenvalues."""
from mpmath import mp
from calibration import fixture, terms, trace

mp.dps = 64
B0, g0, _, _ = terms(mp)
B0[2, 3], B0[3, 2] = mp.mpc(1, 8) / 9, mp.mpc(1, -8) / 9
tol = mp.mpf("1e-50")


def full_gram(B, g):
    return mp.matrix([
        [B[i, j] if i < 4 and j < 4 else g[i] if i < 4 else
         g[j].conjugate() if j < 4 else 1 for j in range(5)]
        for i in range(5)
    ])


def block(v):
    p, q, z, _, ell, ya, yb, za, zb, u, *_ = fixture(mp, v)
    return mp.matrix([
        [1, q, ell, ell], [q, 1, za, zb], [ell, za.conjugate(), 1, u],
        [ell, zb.conjugate(), u.conjugate(), 1],
    ])


def coefficients(v):
    B = block(v)
    p, z = g0[0].real, g0[1].real
    tangents = [2 * mp.matrix(e) for e in (
        [-z, p, 0, 0], [mp.j, 0, 0, 0], [0, mp.j, 0, 0], [0, 0, mp.j * g0[2], 0],
    )]
    L = [2 * (D.H * B * g0)[0].real for D in tangents]
    f = lambda t: fixture(mp, t)[15]
    J = 2 * mp.diff(f, v) * (1 if v == 0 else -1)
    return B, tangents, L, J


def aligned(h):
    B, tangents, L, J = coefficients(mp.mpf(0))
    P = B[1:4, 1:4]
    row = B[0:1, 1:4]
    Z = [D[0] - (row * mp.lu_solve(P, D[1:4, 0]))[0] for D in tangents]
    effective = mp.lu_solve(block(mp.mpf(1)), g0)
    A = [-2 * (effective.H * D)[0].real for D in tangents]
    def schur(v):
        M = block(v)
        return (1 - (M[0:1, 1:4] * mp.lu_solve(M[1:4, 1:4], M[1:4, 0]))[0]).real
    S = mp.diff(schur, 0)
    M = mp.matrix([L[:3], [a.real for a in Z[:3]], [a.imag for a in Z[:3]]])
    _, gamma_R, gamma_I = mp.lu_solve(M.T, mp.matrix(A[:3]))
    return list(mp.lu_solve(M, mp.matrix([
        -J - h * L[3], S * gamma_R / 2 - h * Z[3].real, S * gamma_I / 2 - h * Z[3].imag,
    ])))


def tilted(h):
    _, _, L, J = coefficients(mp.mpf(1))
    a = -mp.mpf(1) / 10
    return [a, (-J - a * L[0] - h * L[3]) / L[1], mp.mpf(0)]


def test(v, h, params, feasible):
    a, b, c = params
    G0 = full_gram(B0, g0)
    target2, target3 = trace(G0 ** 2), trace(G0 ** 3)
    x = g0[:2, 0]
    direction = mp.matrix([mp.mpc(-a * x[1].real, b), mp.mpc(a * x[0].real, c)])
    speed = mp.sqrt((direction.H * direction)[0].real / (x.H * x)[0].real)

    def build(r):
        t = v * (1 - v) * r
        theta = 2 * mp.atan(speed * t)
        y = mp.cos(theta) * x + mp.sin(theta) * direction / speed
        g = mp.matrix([y[0], y[1], g0[2] * mp.exp(2j * mp.atan(h * t)), g0[3]])
        return full_gram(block(v), g)

    r = mp.findroot(lambda s: trace(build(s) ** 3) - target3, (mp.mpf(".98"), mp.mpf("1.02")))
    G = build(r)
    assert abs(r - 1) < mp.mpf("0.001")
    assert abs(trace(G ** 2) - target2) < tol and abs(trace(G ** 3) - target3) < tol
    assert abs(abs(G[2, 4]) - abs(g0[2])) < tol and G[3, 4] == g0[3]
    if h:
        assert mp.sign((G[2, 4] / g0[2]).imag) == mp.sign(h)
    else:
        assert abs(G[2, 4] / g0[2] - 1) < tol
    spectrum = mp.eighe(G, eigvals_only=True)
    assert (spectrum[0] > 0) if feasible else (spectrum[0] < 0)
    order, unit = [4, 0, 2, 1, 3], [mp.j, 1, -1, -mp.j, 1]
    V = mp.matrix([[unit[i] * G[order[i], order[j]] / unit[j]
                    for j in range(5)] for i in range(5)])
    assert max(abs(mp.eighe(V, eigvals_only=True)[i] - spectrum[i]) for i in range(5)) < tol
    cycle = G[2, 3] * G[3, 4] * G[4, 2]
    assert abs(V[2, 4] * V[4, 0] * V[0, 2] - cycle) < tol


if __name__ == "__main__":
    eps = mp.mpf(1) / 1000000000
    for h in [mp.mpf(-1) / 8, mp.mpf(0), mp.mpf(1) / 8]:
        test(eps, h, aligned(h), True)
        test(1 - eps, h, tilted(h), True)
    test(eps, mp.mpf(1) / 4, aligned(mp.mpf(1) / 4), False)
    print("PASS six full-Gram endpoint cases, with two moments, gauge, permutation and cycle controls")
    print("PASS optimized rejecting tangent at aligned endpoint: trace-matched Gram has a negative eigenvalue")
