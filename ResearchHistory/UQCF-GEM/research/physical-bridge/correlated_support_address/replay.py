"""Conditional audit of the archived raw pair, not a native caller.
Python 3, NumPy, SymPy. All probabilities are conditional on the weak ray.
"""
import itertools
import numpy as np
import sympy as s

I = np.eye(3, dtype=complex)
e0, e1, e2 = I
P = lambda v: np.outer(v, v.conj())
dag = lambda a: a.conj().T
q = e0
K = (I + P(q)) / np.sqrt(2)
# Source raw_blocks projected onto old-pointer support span(x,u).
chi = np.sqrt([3, 2, 6]) / np.sqrt(11)
C = (I - P(chi))[1:, 1:]
C /= np.trace(C)
checks = 0
maxerr = 0.0
def ck(a, b):
    global checks, maxerr
    err = float(np.max(np.abs(np.asarray(a) - np.asarray(b))))
    assert err < 1e-10, err
    maxerr = max(maxerr, err)
    checks += 1

ck(C, np.array([[9, -np.sqrt(12)], [-np.sqrt(12), 5]]) / 14)
def post(x, u, z):
    n = (x + u + z) / np.sqrt(3)
    B = np.column_stack([np.kron(K @ x, n), np.kron(K @ u, z)])
    raw = B @ C @ dag(B)
    d = np.trace(raw).real
    return raw / d, d

# Four quiet frames, with common coordinate-phase rotations.
# The token is identical: q is the same ray in every frame.
bases = [(e1,e2,e0), (e2,e1,e0), (e0,e1,e2), (e0,e2,e1)]
quiet = []
for x,u,z in bases:
    ck(abs(np.vdot(q,x))**2 + abs(np.vdot(q,u))**2,
       0 if abs(np.vdot(q,z)) > .5 else 1)
    for f in itertools.product(range(3), repeat=3):
        U = np.diag(np.exp(2j*np.pi*np.array(f)/3))
        r,d = post(U@x,U@u,U@z)
        ck(np.trace(r), 1)
        ck(d, 1/2 if abs(np.vdot(q,z)) > .5 else 41/28)
        quiet.append(r)
D = sum(quiet)/len(quiet)
diagonal = [6/41]*3 + [1/7,3/56,193/2296,1/7,193/2296,3/56]
ck(D, np.diag(diagonal))
ck(np.linalg.eigvalsh(D)[0], 3/56)

# The archived focus, expressed with q held fixed.
x = (e0+e1)/np.sqrt(2); z = (e0-e1)/np.sqrt(2); u = e2
active,d = post(x,u,z)
ck(d,55/56)
W = np.diag(1/np.sqrt(diagonal))
L = np.linalg.eigvalsh(W@active@W)[-1]
exact = 7337/1930 + np.sqrt(3172034217)/21230
ck(L,exact)
assert np.linalg.eigvalsh(L*D-active)[0] > -1e-10

# Independently check the exact 2x2 generalized eigenvalue calculation.
J = s.eye(3); a,b,c = J.columnspace()
X=(a+b)/s.sqrt(2); Z=(a-b)/s.sqrt(2); U=c
T=(J+a*a.T)/s.sqrt(2)
M=s.Matrix.hstack(s.kronecker_product(T*X,(X+U+Z)/s.sqrt(3)),
                   s.kronecker_product(T*U,Z))
Cex=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
Dinv=s.diag(*[1/v for v in ([s.Rational(6,41)]*3+[s.Rational(1,7),s.Rational(3,56),s.Rational(193,2296),s.Rational(1,7),s.Rational(193,2296),s.Rational(3,56)])])
G=s.simplify(M.T*Dinv*M)
assert G == s.diag(s.Rational(5206,579),s.Rational(3647,772))
tr=s.trace(Cex*G)/s.Rational(55,56)
det=(Cex*G).det()/s.Rational(55,56)**2
assert tr==s.Rational(7337,965) and det==s.Rational(75945128,10243475)

# Two separate existing carrier projector tests, no simultaneous reference.
n=(x+u+z)/np.sqrt(3)
for f,expected,ray in [(I-P(z),6/11,K@x),(I-P(n),4/33,K@u)]:
    B=np.kron(I,f)
    r=B@active@dag(B)
    prob=np.trace(r).real
    ck(prob,expected)
    marginal=np.einsum("aibi->ab",r.reshape(3,3,3,3))/prob
    ck(marginal,P(ray)/np.vdot(ray,ray))
    ck(np.trace(marginal@marginal),1)

rng=np.random.default_rng(20261214)
for _ in range(100):
    H=rng.normal(size=(9,9))+1j*rng.normal(size=(9,9))
    F=H@dag(H); F/=np.linalg.eigvalsh(F)[-1]
    p=np.trace(F@active).real; m=np.trace(F@D).real
    assert m+1e-12 >= p/L
    assert max(np.trace(F@r).real for r in quiet)+1e-12 >= p/L
    checks+=2
print("quiet preparations",len(quiet),"minimum eigenvalue",np.linalg.eigvalsh(D)[0])
print("focused density",d,"max ratio",L,"quiet lower bound",1/L)
print("separate herald probabilities",6/11,4/33)
print("checks",checks,"max residual",maxerr)
