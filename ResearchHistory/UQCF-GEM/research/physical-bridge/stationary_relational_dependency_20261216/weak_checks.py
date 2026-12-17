"""Static tests for WEAK.md and PHASE_GAP.md. Run with width_checks.py nearby."""
from fractions import Fraction as F
import numpy as np
import sympy as sy
from width_checks import analyze, local, aligned, R, near, check


def symbolic():
    x, r, a, u, v, w, f, c, j, k, n, h = sy.symbols(
        'x r a u v w f c j k n h', real=True)
    L, M, z, b = u+sy.I*v, w+sy.I*f, c+sy.I*j, k+sy.I*n
    bar = sy.conjugate
    H = sy.Matrix([[0, L, M, z], [bar(L), a+r, b, -M],
                   [bar(M), bar(b), a, -L], [bar(z), -bar(M), -bar(L), 0]])
    A = (x*sy.eye(4)-H).adjugate()
    S = u*u+v*v+w*w+f*f
    D = u*u+v*v-w*w-f*f
    Z = c*c+j*j
    T = -sy.re(L*M*bar(z)).expand(complex=True)
    delta = A[0, 0]+A[1, 1]-A[2, 2]-A[3, 3]
    off = A[0, 2]+A[1, 3]
    for expr in [delta-r*(D+x*x-Z), off-r*(z*bar(L)-M*x),
                 A[0, 1]+A[2, 3]-r*(L*x-z*bar(M)),
                 delta**2+4*off*bar(off)-r*r*(D*D+(x*x-Z)**2+2*S*(x*x+Z)+8*x*T)]:
        check(sy.expand(expr) == 0, 'adjugate identity')
    H0 = H.subs({a: 0, c: -h, k: -h, j: 0, n: 0})
    e2 = S+h*h
    P = (x*x-e2)*(x*x-r*x-e2)
    diff = H0.charpoly().as_expr().subs(sy.Symbol('lambda'), x)-P
    test = 2*(-2*h*h*(v*v+f*f)+h*r*(u*w-v*f)+4*h*v*f*x
              -2*(u*u+v*v)*(w*w+f*f))
    check(sy.expand(diff-test) == 0, 'phase polynomial')
    print('Exact adjugate, gap, and characteristic polynomial identities: PASS')


def certify():
    r, y, t = F(51, 67), F(1, 200), F(36813, 100000)
    p = 2*t/(1+t*t)
    beta = 1/(1+y)
    check((r*y)**2+r*r*y < ((1-r)/4)**2, 'four positive levels')
    check(y/(1+y) < F(706, 10000)**2, 'square root bound')
    check(beta-beta**2/4-beta*F(706, 10000) > F(677, 1000) > r*r, "both outer small roots")
    check(beta**2 > r*r, 'dominant ray')
    for chi, qlo, glo, sign in [(t, 650513, 761253, 1), (1/t, 663592, 761143, -1)]:
        def equation(q):
            return q-p-2*chi*y*(1-q*q)

        def square(q):
            return (1-p*p+4*y*(1-p*q))/(1+2*y)**2

        # Bisection with exact rationals, no rounding near the threshold.
        low, high = F(qlo, 10**6), F(qlo+1, 10**6)
        check(equation(low) < 0 < equation(high), 'bracket')
        for _ in range(32):
            mid = (low+high)/2
            if equation(mid) > 0:
                high = mid
            else:
                low = mid
        left, right = F(glo, 10**6), F(glo+1, 10**6)
        check(left**2 < square(high) < square(low) < right**2, 'gap enclosure')
        check(sign*(left-r)>0 and sign*(right-r)>0, 'side of threshold')
        print(f'Certified by rational arithmetic: {float(left):.6f} < gap < {float(right):.6f}')


    # The sign of P(q*) identifies the branch's side of the threshold.
    for second, numerator in [(True, 3680860091), (False, 3681816512)]:
        lo, hi = F(numerator, 10**10), F(numerator+1, 10**10)
        for point, sign in [(lo, 1), (hi, -1)]:
            chi = 1/point if second else point
            p = 2*point/(1+point*point)
            star = (1-p*p+4*y-(1+2*y)**2*r*r)/(4*y*p)
            check(0 < star < 1, 'root test range')
            check(sign*(star-p-2*y*chi*(1-star**2)) > 0, 'crossing range')
        name = 'B' if second else 'A'
        print(f'Exact crossing bracket {name}: ({float(lo):.10f}, {float(hi):.10f})')


def gap_test(H, r):
    d = H[0, 0].real
    L, M, z = H[0, 1], H[0, 2], H[0, 3]
    S, D = abs(L)**2+abs(M)**2, abs(L)**2-abs(M)**2
    Z = abs(z)**2
    T = (L*H[1, 3]*z.conjugate()).real
    roots = np.linalg.eigvalsh(H)[::-1]
    g = analyze(H, roots, r)
    bands = np.split(np.arange(4), np.flatnonzero(abs(np.diff(roots))>1e-10)+1)
    for band, raw in zip(bands, g):
        m = len(band)
        x = roots[band].mean()-d
        denom = np.prod(x+d-np.delete(roots, band))
        if m == 1:
            value = r*r*(D*D+(x*x-Z)**2+2*S*(x*x+Z)+8*x*T)/denom**2
        elif m == 2:
            near(abs(L), abs(M), 'double level symmetry')
            value = 4*r*r*(x*x+abs(M)**2)/denom**2
        else:
            check(m == 3, 'nondegenerate marginal')
            value = r*r/denom**2
        near(value, raw**2, 'projector gap squared')
    return g[::-1]


def matrix(t, second):
    y, r, d = .005, R, (1-R)/4
    h = r*y
    e = np.sqrt(h*(r+h))
    p = 2*t/(1+t*t)
    alpha = 2*y*(1/t if second else t)
    q = 2*(p+alpha)/(1+np.sqrt(1+4*alpha*(p+alpha)))
    check(0<p<q<1, 'interior phases')
    theta = q+1j*np.sqrt(1-q*q)
    L = np.sqrt(r*h/(1+t*t))
    M = t*L
    if second:
        L *= theta
    else:
        M *= theta
    H = np.array([[d, L, M, -h], [np.conj(L), d+r, -h, -M],
                  [np.conj(M), -h, d, -L], [-h, -np.conj(M), -np.conj(L), d]])
    vals, V = np.linalg.eigh(H)
    near(vals, d+np.array([-e, -h, e, r+h]), 'common spectrum')
    gaps = gap_test(H, r)
    beta = 1/(1+y)
    small = (1-p*p+4*y*(1-p*q))/(1+2*y)**2
    plus = beta*np.sqrt(y/(1+y))*p*q
    near(gaps[:3]**2, [beta-beta**2*p*p/4-plus, small,
                       beta-beta**2*p*p/4+plus], 'explicit gap formula')
    check(np.all(gaps[[0, 2, 3]] > r), 'other levels')
    for v in V.T:
        parts = local(np.outer(v, v.conj()))
        check(np.min(abs(parts[:, 0, 1])) > 1e-9, 'both groups mismatch')
    return H, gaps


def phase_pairs():
    t0 = .36813
    print(f'Inherited gap {R:.10f}')
    for t in [t0, .25, .5, *np.linspace(.01, .99, 99)]:
        A, g = matrix(t, False)
        B, f = matrix(t, True)
        near(abs(A), abs(B), 'all magnitudes')
        near(local(A), local(B), 'both local states')
        near(np.linalg.eigvalsh(A), np.linalg.eigvalsh(B), 'matched spectrum')
        for idx in [[0, 3], [1, 2]]:
            near(A[np.ix_(idx, idx)], B[np.ix_(idx, idx)], 'internal blocks')
        C = np.ix_([0, 3], [1, 2])
        near(np.linalg.svd(A[C], compute_uv=False),
             np.linalg.svd(B[C], compute_uv=False), 'both singular values')
        check(f[1]<g[1], 'phase-dependent ordering')
        if t == t0:
            check(f[1]<R<g[1], 'threshold crossing')
            print('Spectrum', np.round(np.linalg.eigvalsh(A), 9))
            for name, H, gaps in [('A', A, g), ('B', B, f)]:
                T = (H[0, 1]*H[1, 3]*H[3, 0]).real
                print(name, 'gaps', np.round(gaps, 9), f'loop real part {T:.12g}')
        if t == .25:
            check(f[1]>R, 'no phase gives weak gap')
        if t == .5:
            check(g[1]<R, 'both phases give weak gap')
    print('102 pairs, all four rays misaligned on both groups: PASS')


def general():
    rng = np.random.default_rng(2026121709)
    X = np.array([[0., 1.], [1., 0.]])
    Z = np.diag([1., -1.])
    pauli = (X, 1j*X@Z, Z)
    basis = np.array([np.kron(U, V) for U in pauli for V in pauli])
    for i in range(192):
        r = R if i % 2 else rng.uniform(.1, .9)
        a, b = (1-r)/2, (1+r)/2
        pi = np.kron(np.diag([b, a]), np.diag([a, b]))
        W = np.diag(1/np.sqrt(pi.diagonal()))
        T = np.einsum('i,ijk->jk', rng.normal(size=9), basis)
        H = pi-T*(1 if i % 3 == 0 else .75)/np.linalg.eigvalsh(W@T@W)[0]
        gaps = gap_test(H, r)
        U = np.kron(*[np.diag(np.exp(1j*rng.uniform(0, 6.28, 2))) for _ in range(2)])
        near(gaps, gap_test(U@H@U.conj().T, r), 'phase convention')
    for s in (0., (1-R)/8):
        v = np.array([1., 1., 1., -1.])/2
        gap_test(s*np.eye(4)+R*np.diag([0, 1, 0, 0])+(1-R-4*s)*np.outer(v, v), R)
    for roots in [[1., 0., 0., 0.], [.82, .06, .06, .06], [.84, .08, .04, .04],
                  [.9, .04, .04, .02]]:
        gap_test(aligned(np.array(roots), R), R)
    print('192 general cases and rephasings, 6 repeated-level controls: PASS')


if __name__ == '__main__':
    symbolic()
    certify()
    phase_pairs()
    general()
    print('PASS')
