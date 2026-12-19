"""Exact matrix controls with illustrative entropy values. Python 3 + SymPy."""
from sympy import Matrix, eye, Rational as Q, kronecker_product as kron, zeros, sqrt, trace, simplify
from math import log2

I=eye(2)
X=Matrix([[0,1],[1,0]])
Z=Matrix.diag(1,-1)
x,z=Q(3,5),Q(4,5)
r=[(I+s*x*X+z*Z)/2 for s in [1,-1]]
D=r[0]-r[1]
assert D**2==x**2*I
U=D/x
assert U==X and U.H*U==I
def calc(A,U,p):
    return [((1-p)*a+p*U*a*U.H) for a in A]
def common(A):
    N=[v for a in A for v in a.nullspace()]
    return A[0].rows-(Matrix.hstack(*N).rank() if N else 0)
def H(p):
    return -sum(float(t)*log2(float(t)) for t in (p,1-p) if t)
def check(A,B):
    n=A[0].rows
    assert A[0]-A[1]==B[0]-B[1]
    assert (A[0]+A[1]).rank()==(B[0]+B[1]).rank()==n
    assert common(A)==0 and common(B)==n
    assert all(a.trace()==1 and a.is_positive_semidefinite for a in A+B)

for p in [Q(1,10000),Q(1,100),Q(1,2)]:
    b=calc(r,U,p)
    check(r,b)
    assert all(t.det()==p*(1-p)*z*z for t in b)
    radius=sqrt(x*x+((1-2*p)*z)**2)
    chi=H((1+z)/2)-H((1+(1-2*p)*z)/2)+H((1+radius)/2)
    print('p',p,'shared dimension',common(b),'Holevo loss bits',round(chi,10))
b=calc(r,U,Q(1,2))
w=1-x
gap=(1-z)/2
assert all((a-w*I/2).is_positive_semidefinite for a in b)
assert ((I-r[0]+I-r[1])/2-gap*I).is_positive_semidefinite
assert (b[0]-b[1])==x*X
assert (1+sqrt(x*x+Q(1,4)*z*z))/2==(5+sqrt(13))/10
print('w',w,'gap',gap,'lower bound bits',-log2(float(1-gap*w)))
print('3:1 guessing, input',(5+sqrt(13))/10,'output',Q(4,5))
# Environment with no label information. The same label appears in both blocks with reversed sign.
a=[(eye(4)+s*x*kron(Z,X)+z*kron(I,Z))/4 for s in [1,-1]]
V=kron(I,X)
ks=[eye(4)/sqrt(2),V/sqrt(2)]
assert sum((k.H*k for k in ks),zeros(4))==eye(4)
b=calc(a,V,Q(1,2))
check(a,b)
for t in a:
    env=Matrix(2,2,lambda i,j:trace(ks[i]*t*ks[j].H))
    assert env==I/2
print('Four-dimensional control, environment I/2 for both, shared dimension',common(b))
print('PASS')
