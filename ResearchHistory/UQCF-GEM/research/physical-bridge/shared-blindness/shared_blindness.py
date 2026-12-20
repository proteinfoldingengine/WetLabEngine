"""Exact checks, Python 3 and SymPy. Run with assertions enabled."""
import sys,io
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'partner-order'))
with redirect_stdout(io.StringIO()):
    from partner_order import X,Y
from sympy import Matrix, Rational, I, eye, zeros, diag, trace, kronecker_product as kron, Symbol, sqrt
from itertools import combinations
def sig(v):
    a,b,c=v
    return Matrix([[c,a-I*b],[a+I*b,-c]])
def centered(D):return D*D-eye(D.rows)*trace(D*D)/D.rows
def span(V):return Matrix.hstack(*(v-V[0] for v in V[1:]))
def commdim(ds):
    E=eye(ds[0].rows)
    return E.rows**2-Matrix.vstack(*(kron(d,E)-kron(E,d.T) for d in ds)).rank()
Z=diag(1,1,-1,-1)
L=[diag(sig(x),sig(y))/4 for x,y in zip(X,Y)]
D=[r-L[0] for r in L[1:]]
assert commdim(D)==2
for i,j in combinations(range(4),2):
    d=L[i]-L[j]
    W=centered(d)
    assert W==W[0,0]*Z and W[0,0]>0
    assert trace(d*Z)==0 and Z*d==d*Z
A=span(X);B=span(Y)
assert A.rank()==B.rank()==3
T=B*A.inv()
G=T.T*T
assert (eye(3)-G).is_positive_definite
u=Symbol('u')
roots=G.charpoly(u).as_poly().intervals(eps=Rational(1,10**10))
assert len(roots)==3
assert all(0<a<b<1 and n==1 for (a,b),n in roots)
for (a,b),_ in roots:
    print('Squared ratio bracket',a,b,'Y fraction',float(sqrt(a)/(1+sqrt(a))))
print('Original: both ranks 3, commutant dimension 2, six centered squares verified')
# A common line can be blind without the entire commutant being blind.
P=sig([1,0,0]);Q=sig([0,0,1])
D1=diag(2*P,Q); D2=diag(2*Q,zeros(2))
F=diag(zeros(2),Q)
for d in [D1,D2,D1-D2]:
    assert centered(d)==centered(d)[0,0]*Z and centered(d)[0,0]>0
    assert trace(Z*d)==0 and F*d==d*F
assert trace(F*D1)==2
assert all((eye(4)/4+d/16).is_positive_definite for d in [D1,D2])
print('Larger commutant control',commdim([D1,D2]))
# One independent direction is insufficient.
H=diag(2,-1,-1)
assert trace(H*centered(H))==6
assert (eye(3)/3+H/12).is_positive_definite
# Two contrasts but no common line.
J=diag(-1,2,-1)
assert Matrix.hstack(centered(H).reshape(9,1),centered(J).reshape(9,1)).rank()==2
assert (eye(3)/3+J/12).is_positive_definite
print('Single direction and no-shared-line controls passed')
print('PASS')
