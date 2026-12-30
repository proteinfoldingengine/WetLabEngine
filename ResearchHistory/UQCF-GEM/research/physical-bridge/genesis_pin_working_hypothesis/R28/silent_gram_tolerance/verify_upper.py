"""Exact algebraic upper construction for silent exact-K, relaxed-GRAM.
Reconstruct the 27D effects independently with exact symbolic entries.
No numerical search, random seed or tolerance in identities.
"""
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError("Assertions required")
Q=s.Rational; rt=s.sqrt; I=s.I
a,b=Q(9,14),Q(5,14); D=s.diag(a,b); eta=1/rt(3)
k=3/(2*eta); tau=2*eta*rt(a*b)
z=(-2313+9*rt(81505))/9016
# z is the positive root where e^2+z/4=tau^2.
poly=lambda x:31556*x*x+16191*x-486
assert s.simplify(poly(z))==0
lo,hi=Q(2844024,10**8),Q(2844025,10**8)
assert 0<lo<hi<a and poly(lo)<0<poly(hi)
t2=lambda x:k*k*x*x/(a-x)
g=lambda x:41*x+22*t2(x)+x/(4*tau*tau)-2*a
# t2 and g are strictly increasing on 0<x<a.
x=s.Symbol("x",positive=True)
assert s.simplify(s.diff(t2(x),x)-k*k*x*(2*a-x)/(a-x)**2)==0
assert b-k*k*hi-t2(hi)>0
assert Q(99054,10**6)<g(lo)<g(hi)<Q(99055,10**6)<Q(1,10)
r=rt(a-z); v=rt(z); t=k*z/r; w=rt(b-k*k*z-t*t)
e=t+eta*r; h=-v/(2*tau); ell=e/tau
def eq(A,B=0):
    d=A-B
    if isinstance(d,s.MatrixBase):
        for q in d: assert s.simplify(q)==0, q
    else: assert s.simplify(d)==0, d
eq(e*e+z/4,tau*tau)
eq(h*h+ell*ell,1)
# Coordinates ordered (e1,e2,e3), designated normal e3.
E=s.eye(3); e1,e2,e3=E.columnspace()
R=s.Matrix([[r,0],[0,v],[0,0]])
S=s.Matrix([[t,0],[0,-k*v],[0,w]])
U=s.Matrix([[0,0],[h,0],[0,0]])
V=s.Matrix([[0,ell],[0,0],[0,0]])
j=(eta-3*k/2)*v; n=3*w/2
A0=rt(a)*e2*s.Matrix([[0,1]])
A3=rt(b)*(n*e2-j*e3)*s.Matrix([[0,1]])/rt(n*n+j*j)
G=U.H*U+V.H*V
W=22*(R.H*R+S.H*S)+21*eta*(R.H*S+S.H*R)
T=W+G+A0.H*A0+A3.H*A3
K=(R+eta*S).H*U+V.H*(S+eta*R)
target=tau*s.Matrix([[0,0],[1,0]])
eq(K,target)
eq((3*R/2+eta*S).H*A0,s.zeros(2))
eq((3*S/2+eta*R).H*A3,s.zeros(2))
for row in (A0,R,U): eq(e3.H*row,s.zeros(1,2))
flip=s.Matrix([[0,1],[1,0]])
for M,val in ((A0.H*A0,a),(R.H*R,a),(A3.H*A3,b),(S.H*S,b),
              (R.H*S+S.H*R,0),(G,1),(U.H*V+V.H*U,0)):
    eq(s.trace(M),val); eq(s.trace(flip*M))
eq(T-24*D,s.diag(g(z),-g(z)))
eq(s.trace(T),24); eq(s.trace(flip*T))
assert g(lo)>Q(37,400) # agrees with lower certificate
print("Exact signed K, nulls, silence, stocks; 0.099054 < Gram operator defect < 0.099055")
# The inherited effect formula is reconstructed independently (27x6 V).
# Reorder pointer rows to (z,x,u) to match archived conventions.
P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
rows=tuple(P*M*s.diag(1/rt(a),1/rt(b)) for M in (A0,R,U,A3,V,S))
zc,xc,uc=s.eye(3).columnspace()
F=[E/rt(3),s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6)]
rays=[zc,xc,uc]
for p,q in combinations([zc,xc,uc],2):
    F.extend([(p*q.H+q*p.H)/rt(2),I*(p*q.H-q*p.H)/rt(2)])
    rays.extend([(p+phase*q)/rt(2) for phase in (1,-1,I,-I)])
ops=[rt(Q(8,3))*F[0]]+[f/rt(24) for f in F[1:]]
joint=[]
for j,ptr in ((1,(zc+xc+uc)/rt(3)),(2,zc)):
    for i in range(3):
        joint.append(s.kronecker_product(s.Matrix([op[i,j] for op in ops]),ptr))
M=s.Matrix.hstack(*joint)
assert M.shape==(27,6)
gram=M.H*M
def pull(effect, rr):
    value=s.zeros(2)
    for (i,j),c in effect.todok().items():
        value+=c*rr[i].H*rr[j]
    return value
baseline=tuple(s.Matrix.hstack(s.eye(6)[j,:3].T,s.eye(6)[j,3:].T) for j in range(6))
eq(24*pull(gram,tuple(P*B for B in (A0,R,U,A3,V,S))),T)
priors=(D-rt(3)*flip/7,D-3*flip/7)
count=0
for ray in rays:
    p=s.Matrix([s.trace(f.H*(6*ray*ray.H-E))/(3*rt(3)) for f in F])
    arr=s.kronecker_product(p.H,E)*M
    H=18*arr.H*arr
    left=pull(H,rows); right=pull(H,baseline)
    for B in priors:
        assert B.det()>0
        eq(s.trace(B*(left-right)))
        count+=1
assert count==30
# Original identity has exact Gram and calibration, but not silence.
eq(pull(gram,baseline),s.eye(2))
assert baseline[0][0,0]==1
for B in priors:
    Z=s.kronecker_product(B,zc*zc.H)
    eq(Q(17,108)*s.trace(gram[:3,:3]*Z[:3,:3]),Q(17,4032))
print("Direct 27D reconstruction: all 30 prior comparisons and full weighted Gram; non-silent identity 17/4032 on both.")
# The original scalar-only countercontrol has much larger deviation,
# not a proof of a sharp minimum.
assert abs(Q(377,42)-24*a)>Q(1,10)
# Common pointer permutation leaves Gram and signed comparison unchanged;
# silence uses the same transformed normal.
for row in (A0,R,U): eq((P*e3).H*(P*row),s.zeros(1,2))
eq((P*(R+eta*S)).H*(P*U)+(P*V).H*(P*(S+eta*R)),target)
print("Pointer covariance, scalar-only control, exact identity checked.")

