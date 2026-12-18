"""Q04-CROSS. Run with python3 -B check.py. No network or external files."""
from itertools import combinations
import sympy as sy
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

M, Q, I, diag = sy.Matrix, sy.Rational, sy.I, sy.diag


def clean(m):
    return m.applyfunc(lambda e: sy.cancel(sy.expand(e)))


def same(a, b):
    assert clean(a-b).is_zero_matrix is True


# Weighted coordinates for the original F18 and its competing fourth column.
X = M([[1]*4, [1, 1, I, I], [I, -I, I, -I]])
P = diag(Q(8, 9), Q(1, 24), Q(5, 72))
G = clean(X.H*P*X)
H = G.copy()
# Conjugate just the 13 overlap in the gauge with row 0 real, then undo gauge.
H[1, 3] = sy.cancel(G[1, 3].conjugate()*G[0, 3]/G[0, 3].conjugate())
H[3, 1] = H[1, 3].conjugate()
z = clean((X[:, :3].H*P).inv()*H[:3, 3])
Z = X.row_join(z)
eta = sy.cancel(1-(z.H*P*z)[0])
assert eta == Q(59, 89344)
K = clean(Z.H*P*Z)
K[4, 4] += eta
J = [0, 1, 2, 4]
same(K.extract(J, J), H)
ell = M([1, -1, -1, 1, 0])
assert K.nullspace() == [ell] and X.rank() == 3
pairs = list(combinations(range(5), 2))
assert all(K[j, j] == 1 for j in range(5))
assert all(0 < sy.cancel(abs(K[i, j])**2) < 1 for i, j in pairs)
print("F18 ranks 3, 4. Residual squared", eta, "and all ten overlaps nonzero.")

# Independent reconstruction of Hermitian forms on the 4D span.
# In basis 0124, C gives all five columns. M0 is the matrix of form values.
C = clean(H.inv()*K[J, :])
same(C.H*H*C, K)
a = sy.symbols("a:16", real=True)
M0 = diag(*a[:4])
for r, (i, j) in enumerate(combinations(range(4), 2)):
    M0[i, j] = a[4+2*r] + I*a[5+2*r]
    M0[j, i] = M0[i, j].conjugate()
R = clean(C.H*M0*C)
signs = diag(1, -1)
equations = []
for pair in pairs:
    g, h = K.extract(pair, pair), R.extract(pair, pair)
    # The compression commutes with the signed difference on that pair plane.
    for e in clean(h*signs*g - g*signs*h):
        equations.extend(e.as_real_imag())
A, rhs = sy.linear_eq_to_matrix(equations, a)
assert rhs.is_zero_matrix and A.rank() == 14
for v in A.nullspace():
    h = clean(R.subs(dict(zip(a, v))))
    D = diag(*h.diagonal())
    same(2*h, D*K+K*D)
    assert len(set(h.diagonal()[:4])) == 1
print("Ten signed-plane tests on 16 real variables have rank 14. Two parameters b,c.")

# Check the full solution and the rank-three example using exact arithmetic.
b, c, x = sy.symbols("b c x", real=True)
D = diag(b, b, b, b, c)
L = clean((D*K + K*D)/2)
same(L*ell, sy.zeros(5, 1))
same(C.H*L.extract(J, J)*C, L)
for pair in pairs:
    g = K.extract(pair, pair)
    for h in [L.extract(pair, pair), (K-L).extract(pair, pair)]:
        same(h*signs*g, g*signs*h)
s = sy.sqrt(eta)
b0, c0 = (1-s)/2, (1+s)/2
R0 = L.subs({b: b0, c: c0}).extract(J, J)
polynomial = (R0-x*H).det(method="berkowitz")/H.det()
assert sy.expand(polynomial-x*(x-1)*(x-b0)**2) == 0
print("Exact branch spectra {0,1,b,b} and {0,1,1-b,1-b}. Both ranks 3. Ten pairs pass.")

# Verify the commutator identity for either possible mixture rank.
# Choose a basis diagonalizing sigma and rephase its axes to make f real.
t = sy.symbols("t", positive=True)
for r in [2, 3]:
    u = M(sy.symbols("u:"+str(r), real=True))
    f = u.col_join(M([t]))
    m = sy.eye(r+1)[:, r]
    sigma = diag(*sy.symbols("p:"+str(r), positive=True), 0)
    delta = f*f.T-sigma
    Y = f*m.T+m*f.T
    lhs = (delta*Y-Y*delta)[:r, :]
    # Keep ||f||^2 symbolic so this identity is polynomial.
    rhs = (((f.T*f)[0]*sy.eye(r+1)-sigma)*f*m.T)[:r, :]
    same(lhs, rhs)
print("Mixture commutator identity exact for ranks 2 and 3.")

# Numerical illustrations only. Each sector is represented on its occupied range.
def num(mat):
    return np.array(mat.evalf(28).tolist(), dtype=complex)


def outer(v):
    return np.outer(v, v.conj())


def normhalf(mat):
    return 0.5*np.abs(np.linalg.eigvalsh(mat)).sum()


def factor(effect):
    vals, vecs = np.linalg.eigh(effect)
    assert min(vals) >= -1e-12
    keep = vals > 1e-12
    return np.sqrt(vals[keep, None])*vecs[:, keep].conj().T


F = np.vstack([np.sqrt(num(P))@num(Z), np.array([0, 0, 0, 0, float(s)])])
assert np.max(abs(F.conj().T@F-num(K))) < 1e-13
states = [outer(v) for v in F.T]
B = np.diag([float(b0)]*3+[float(c0)]).astype(complex)
B[:3, 3] = F[:3, 4]/2
B[3, :3] = F[:3, 4].conj()/2
ident = np.eye(4)


def test(effect, k):
    old, new = factor(ident-effect), factor(effect)
    assert new.shape[0] == k
    V = np.vstack([old, new])
    assert np.max(abs(V.conj().T@V-ident)) < 1e-12
    assert np.max(abs((V@F).conj().T@(V@F)-num(K))) < 1e-12

    def retained(d):
        return sum(normhalf(M@d@M.conj().T) for M in [old, new])

    losses = [normhalf(d)-retained(d) for i, j in pairs for d in [states[i]-states[j]]]
    assert min(losses) > -1e-12
    if k <= 2:
        assert max(losses) > 1e-7
    else:
        assert max(losses) < 1e-12
    print(f"k={k} largest pair loss {max(0.0, max(losses)):.9f}")
    if k == 3:
        assert old.shape[0] == 3
        assert np.max(abs(F.conj().T@effect@F-num(L.subs({b: b0, c: c0})))) < 1e-12
        for r in [2, 3, 4]:
            for S in combinations(range(4), r):
                d = states[4]-sum(states[i] for i in S)/r
                before, after = normhalf(d), retained(d)
                assert before-after > 1e-10
                if S in [(0, 1), (0, 1, 2, 3)]:
                    print(f"  uniform {S} vs 4: {before:.9f} to {after:.9f}")
        print("  All 11 uniform mixtures with at least two original rays lost distance.")
    if k == 4:
        d = states[4]-sum(states[:4])/4
        assert abs(normhalf(d)-retained(d)) < 1e-12


for k in [1, 2]:
    test(np.diag([0.3]*k+[0]*(4-k)), k)
test(B, 3)
test(0.3*ident, 4)
print("PASS")
