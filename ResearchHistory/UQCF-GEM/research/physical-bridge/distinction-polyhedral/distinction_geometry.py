"""Exact controls for the finite-dimensional trace norm criterion. Python 3 + SymPy."""
from sympy import Matrix, eye, diag, sqrt, I, Rational as Q, simplify, trace, kronecker_product as kron, symbols, factor
from itertools import combinations
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
def comm(a,b):return a*b-b*a
def norm2(a):return simplify(trace(a.H*a))
def tri(rs):
    a,b,c=rs
    return comm(a-b,b-c)
def td(a,b):
    return simplify(sum(abs(simplify(v))*m for v,m in (a-b).eigenvals().items())/2)
pairs=list(combinations(range(3),2))
c=[(eye(3)-eye(3)[:,i]*eye(3)[:,i].T)/2 for i in range(3)]
q=[diag((eye(2)+x*X+y*Y+sqrt(Q(2,3))*Z)/2,0)
   for x,y in [(1/sqrt(3),0),(-1/(2*sqrt(3)),Q(1,2)),(-1/(2*sqrt(3)),-Q(1,2))]]
for rs in [c,q]:
    assert all(trace(r)==1 and r.is_positive_semidefinite for r in rs)
    assert all(td(rs[i],rs[j])==Q(1,2) for i,j in pairs)
    assert Matrix.hstack(*[v for r in rs for v in r.nullspace()]).rank()==3
    print('pair distances 1/2, zero common support, triangle norm squared',norm2(tri(rs)),'midpoint',td(rs[0],(rs[1]+rs[2])/2))
assert norm2(tri(c))==0 and norm2(tri(q))>0
assert td(c[0],(c[1]+c[2])/2)==Q(1,2)
assert td(q[0],(q[1]+q[2])/2)==sqrt(3)/4
x,y=symbols('x y',real=True)
a,b,d=q
pencil=x*(a-b)+y*(b-d)
assert simplify(2*trace(pencil*pencil)-(x*x-x*y+y*y))==0
print('Quantum mixture trace norm squared = x^2-xy+y^2')
# All decision statistics transport both ways by replacing a label-independent factor.
core=[(eye(2)+X)/2,(eye(2)+Z)/2,eye(2)/2]
t=eye(2)/2
s=diag(Q(3,4),Q(1,4))
def extend(w):return [kron(r,w) for r in core]
a,b=extend(t),extend(s)
def reset(r,w):
    return kron(Matrix(2,2,lambda i,j:sum(r[2*i+k,2*j+k] for k in range(2))),w)
assert all(reset(r,s)==v and reset(v,t)==r for r,v in zip(a,b))
for rs,w in [(a,t),(b,s)]:
    assert tri(rs)==kron(tri(core),w**2)
    assert Matrix.hstack(*[v for r in rs for v in r.nullspace()]).rank()==4
assert [comm(a[i],a[j])!=comm(b[i],b[j]) for i,j in pairs]==[True,False,False]
assert norm2(tri(a))==Q(1,16) and norm2(tri(b))==Q(41,256)
print('Recoverable equivalence, changed pair AB alone. Triangle squared norms',norm2(tri(a)),norm2(tri(b)))
# PR 409 family. First state vs mixture of second and third.
def rho(t,c):
    v=Matrix([1,t,0])
    u=Matrix([1,0,c])
    return (u*u.T/c+(6-c-1/c)*v*v.T/(1+t*t))/6
r=[rho(Q(t),Q(c)) for t,c in [(1,1),(2,2),(-1,3)]]
m=r[0]-((1-x)*r[1]+x*r[2])
B=m[:2,:2]
rad=factor(trace(B)**2-4*B.det())
print('PR 409 squared upper eigenvalue separation',rad)
print('Upper determinant',factor(B.det()),'third entry',factor(m[2,2]))
curv=simplify(2*rad*rad.diff(x,2)-rad.diff(x)**2)
assert curv>0 and B.det().subs(x,0)<0
print('Positive curvature numerator',curv)
print('PASS')
