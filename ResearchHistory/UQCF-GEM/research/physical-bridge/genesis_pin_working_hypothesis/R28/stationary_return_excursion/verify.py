from itertools import product, permutations
from fractions import Fraction as F
import sympy as s

# Integer radial recursion; divide all endpoints by total weight.
def radial(weights, simple):
    lo = hi = 0
    for w, flag in zip(weights, simple):
        lo, hi = max(0, lo-w, w-hi if flag else 0), hi+w
    return lo, hi

intervals = 0
for k in range(1, 5):
    for weights in product(range(5), repeat=k):
        if not sum(weights):
            continue
        for flags in product((False, True), repeat=k):
            expected = max(0, 2*max((w for w,f in zip(weights,flags) if f),default=0)-sum(weights))
            for p in (tuple(range(k)), tuple(reversed(range(k)))):
                assert radial([weights[i] for i in p],[flags[i] for i in p]) == (expected,sum(weights))
                intervals += 1

def eq(a,b):
    return all(s.simplify(x)==0 for x in a-b)

def rotation(c):
    t=s.sqrt(1-c*c)
    return s.Matrix([[c,-t],[t,c]])

def proj(v):
    return v*v.H/(v.H*v)[0]

cases = [
    ([1,2], [3,4], s.diag(1,-1), F(7,25)),
    ([1,2], [1,1], s.diag(1,-1), F(0)),
    ([1,2], [1,0], s.diag(1,-1), F(1)),
    ([1,1], [1,0], rotation(s.Integer(0)), F(0)),
    ([1,2,2], [3,4,0], s.diag(1,rotation(-s.Rational(9,16))), F(0)),
    ([1,2,2], [4,3,0], s.diag(1,-s.eye(2)), F(7,25)),
    ([0,1,1], [3,4,0], s.diag(1,rotation(-s.Rational(9,16))), F(0)),
    ([1,2,3,4], [1,1,1,1], s.diag(1,s.I,-1,-s.I), F(0)),
]
matrices = recovery = identity = labels = 0
for eig,v0,U,r in cases:
    n=len(eig); I=s.eye(n); rho=s.diag(*eig)/sum(eig); v=s.Matrix(v0); P=proj(v)
    assert eq(U.H*U,I) and eq(U*rho*U.H,rho)
    overlap=s.simplify((v.H*U*v)[0]/(v.H*v)[0]); rr=s.Rational(r.numerator,r.denominator)
    assert s.simplify(overlap*s.conjugate(overlap)-rr**2)==0
    D=U*P*U.H-P
    assert s.simplify(s.trace(D*D)-2*(1-rr**2))==0
    assert eq(D**3,(1-rr**2)*D)
    perm=I[:,::-1]
    assert eq(perm*D*perm.H,(perm*U*perm.H)*(perm*P*perm.H)*(perm*U.H*perm.H)-perm*P*perm.H)
    assert eq((s.I*U)*P*(s.I*U).H,U*P*U.H)
    assert eq(U.H*(U*P*U.H)*U,P)
    assert eq(U.H*(U*rho*U.H)*U,rho)
    for i,j in product(range(n), repeat=2):
        E=s.zeros(n); E[i,j]=1
        assert eq(U.H*(U*E*U.H)*U,E); recovery+=1
        assert eq(I*E*I,E); identity+=1
    for A,B in product((P,rho,U*P*U.H),repeat=2):
        assert s.simplify(s.trace(rho*A*B)-s.trace((perm*rho*perm.H)*(perm*A*perm.H)*(perm*B*perm.H)))==0; labels+=1
    matrices+=1
# Noncommuting diagnostic: reversible return alone does not guarantee stationarity.
rho=s.diag(1,2)/3; V=rotation(s.Integer(0))
assert not eq(V*rho*V.H,rho) and eq(V.H*V,s.eye(2))
print(f'interval/order checks={intervals}; exact attaining matrix cases={matrices}; matrix-unit return={recovery}; identity controls={identity}; relabeled mixed moments={labels}; nonstationary rejection=1')
