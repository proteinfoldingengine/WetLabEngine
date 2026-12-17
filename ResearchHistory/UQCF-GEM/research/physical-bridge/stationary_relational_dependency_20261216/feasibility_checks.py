"""Phase feasibility from positive semidefiniteness. Python 3, NumPy, SymPy."""
import numpy as np
import sympy as sp

TOL = 1e-9
SEED = 2026121711


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def exact():
    l, m, d, u, v = sp.symbols("l m d u v", real=True)
    z = u+sp.I*v
    E = sp.Matrix([[d, z], [sp.conjugate(z), d]])
    C = sp.Matrix([[l, m], [-m, -l]])
    den = d*d-u*u-v*v
    k = (d*(l*l+m*m)+2*l*m*u)/den
    q = (2*d*l*m+l*l*z+m*m*sp.conjugate(z))/den
    expected = sp.Matrix([[k, q], [sp.conjugate(q), k]])
    for cell in C.T*E.inv()*C-expected:
        require(sp.cancel(cell) == 0, "Schur formula")
    require(sp.cancel(expected.det()-(l*l-m*m)**2/den) == 0, "modulus")
    print("Symbolic Schur reduction and modulus identity: PASS")

    # In units of 1/67. Normalize only after testing the ratios and signs.
    F = sp.Rational
    l2, m2, t = F(32, 5), F(8, 5), F(16, 5)
    D = 16-t*t
    c = (l2-m2)/sp.sqrt(D)
    require(c == 2, "c")
    values = {d: 4, l: sp.sqrt(l2), m: sp.sqrt(m2)}
    k0 = k.subs(values).subs({u: -t, v: 0})
    k1 = k.subs(values).subs({u: t, v: 0})
    require((k0, k1) == (2, F(82, 9)), "endpoints")
    star = c*59/(51+2*c)
    require(star == F(118, 55) and k0 < star < 4 < k1, "interior maximum")
    require((4-k0)*(55-k0) == 106, "real ceiling")
    require((4-c)*(55+c) == 114, "complex ceiling")
    require(106 < F(21, 2)**2 < 114, "open-interval witness")
    for sign in (1, -1):
        f = sign*sp.sqrt(431)
        z0, w0 = (-844+12*sp.I*f)/275, (5+sp.I*f)/2
        witness = {**values, u: sp.re(z0), v: sp.im(z0)}
        require(sp.expand(z0*sp.conjugate(z0)) == t*t, "z magnitude")
        require(sp.expand(w0*sp.conjugate(w0)) == 114, "w magnitude")
        require(k.subs(witness) == star, "k at peak")
        require(sp.simplify(q.subs(witness)-4*w0/55) == 0, "phase alignment")
        O = sp.Matrix([[55, w0], [sp.conjugate(w0), 4]])
        residual = (O-expected.subs(witness)).applyfunc(sp.simplify)
        require(sp.simplify(residual.det()) == 0 and residual.trace() > 0,
                "residual rank one")
        require(D > 0, "first block positive definite")
    print("Exact real ceiling sqrt(106), full ceiling sqrt(114), both rank-3 endpoints: PASS")


def free_diagonal():
    # No choice of the joint occupation parameter d. Marginals stay fixed.
    d = sp.Symbol("d", real=True)
    F = sp.Rational
    t, W = F(16, 5), F(53, 5)
    l, m = sp.sqrt(F(32, 5)), sp.sqrt(F(8, 5))
    C = sp.Matrix([[l, m], [-m, -l]])
    require(106 < W*W < 114, "complex interior")
    for z in (-t, t):
        for w in (-W, W):
            E = sp.Matrix([[d, z], [z, d]])
            O = sp.Matrix([[59-d, w], [w, 8-d]])
            H = E.row_join(C).col_join(C.T.row_join(O))
            det = sp.Poly(H.det().expand().cancel(), d, domain="QQ")
            formula = ((8-d)*(59-d)-w*w)*(d*d-t*t)
            formula -= (67-2*d)*(8*d+F(32, 5)*z)
            formula += 2*w*(F(32, 5)*d+8*z)+F(24, 5)**2
            require(sp.expand(formula-det.as_expr()) == 0, "determinant")
            require(det.count_roots(t, 8) == 0, "no roots")
            require(det.eval(4) < 0, "negative sign")
    print("Exact all-occupation test at 67|w|=10.6: 4 negative quartics, no roots on [16/5,8]")


def blocks(d, A, B, l, m, z, w):
    E = np.array([[d, z], [np.conj(z), d]])
    C = np.array([[l, m], [-m, -l]])
    O = np.array([[B, w], [np.conj(w), A]])
    return np.block([[E, C], [C.T, O]])


def feasible(d, A, B, l, m, z, w):
    if min(d, A, B) < 0 or abs(z) > d+TOL:
        return False
    if abs(abs(z)-d) < TOL:
        if l == m == 0:
            return abs(w)**2 <= A*B+TOL
        if d == 0 or abs(l-m) > TOL or abs(z+d) > TOL:
            return False
        k = q = l*l/d
    else:
        D = d*d-abs(z)**2
        k = (d*(l*l+m*m)+2*l*m*z.real)/D
        q = (2*d*l*m+l*l*z+m*m*np.conj(z))/D
    return k <= A+TOL and abs(w-q)**2 <= (A-k)*(B-k)+TOL


def numerical():
    rng = np.random.default_rng(SEED)
    accepted = 0
    for _ in range(2048):
        d = rng.uniform(.1, 7.9)
        A, B = 8-d, 59-d
        l, m = np.sqrt(d*A)*rng.uniform(0, 1, 2)
        z = d*rng.uniform(0, .99)*np.exp(2j*np.pi*rng.random())
        w = np.sqrt(A*B)*rng.random()*np.exp(2j*np.pi*rng.random())
        args = (d, A, B, l, m, z, w)
        good = np.linalg.eigvalsh(blocks(*args))[0] >= -TOL
        require(good == feasible(*args), "random sign")
        accepted += int(good)
    print(f"2048 direct eigenvalue comparisons, {accepted} feasible: PASS")

    edge = [(0, 0, 0, 0, 0), (0, 1, 0, 0, 0), (4, 0, 0, 4j, 1),
            (4, 1, 1, -4, 0), (4, 1, 1, 4, 0), (4, 1, 2, -4, 0),
            (4, 1, 1, -4, 18), (4, 0, 1, 1j, 0), (4, 1, 0, 1j, 0),
            (4, 2, 2, 0, 2), (8, 0, 0, 8, 0), (8, 0, 0, 8, 1)]
    for d, l, m, z, w in edge:
        args = (d, 8-d, 59-d, l, m, z, w)
        good = np.linalg.eigvalsh(blocks(*args))[0] >= -TOL
        require(good == feasible(*args), ("edge", args))
    print(f"{len(edge)} boundary and missing-entry controls: PASS")

    l, m = np.sqrt(32/5), np.sqrt(8/5)
    z, w = (-844+12j*np.sqrt(431))/275, (5+1j*np.sqrt(431))/2
    for W in np.linspace(np.sqrt(106), np.sqrt(114), 101)[1:-1]:
        H = blocks(4, 4, 55, l, m, z, w*W/abs(w))
        require(np.linalg.eigvalsh(H)[0] > TOL, "strictly positive")
        for a in (-1, 1):
            for b in (-1, 1):
                J = blocks(4, 4, 55, l, m, a*16/5, b*W)
                require(np.linalg.eigvalsh(J)[0] < -TOL, "real failure")
    print("99 positive definite examples, 396 real alternatives excluded: PASS")
    H = blocks(4, 4, 55, l, m, z, w*10.6/abs(w))/67
    spectrum = " ".join(f"{x:.9f}" for x in np.linalg.eigvalsh(H))
    print(f"At 67|w|=10.6 the normalized eigenvalues are {spectrum}")


if __name__ == "__main__":
    exact()
    free_diagonal()
    numerical()
    print("PASS")
