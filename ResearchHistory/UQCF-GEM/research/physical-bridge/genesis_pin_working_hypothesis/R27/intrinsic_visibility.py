"""Exact identities for phase sensitivity and the sharp masking control."""
import sympy as s
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
I=s.I
r=s.sqrt
R=s.Rational
def clean(A):return A.applyfunc(s.simplify)
def proj(x):return clean(x*x.H/(x.H*x)[0])
e,f,g=[s.eye(3)[:,i] for i in range(3)]
x=8*e+r(3)*(1+I)*f/2
y=r(3)*(I-1)*f/2
z=r(5)*g
q=[(x+a*y+b*z)/r(72) for a,b in product([-1,1],[1,-1])]
assert (x.H*y)[0].expand()==3*I/2
assert clean(sum((proj(v) for v in q),s.zeros(3))*18-
             (x*x.H+y*y.H+z*z.H))==s.zeros(3)
for axis,pairs in [(z,[(0,1),(2,3)]),(y,[(0,2),(1,3)]),(x,[(0,3),(1,2)])]:
    P=proj(axis)
    for i,j in pairs:
        assert s.Matrix.hstack(q[i],q[j],axis).rank()==2
        delta=proj(q[i])-proj(q[j])
        assert clean(P*delta*P)==clean((s.eye(3)-P)*delta*(s.eye(3)-P))==s.zeros(3)
A,B=proj(y),proj(x)
c2=R(3,131)
assert clean(A*B).trace().simplify()==c2
C=clean(I*(A*B-B*A)/r(c2*(1-c2)))
assert clean(C*C)==s.eye(3)-proj(z)
scores=[s.simplify((v.H*C*v)[0]) for v in q]
assert scores[0]==scores[1]==-scores[2]==-scores[3] and scores[0]**2==R(2,27)
print('Intrinsic normalized commutator scores',scores)
# Real two-dimensional check in the y,x span after rephasing x.
c,d=r(c2),r(1-c2)
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
u,v=s.Matrix([c,d]),s.Matrix([d,-c])
assert clean(u*v.T+v*u.T-(d*d-c*c)*X-2*c*d*Z)==s.zeros(2)
print('Complementary phase visibility lower bound',s.simplify(1/(2+d/c)),float(1/(2+d/c)))
# Joint amplitudes as matrices. Both marginals are diagonal here.
def encode(w):
    return s.diag((w[0]+I*w[2])/r(2),(w[0]-I*w[2])/r(2),w[1])
assert clean(s.Matrix.hstack(*[encode(a).reshape(9,1) for a in (e,f,g)]).H*
             s.Matrix.hstack(*[encode(a).reshape(9,1) for a in (e,f,g)]))==s.eye(3)
for marginal in [lambda m:m*m.H,lambda m:(m.H*m).T]:
    base=s.diag(R(69,144),R(69,144),R(1,24))
    for w in q:assert clean((marginal(encode(w))-base).applyfunc(s.expand))==s.zeros(3)
    target=clean(marginal(encode(g)))
    assert target==s.diag(R(1,2),R(1,2),0)
    assert sum(abs(j) for j in (base-target).diagonal())/2==R(1,24)
print('Four originals hidden on both sides. Line 4 distance exactly 1/24 on each.')
# Three equal local states for every input, without losing the joint Gram.
T=s.zeros(27,3)
for j,k in product(range(3),repeat=2):
    T[9*k+3*((k+j)%3)+(k+2*j)%3,j]=1/r(3)
assert T.H*T==s.eye(3)
for i,j in product(range(3),repeat=2):
    for a in range(3):
        M=s.zeros(3)
        for t,u in product(product(range(3),repeat=3),repeat=2):
            if any(t[h]!=u[h] for h in range(3) if h!=a):continue
            M[t[a],u[a]]+=T[9*t[0]+3*t[1]+t[2],i]*T[9*u[0]+3*u[1]+u[2],j]
        assert M==int(i==j)*s.eye(3)/3
print('Three-share control: all 27 single-part matrix-unit tests passed.')
print('PASS')
