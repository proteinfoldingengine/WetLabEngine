"""Fixed-marginal controls for OCCUPATION.md. Python 3 and NumPy."""
from fractions import Fraction as Q
from math import sqrt
import numpy as np

a, b = 8/67, 59/67
r = b-a
tol = 1e-10
Y = np.array([[0., -1j], [1j, 0.]])
YY = np.kron(Y, Y)
K = np.diag([0., 1., -1., 0.])
N = np.diag([0., 1., 1., 2.])
errors = []


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def check(x, y):
    err = np.max(abs(np.asarray(x)-y))
    need(np.isfinite(err) and err < tol, ("residual", err))
    errors.append(err)


def flip(x):
    return YY @ x.conj() @ YY


def state(d, z, w):
    m = np.diag([d, b-d, a-d, d]).astype(complex)
    m[0, 3], m[3, 0] = z, np.conj(z)
    m[1, 2], m[2, 1] = w, np.conj(w)
    validate(m)
    return m


def validate(m):
    check(m, m.conj().T)
    need(np.linalg.eigvalsh(m)[0] >= -tol, "positivity")
    t = m.reshape(2, 2, 2, 2)
    check(np.trace(t, axis1=1, axis2=3), np.diag([b, a]))
    check(np.trace(t, axis1=0, axis2=2), np.diag([a, b]))
    check(m-flip(m), r*K)
    check(np.trace(m@N), 1.)
    check(np.trace(m@N@N)-1, 2*m[0, 0])


def rank(m):
    return int(np.count_nonzero(np.linalg.eigvalsh(m) > tol))


def root(m):
    l, U = np.linalg.eigh(m)
    return (U*np.sqrt(np.where(l > tol, l, 0.))) @ U.conj().T


def compare(m, n):
    check(flip(m-n), m-n)
    check(np.trace(m@n), r*r+np.trace(m@flip(n)))
    D = np.abs(np.linalg.eigvalsh(m-n)).sum()/2
    F = np.linalg.svd(root(m)@root(n), compute_uv=False).sum()
    need(F >= r-tol and F*F >= np.trace(m@n).real-tol, "overlap")
    k = rank(m+n)
    need((np.linalg.matrix_rank(m-n, tol)==rank(m)+rank(n)) == (k==rank(m)+rank(n)), "difference criterion")
    if D > tol:
        need((k == 2) == (np.trace((m+n)@(np.eye(4)-K@K)).real < tol),
             "support criterion")
    return k, rank(m)+rank(n)-k, D, F


def test_spectra():
    for i in range(1, 65):
        s = a*i/64
        d = s/2
        u = state(0., 0., sqrt((a-s)*(b-s)))
        v = state(d, d, sqrt((a-d)*(b-d)))
        for M in (u, v):
            check(np.linalg.eigvalsh(M), [0., 0., s, 1-s])
        need(np.linalg.norm(v@N-N@v) > tol, "number symmetry control")
        h = v.copy()
        h[0, 3] = h[3, 0] = 0
        check(h@N, N@h)
        need(rank(h) == 3, "block diagonal rank")
        check(sum(abs(np.linalg.eigvalsh(h-v)))/2, d)
        compare(u, v)
    A = Q(8, 67)
    B = 1-A
    need((B-A)**2 == Q(2601, 4489), "exact overlap square")
    need(A/2 == Q(4, 67) and 1-A == Q(59, 67), "table")
    print("64 sharp / nonsharp isospectral comparisons and number-symmetry controls")
    print("At s=8/67, sharp weights (0,1,0), nonsharp (4,59,4)/67")


def parity_pair(s, D, x):
    d = s/2
    return [state(d, sqrt(d*d-(x/2)**2)+1j*sign*x/2,
                  sqrt((b-d)*(a-d)-((D-x)/2)**2)+1j*sign*(D-x)/2)
            for sign in (1, -1)]


def matched():
    s = D = 4/67
    F = s+sqrt((1-s)**2-D*D)
    x = 2*s*D*F/(D*D+F*F)
    need(0 < x < D, "nonzero reflected distances")
    P = [state(0, 0, sqrt((a-s)*(b-s)-(D/2)**2)+1j*sign*D/2)
         for sign in (1, -1)]
    A = parity_pair(s, D, 0.)
    B = parity_pair(s, D, x)
    print("Pair      joint  common  trace distance  root fidelity  Tr(rho sigma)")
    for name, pair, expected in (("sharp", P, 2), ("shared", A, 3), ("disjoint", B, 4)):
        m, n = pair
        k, j, dist, fid = compare(m, n)
        for v in pair:
            check(np.linalg.eigvalsh(v), [0,0,s,1-s])
        check([k,j,dist,fid], [expected,4-expected,D,sqrt(1-D*D) if k==2 else F])
        print(f"{name:8}  {k:3}  {j:6}  {dist:14.10f}  {fid:13.10f}  {np.trace(m@n).real:.10f}")
    check(P[0]-P[1], A[0]-A[1])
    check(np.trace(P[0]@P[1]), np.trace(A[0]@A[1]))
    check(np.diag(A[0]), np.diag(B[0]))
    e = np.array([1., 0., 0., 1.])/sqrt(2)
    for m in A:
        check(m@e, s*e)
        need(np.linalg.eigvalsh(m-s*np.outer(e,e))[0] > -tol, "common mass")
    print(f"Reflected even distance {x:.10f}, shared weight {s:.10f} vs 0")
    for m, n in (A, B):
        check(np.linalg.det(m-n), np.linalg.det(m+n))
    check(np.linalg.det(B[0]-B[1]), x*x*(D-x)**2)
    print(f"Difference determinants shared 0, disjoint {x*x*(D-x)**2:.12g}")


    # Weights are diagnostics only. No physical prior is part of the model.
    def weighted(pair, p):
        m,n = pair
        return np.abs(np.linalg.eigvalsh(p*m-(1-p)*n)).sum()
    for i in range(1,100):
        p = i/100
        if i == 50:
            check(weighted(A,p), weighted(B,p))
        else:
            need(weighted(A,p) > weighted(B,p)+tol, "weighted ordering")
    print(f"Weighted trace norm at 1/3: shared {weighted(A,1/3):.10f}, disjoint {weighted(B,1/3):.10f}")
    for i in range(1,33):
        v = D*i/32
        f = s + sqrt((1-s)**2 - v*v)
        for share, e in ((1,0.), (0,2*s*v*f/(v*v+f*f))):
            pair = parity_pair(s,v,e)
            check(compare(*pair),[4-share,share,v,f])
    print("32 matched distances, 99 diagnostic weights pass")


def overlap_controls():
    for i in range(1, 65):
        d = a*i/65
        m, n = [state(d, sign*d, sign*sqrt((b-d)*(a-d))) for sign in (1,-1)]
        k, j, _, F = compare(m, n)
        check([k,j,F,np.trace(m@n)], [4,0,r,r*r])
    # Different spectra make the alternatives distinct even taken separately.
    d1, d2 = 1/67, 3/67
    m = state(d1, d1, sqrt((b-d1)*(a-d1)))
    n = state(d2, -d2, -sqrt((b-d2)*(a-d2)))
    k, j, D, F = compare(m, n)
    check([k,j], [4,0])
    need(F > r and abs(np.trace(m@m)-np.trace(n@n)) > tol, "asymmetric control")
    print(f"64 mixed disjoint minimizers, root fidelity {r:.10f}")
    print(f"Unequal spectra, joint {k}, common {j}, D={D:.10f}, F={F:.10f}")
    # Invariance under number phases also allows distinct rank-four states.
    u = a*b
    m,n = [state(u,0,c*u) for c in (.25,.5)]
    for v in (m,n):
        check(N@v, v@N)
    check(compare(m,n)[:2], [4,4])
    # Balanced counterexample to the rank-two implication.
    e, f = np.eye(4)[[0,3]]
    m,n = [np.outer(e+t*f,e+t*f)/2 for t in (1,-1)]
    for v in (m,n):
        check(np.trace(v.reshape(2,2,2,2), axis1=1,axis2=3),np.eye(2)/2)
        check(np.trace(v@K@K),0)
    need(rank(m+n)==2, "balanced control")


def random_controls():
    rng = np.random.default_rng(16122705)
    pauli = [np.array([[0.,1.],[1.,0.]]),Y,np.diag([1.,-1.])]
    basis = np.array([np.kron(x,y) for x in pauli for y in pauli])
    pi = np.kron(np.diag([b,a]),np.diag([a,b]))
    W = np.diag(1/np.sqrt(np.diag(pi)))
    def sample(boundary):
        h = np.tensordot(rng.normal(size=9),basis,axes=1)
        scale = -1/np.linalg.eigvalsh(W@h@W)[0]
        v = pi+h*scale*(1. if boundary else rng.uniform(.1,.85))
        validate(v)
        return v
    for i in range(256):
        m, n = sample(i%2), sample((i//2)%2)
        k,j,D,F = compare(m,n)
        need(k==4 and j>=2, "joint support")
        need((np.linalg.matrix_rank(m-n, tol)==rank(m)+rank(n)) == (j==0), "rank test")
    print("256 general complex pairs, spin flip, ranks and overlap bounds pass")


if __name__ == "__main__":
    test_spectra()
    matched()
    overlap_controls()
    random_controls()
    print("Seed 16122705. Absolute tolerance 1e-10. PASS")
