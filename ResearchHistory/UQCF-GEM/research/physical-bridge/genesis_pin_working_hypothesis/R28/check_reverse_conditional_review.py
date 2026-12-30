"""Independent arithmetic implementation of named reverse conditional controls.
Uses rational coefficient rows and explicit scalar sums; no SymPy or projector-leg imports.
This is coordinator corroboration, not an independent scientific review.
"""
from fractions import Fraction as F
from itertools import product
def mat(r,c):return [[F(0) for j in range(c)] for i in range(r)]
def vec(n,i):return [F(i==j) for j in range(n)]
def add(*xs):return [sum(v) for v in zip(*xs)]
def scale(a,v):return [a*x for x in v]
def outer(v,w):return [[x*y for y in w] for x in v]
def plus(*m):return [[sum(a) for a in zip(*r)] for r in zip(*m)]
def pr(v):return [[x*y/sum(z*z for z in v) for y in v] for x in v]
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def T(A):return [list(c) for c in zip(*A)]
I=[vec(3,i) for i in range(3)];z,x,u=I
E=[vec(5,i) for i in range(5)];f0,f1,f2,f3,f4=E
a=add(f1,scale(-1,f3));b=add(f1,f4);c=add(f2,scale(-1,f3));d=add(f2,scale(-1,f4))
Z=outer(z,f0)
X=plus(outer(scale(F(1,2),z),a),outer(scale(F(1,2),x),b))
Y=plus(outer(scale(F(1,3),z),c),outer(scale(F(1,3),x),d),outer(scale(F(1,3),u),add(f2,scale(2,f4))))
W=[Z,X,Y]
def record_cross(P,Q):
    return [[sum(P[k][i]*Q[k][j] for k in range(3)) for j in range(5)] for i in range(5)]
N=[[6*v for v in r] for r in record_cross(X,Y)]
L=[[3*v for v in r] for r in record_cross(Z,Y)]
assert N==plus(outer(a,c),outer(b,d))
assert L==outer(f0,c)
assert mul(mul(T(N),N),[[v] for v in c])==[[v] for v in add(scale(5,c),scale(4,d))]
assert sum(v*w for v,w in zip(a,c))==1
P0=pr(f0);Pp=plus(pr(f1),pr(add(f3,scale(-1,f4))));Pm=plus(pr(f2),pr(add(f3,f4)))
Ap=pr(add(scale(-1,z),x,scale(-2,u)));Am=plus(pr(add(z,x)),pr(u))
assert plus(P0,Pp,Pm)==E
def eff(terms):
    # Use direct component summation over all C,E coordinates and logical labels.
    return [[sum(W[i][p][q]*A[p][r]*B[q][s]*W[j][r][s]
                 for A,B in terms for p,q,r,s in product(range(3),range(5),range(3),range(5)))
             for j in range(3)] for i in range(3)]
assert eff([(mat(3,3),P0),(Ap,Pp),(Am,Pm)])==pr(u)
relax=eff([(Ap,plus(P0,Pp)),(Am,Pm)])
assert relax==[[F(1,6),0,0],[0,0,0],[0,0,1]]
assert all(mul(mul(p,N),p)==mat(5,5) and mul(mul(p,L),p)==mat(5,5) for p in [P0,Pp,Pm])
# Actual two-outcome L-only test has nonzero N diagonal compression.
q=plus(Pp,Pm);assert mul(mul(q,L),q)==mat(5,5)
assert mul(mul(q,N),q)==N
assert mul(mul(plus(P0,Pp),N),plus(P0,Pp))==mat(5,5)
assert mul(mul(plus(P0,Pp),L),plus(P0,Pp))!=mat(5,5)
print('Fraction direct contraction: W coefficient crosses, cyclic identity, both separate binary controls, full three-way U, relaxed binary diag(1/6,0,1) PASS')
