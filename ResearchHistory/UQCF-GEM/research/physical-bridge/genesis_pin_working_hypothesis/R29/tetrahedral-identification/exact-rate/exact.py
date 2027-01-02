"""Symbolic checks of the finite bound, slope and common-channel obstruction."""
import sympy as p
from sympy import Matrix as V, Rational as Q, I, sqrt, diag
E=p.eye(3)
def M(v):
    a,b,c=v
    return V([[0,c,b],[c,0,a],[b,a,0]])
def skew(v):
    a,b,c=v
    return V([[0,-c,b],[c,0,-a],[-b,a,0]])
def U(x):
    a,b=x
    return V([[a,-b],[-b,-a]])
def zero(X):
    assert all(p.expand(t)==0 for t in X)
def n2(X):
    return sum(t**2 for t in X)
def realvec(x):
    return V(p.symbols(x+':3',real=True))
s=V.ones(3,1)
R=V.hstack(V([2,-1,-1])/sqrt(6),V([0,1,-1])/sqrt(2),s/sqrt(3))
zero(R.T*R-E)
def verify_block(X,factor):
    Y=R.T*X*R
    zero(Y[:2,:2]-p.trace(Y[:2,:2])*p.eye(2)/2-factor*U(Y[:2,2]))
d=realvec('d')
verify_block(M(d),-sqrt(2))
verify_block(diag(*d),1/sqrt(2))
a,b,x,y,u,v=p.symbols('a b x y u v',real=True)
w=V([x+I*u,y+I*v])
K=V.vstack((a*p.eye(2)-sqrt(2)*U(w)).row_join(w),w.T.row_join(V([[b]])))
F=(K*K.H).applyfunc(p.expand)
pol=V([x*x+u*u-y*y-v*v,-2*(x*y+u*v)])
zero(p.re(F[:2,2])-a*p.re(w)+sqrt(2)*pol-b*p.re(w))
zero(p.re(F[:2,:2])-p.trace(F[:2,:2])*p.eye(2)/2-U(-2*sqrt(2)*a*p.re(w)+pol/2))
assert p.expand(p.im(F[0,1])+3*p.im(w[0]*p.conjugate(w[1])))==0
assert p.expand(p.trace(F)-2*a*a-6*(x*x+y*y+u*u+v*v)-b*b)==0
r,L,m,P,W=p.symbols('r L m P W',real=True)
sol=p.solve([r+L-m+sqrt(2)*P-W,-sqrt(2)*r+L/sqrt(2)+2*sqrt(2)*m-P/2],[L,m])
assert p.expand(sol[L]+2*r/5+7*P/(5*sqrt(2))-4*W/5)==0
# Rational outward rounding in the finite inequality
s0=Q(1,64)
R0=Q(114,100)
assert (R0-(7/(5*sqrt(2))+sqrt(Q(49,50)+Q(16,25)))/2).is_positive
for z,cap in [(2,38),(3,49)]:
    assert (Q(cap,100)-z/(5*sqrt(3))-R0/8).is_positive
e0=Q(287,100)
assert 2+6*Q(38,100)**2<=e0
assert 1-s0-2*Q(49,100)**2-9*s0/2>=Q(433,1000)
assert Q(433,1000)>=Q(15,100)*e0
assert 1-3*s0>=Q(95,100)
assert (Q(347,1000)-2*sqrt(s0*2*e0/3)).is_positive
assert (Q(377,1000)-2*sqrt(3*s0*(1-Q(65,100)**2))-3*s0).is_positive
assert Q(95,100)*(1+Q(433,1000))-2*Q(377,1000)-Q(347,1000)>Q(1,4)
k=Q(3,8)
assert k**3/36==Q(3,2048)
assert Q(3,4)+Q(17,48)-4*k**3*2==Q(131,192)
print('Plane identities, block multiplication, rational constants and local gap passed')

# Direct expansion of the strength through second order for general real D,A.
D=V(3,3,p.symbols('D:9',real=True))
A=V(3,3,p.symbols('A:9',real=True))
D[2,:]=-D[0,:]-D[1,:]
diagA=diag(*A.diagonal())
off=(A+A.T)/2-diagA
H=[M(E[:,j]) for j in range(3)]
R=[diag(*D[:,j])+I*skew(A[:,j]) for j in range(3)]
def bracket(B,C):return B*C-C*B
first=second=0
for j,l in ((0,1),(1,2),(2,0)):
    C0=bracket(H[j],H[l])
    C1=bracket(H[j],R[l])+bracket(R[j],H[l])
    C2=bracket(R[j],R[l])
    first+=p.trace(C0.H*C1+C1.H*C0)/2
    second+=p.trace(C1.H*C1+C0.H*C2+C2.H*C0)/2
assert p.expand(first)==0
assert p.expand(second-n2(D)-3*n2(D.diagonal())-2*n2(A)-6*n2(off))==0
print('Quadratic expansion of all three brackets passed')
w=realvec('w')
z=realvec('z')
D0=-Q(2,5)*skew(s)*diag(*w)
S=[V(v) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
for t in S:
    zero(D0*t-Q(2,5)*diag(*t)*skew(w)*t)
    zero(M(z)*(3*E-t*t.T)-(3*E-t*t.T)*M(z)-skew(t.cross(z)))
zero(sum([t.cross(A*t) for t in S],V.zeros(3,1))-4*V([A[2,1]-A[1,2],A[0,2]-A[2,0],A[1,0]-A[0,1]]))
G=D0.T*D0/2
for j in range(3):
    for l in range(j):
        assert p.expand(4*G[j,l]**2-G[j,j]*G[l,l])==0
h=V([a,b,-a-b])
G=(diag(*h)+skew(z)).T*(diag(*h)+skew(z))
H=n2(h)
B=n2(z)
X=sum(h[j]**2*z[j]**2 for j in range(3))
Y=sum(z[j]**2*z[l]**2 for j in range(3) for l in range(j))
res=sum(G[j,j]*G[l,l]-4*G[j,l]**2 for j in range(3) for l in range(j))
assert p.expand(res-((H+2*B)**2/4+13*X-8*H*B-3*Y))==0
b0=(2-sqrt(3))/8
assert p.expand(8*(1-2*b0)*b0)==Q(1,4)
assert Q(3,8)**3*Q(48,25)/9==Q(9,800)
assert p.expand(Q(9,2)+Q(75,32)*64*b0/50)==Q(21,4)-3*sqrt(3)/8
assert Q(9,2)+Q(75,32)*Q(4,5)==Q(51,8)
print('Tangent frame, common-channel phase constraint and ratio endpoints passed')
