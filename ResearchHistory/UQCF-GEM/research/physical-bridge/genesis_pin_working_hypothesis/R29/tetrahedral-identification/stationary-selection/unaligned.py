"""Exact checks for the complex, pair-calibrated perturbation of the original instrument."""
import sympy as p
from sympy import Matrix as V, Rational as Q, I, sqrt, diag

S = [V(v) for v in ((-1,-1,-1), (-1,1,1), (1,-1,1), (1,1,-1))]
Z = V([[0,0,1], [0,0,-1], [-1,1,0]])
e = p.Symbol("epsilon", real=True)
R = ((p.eye(3)+e*Z/2)*(p.eye(3)-e*Z/2).inv()).applyfunc(p.cancel)
assert (R.T*R-p.eye(3)).applyfunc(p.cancel) == V.zeros(3)
assert R.subs(e,0) == p.eye(3)
assert R.diff(e).subs(e,0) == Z
assert R.diff(e,2).subs(e,0) == Z**2


def M(y):
    a,b,c = y
    return V([[0,c,p.conjugate(b)], [p.conjugate(c),0,a], [b,p.conjugate(a),0]])


def U(d):
    a,b,c = d
    return V([(a-b)/sqrt(8)+c*sqrt(Q(3,8)), (b-a)/sqrt(8)+c*sqrt(Q(3,8)), 0])


def w(s):
    return Q(2,3)*s.cross(U(diag(*s)*Q(3,10)*Z*s))


def clean(X):
    return X.applyfunc(lambda x:p.cancel(x.expand()))


wm = sum([w(s) for s in S], V.zeros(3,1))/4
K = [2*p.eye(3)] + [M(v) for v in p.eye(3).columnspace()]  # common 1/sqrt(6) removed
total = V.zeros(4)
residuals = []
repeats = []
sample = Q(1,100)
for s in S:
    a,b,c = s
    t = R*s
    z = Q(3,10)*Z*s
    u = clean(w(s)-s*s.dot(wm))
    D1 = diag(*s)*z
    D2 = -c/12*V([1,1,-2])
    D = e*D1 + e**2*D2
    assert p.expand(sum(D)) == 0
    h2 = V([a/2-b/6,b/2-a/6,c/4])
    h = -s/4 + e*z/2 + e**2*h2
    alpha = Q(1,4)-e**2*c/24
    v = 3*t/16-h/4+I*e*u/2
    C = (Q(1,4)+e**2*c/12)*p.eye(3) + diag(*D) + M(h+I*U(D))
    B = V.vstack(V([[alpha]]).row_join(v.H),v.row_join(C))
    assert B == B.H
    total += B
    # With operators K_i/sqrt(6), F is the label output on I.
    F = sum((B[i,j]*K[i]*K[j] for i in range(4) for j in range(4)), V.zeros(3))/6
    residual = -(diag(*D)+M(I*U(D)))/6
    assert clean(F-p.eye(3)/4-M(t)/8-residual) == V.zeros(3)
    residuals.append(residual)
    assert clean(F.subs(e,0)-(2*p.eye(3)+M(s))/8)==V.zeros(3)
    assert clean(B.subs(e,0)-V([1,*s])*V([1,*s]).T/4)==V.zeros(4)
    # Full positivity and misalignment also checked directly at epsilon=1/100.
    B0 = clean(B.subs(e,sample))
    N = s*s.T/3
    assert clean((F*N-N*F).subs(e,sample))!=V.zeros(3)
    for j in range(1,5):
        assert p.simplify(B0[:j,:j].det()).is_positive
    second = sum((B[i,j]*K[i]*F*K[j] for i in range(4) for j in range(4)), V.zeros(3))/6
    repeats.append(p.cancel(p.trace(F.T*second).expand()/3))
    # Schur complement C-vv*/alpha has vanishing constant and linear terms.
    # Compute the leading coefficient using R(0), R'(0), R''(0) checked above.
    g = z + I*u
    v2 = Q(3,32)*Z**2*s-h2/4
    C2 = diag(0,0,c/4) + M(h2+I*U(D2))
    C1 = diag(*D1) + M(z/2+I*U(D1))
    assert clean(C-s*s.T/4-e*C1-e**2*C2) == V.zeros(3)
    assert clean(v.subs(e,0)-s/4) == V.zeros(3,1)
    assert clean(v.diff(e).subs(e,0)-g/2) == V.zeros(3,1)
    assert clean(v.diff(e,2).subs(e,0)-2*v2) == V.zeros(3,1)
    assert clean(C1-(s*g.H+g*s.T)/2) == V.zeros(3)
    L2 = clean(C2-g*g.H-s*v2.T-v2*s.T-c*s*s.T/24)
    assert L2 == L2.H
    minors = [p.expand(L2[:i,:i].det()) for i in range(1,4)]
    assert all(x.is_positive for x in minors)
    print(tuple(s), "leading Schur minors", *(str(x) for x in minors))
assert clean(total-p.eye(4)) == V.zeros(4)
print("Coefficient sum and positive Schur limits verified for all four labels")
# The channel acts by 5/6 on M(t) and 1/2 on the residuals.
def phi(X):
    return sum((k*X*k for k in K), V.zeros(3))/6


for s,X in zip(S,residuals):
    T = M(R*s)
    assert clean(phi(T)-5*T/6) == V.zeros(3)
    assert clean(phi(X)-X/2) == V.zeros(3)
    assert p.expand(p.trace(X)) == 0
    for r,Y in zip(S,residuals):
        assert p.cancel(p.trace(T.T*M(R*r))-2*s.dot(r)) == 0
        assert p.expand(p.trace(X.T*Y)) == 0
        assert p.expand(p.trace(T.T*Y)) == 0
print("All pair coefficients and both spectral factors verified exactly")
q=p.factor(Q(3,8)*2+Q(17,48)-3*sum(repeats))
gap=p.factor(Q(131,192)-q)
print("q deficit from 131/192",gap)
assert gap.subs(e,0)==0 and p.limit(gap/e**2,e,0)>0
assert Q(68225,100000)<q.subs(e,sample)<Q(131,192)
print("e=1/100 full rank unaligned, q =",q.subs(e,sample),p.N(q.subs(e,sample),15))
