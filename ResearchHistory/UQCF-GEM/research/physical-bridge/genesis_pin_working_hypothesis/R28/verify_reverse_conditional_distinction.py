"""Exact author checks for F16/Q02-R28-REVERSE-CONDITIONAL-DISTINCTION."""
import sympy as s
from itertools import product
import json
assert __debug__
n=0
def eq(a,b):
    global n
    if isinstance(a,s.MatrixBase):
        assert a.shape==b.shape and all(s.simplify(v)==0 for v in a-b),(a,b)
    else: assert s.simplify(a-b)==0,(a,b)
    n+=1
def pr(v): return v*v.H/(v.H*v)[0]
k=s.kronecker_product
I=s.eye(3); E=s.eye(5); z,x,u=I.columnspace(); f0,f1,f2,f3,f4=E.columnspace()
P0=I-pr(z); P1=I-pr(z+x); P2=I-pr(z+x+u)
K=[I-P0,(I-P1)*P0,(I-P2)*P1*P0,(I-P0)*P2*P1*P0,P0*P2*P1*P0]
W=sum((k(t,v) for t,v in zip(K,E.columnspace())),s.zeros(15,3))
U=pr(u)
eq(W.H*W,I); eq(K[2].H*K[2],U/3)
Z,X,Y=[(W*v).reshape(3,5) for v in (z,x,u)]
a,b,c,d=f1-f3,f1+f4,f2-f3,f2-f4
eq(Z,z*f0.T); eq(X,(z*a.T+x*b.T)/2)
eq(Y,(z*c.T+x*d.T+u*(f2+2*f4).T)/3)
N=6*X.T*Y.conjugate(); L=3*Z.T*Y.conjugate()
eq(N,a*c.H+b*d.H); eq(L,f0*c.H)
def traceC(R):
    return sum((k(v.H,E)*R*k(v,E) for v in I.columnspace()),s.zeros(5))
eq(N,6*traceC(W*x*u.H*W.H)); eq(L,3*traceC(W*z*u.H*W.H))
eq(N.rank(),2); eq(L.rank(),1); eq(c.H*c,s.Matrix([[2]]))
eq(N.H*N*c,5*c+4*d); eq(a.H*c,s.Matrix([[1]]))
eq(N*s.Matrix.hstack(c,d),s.Matrix.hstack(2*a+b,a+2*b))
eq(s.Matrix.hstack(a,b,c,d).rank(),4)
J=s.Matrix.hstack(f0,f1,-f2,-f4,-f3)
eq(J.H,J); eq(J**2,E); eq(J*N*J,-N)
P=[pr(f0),pr(f1)+pr(f3-f4),pr(f2)+pr(f3+f4)]
A=[s.zeros(3),pr(-z+x-2*u),pr(z+x)+U]
def effect(W0,As,Bs,target,dd):
    eq(sum(Bs,s.zeros(dd)),s.eye(dd))
    F=s.zeros(3*dd)
    for p,q in zip(As,Bs):
        eq(p.H,p); eq(p*p,p); eq(q.H,q); eq(q*q,q)
        F+=k(p,q)
    eq(F.H,F); eq(F*F,F)
    eq(W0.H*F*W0,target)
    for i,j in product(range(3),repeat=2):
        R=I[:,i]*I[:,j].H
        eq(s.trace(F*W0*R*W0.H),s.trace(target*R))
    return F
for p in P:
    eq(p*N*p,s.zeros(5)); eq(p*L*p,s.zeros(5))
F=effect(W,A,P,U,5)
Bp=[P[0]+P[1],P[2]]
for p in Bp: eq(p*N*p,s.zeros(5))
eq(Bp[0]*L*Bp[0],f0*(f3-f4).H*(-s.Rational(1,2)))
# Retain W, delete only quiet-z success criterion: binary now works on span(x,u).
G=effect(W,A[1:],Bp,U+pr(z)/6,5)
eq((W*x).H*G*(W*x),s.zeros(1)); eq((W*u).H*G*(W*u),s.ones(1))
# L alone is not a binary obstruction either: isolate f0. This does not certify N.
for p in [P[0],E-P[0]]:eq(p*L*p,s.zeros(5))
eq((E-P[0])*N*(E-P[0]),N)
# Stationary isometry with one record alternative and exact local carrier distinction.
WI=k(I,f0); eq(WI.H*WI,I); effect(WI,[U],[E],U,5)
# Independent complex unitaries on C and E: conjugate model and chosen projections.
V=s.Matrix([[s.Rational(3,5),4*s.I/5,0],[4*s.I/5,s.Rational(3,5),0],[0,0,s.I]])
T=s.Matrix.hstack(s.I*f2,f4,f0,f3,-f1)
eq(V.H*V,I);eq(T.H*T,E)
W2=k(V,T)*W
eq(6*traceC(W2*x*u.H*W2.H),T*N*T.H)
eq(3*traceC(W2*z*u.H*W2.H),T*L*T.H)
effect(W2,[V*p*V.H for p in A],[T*p*T.H for p in P],U,5)
effect(W2,[V*p*V.H for p in A[1:]],[T*p*T.H for p in Bp],U+pr(z)/6,5)
# Unused record directions do not create binary capacity; explicit sufficiency in E7.
H=s.eye(7)[:,:5]; W7=k(I,H)*W
eq(W7.H*W7,I)
P7=[H*P[0]*H.H+s.eye(7)-H*H.H,H*P[1]*H.H,H*P[2]*H.H]
effect(W7,A,P7,U,7)
eq((H*N*H.H).H*(H*N*H.H)*H*c,H*(5*c+4*d))
eq((H*a).H*(H*c),s.ones(1))
print(json.dumps({"domain":"fixed one-qutrit five-leg isometry; exact arbitrary complex POVM proof, named deterministic controls",
                  "checks":n,"reverse_minimum":3,"quiet_x_only_binary_logical_effect":["1/6","0","1"],
                  "stationary_identity_minimum":1,"complex_covariance":"pass","unused_dimensions":"pass",
                  "both_crosses_nonzero":"pass","binary_N_only":"pass","binary_L_only":"pass"},sort_keys=True,indent=2))
