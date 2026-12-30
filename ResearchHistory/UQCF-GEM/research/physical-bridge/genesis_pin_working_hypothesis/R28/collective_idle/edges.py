"""Exact reconstruction coefficients for a tetrahedron. Python 3 + SymPy."""
import sympy as s
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions')
r=s.Rational
sqrt=s.sqrt
k=s.kronecker_product
I=s.eye(2)
Z=s.diag(1,-1)
X=s.Matrix([[0,1],[1,0]])
Y=s.I*X*Z
def eq(A,B):
    M=A-B
    if isinstance(M,s.MatrixBase):assert all(s.simplify(v)==0 for v in M)
    else:assert s.simplify(M)==0
def proj(v):return (v*v.H).applyfunc(s.expand)
phase=(-1+s.I*sqrt(3))/2
p=[proj(I[:,0])]+[proj(s.Matrix([1,sqrt(2)*phase**j])/sqrt(3)) for j in range(3)]
O=proj(s.Matrix([1,0,0,1])/sqrt(2))
avg=s.eye(4)/4
eq(sum((k(P,I)*O*k(P,I) for P in (I,X,Y,Z)),s.zeros(4))/4,avg)
eq(sum((k(a.T,a) for a in p),s.zeros(4)),r(2,3)*(s.eye(4)+2*O))
pairs=[a-b for a,b in combinations(p,2)]
for a in pairs:eq(a*a,r(2,3)*I)
eq(r(3,16)*sum((k(a.T,a) for a in pairs),s.zeros(4)),O-avg)
assert r(3,16)*sum((k(a,a) for a in pairs),s.zeros(4))!=O-avg
print('Normalized Bell reconstruction, transpose control and Pauli averaging pass.')
coef=r(1,2)*r(3,16)*6*(2*sqrt(r(2,3)))*2
eq(coef,3*sqrt(6)/4)
eq(2/(r(8,3)*coef),1/sqrt(6))
eq(1/sqrt(6)/sqrt(r(2,3)),r(1,2))
print('Six-edge maximum bound coefficient 1/sqrt(6). Fraction coefficient 1/2.')
