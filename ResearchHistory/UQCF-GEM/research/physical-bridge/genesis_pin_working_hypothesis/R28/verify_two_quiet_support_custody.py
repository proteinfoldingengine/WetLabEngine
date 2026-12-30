"""Exact finite-model controls for the two-quiet-support theorem. No RNG."""
import sympy as s
import json
R=s.Rational
sq=s.sqrt
z,x,u=[s.eye(3)[:,i] for i in range(3)]
I=s.eye(3)
n=(z+x+u)/sq(3)
e=(3*u+z)/sq(10)
q=(u+z)/sq(2)
f=(x+z)/sq(2)
def pr(v): return v*v.H
def k(a,b): return s.kronecker_product(a,b)
def clean(A): return A.applyfunc(s.simplify) if isinstance(A,s.MatrixBase) else s.simplify(A)
def eq(a,b):
    d=clean(a-b); assert d==(s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else 0),d
def ptr(A): return clean(s.Matrix(3,3,lambda i,j:sum(A[3*i+l,3*j+l] for l in range(3))))
def old(A): return clean(s.Matrix(3,3,lambda i,j:sum(A[3*l+i,3*l+j] for l in range(3))))
B=s.Matrix([[9,-sq(12)],[-sq(12),5]])/14
P0=I-pr(z); P1=I-pr((z+x)/sq(2));P2=I-pr(n)
L=P0*P2*P1*P0; C=L.H*L
E=k(pr(z),C)
def prob(A): return clean(s.trace(E*A))
def state(ray,b=B):
    V=s.Matrix.hstack(k(x,n),k(u,z))
    K=(I+pr(ray))/sq(2)
    A=clean(k(K,I)*V*b*V.H*k(K,I).H)
    d=clean(s.trace(A));return clean(A/d),d
rz,dz=state(z);rq,dq=state(q);rf,df=state(f)
Mz,Mq,Mf=map(ptr,(rz,rq,rf))
S=s.Matrix.hstack(x,u);T=s.Matrix.hstack(x,e)
Ps=S*S.H;Pt=T*T.H
eq(S.H*Mz*S,s.Matrix([[9,-2],[-2,5]])/14)
eq(T.H*Mq*T,s.Matrix([[18,-2*sq(10)],[-2*sq(10),25]])/43)
eq(Ps*Mz*Ps,Mz);eq(Pt*Mq*Pt,Mq)
assert Mz.rank()==Mq.rank()==2
assert s.det(S.H*Mz*S)>0 and s.det(T.H*Mq*T)>0
eq((u.H*e)[0],3/sq(10));eq((x.H*Mz*u)[0],-R(1,7))
assert s.Matrix.hstack(x,u,e).rank()==3
assert (I-Ps).col_join(I-Pt).nullspace()==[x]
eq(dz,R(1,2));eq(dq,R(43,56));eq(prob(rz),0);eq(prob(rq),0);eq(prob(rf),R(17,1320))
# Reset channel via Kraus matrices from a purification: Mz=G G†.
# Each |g_j><i| sends pointer to one column of G while storing input i.
G=S*(S.H*Mz*S).cholesky()
reset=[G[:,j]*v.H for j in range(2) for v in (z,x,u)]
def chan(A,Ks): return clean(sum((K*A*K.H for K in Ks),s.zeros(3)))
def joint(A,Ks): return clean(sum((k(K,I)*A*k(K,I).H for K in Ks),s.zeros(9)))
eq(sum((K.H*K for K in reset),s.zeros(3)),I)
W=s.Matrix.vstack(*reset);eq(W.H*W,I)
eq(chan(Mz,reset),Mz);eq(prob(joint(rf,reset)),0)
assert chan(Mq,reset)!=Pt*chan(Mq,reset)*Pt
# First premise removed; preserve second entire marginal, change its paired association.
gap2=clean(2*s.trace(Mq*Mq)-1)
U=clean((2*Mq-Pt)/sq(gap2)+I-Pt)
eq(U.H*U,I);eq(U*Mq*U.H,Mq)
rot=joint(rq,[U])
eq(old(rot),old(rq));eq(ptr(rot),Mq);eq(prob(rot),R(136,26961))
assert U*Mz*U.H!=Mz
# Coherence removal: both supports retained, first diagonal Mz unchanged; not identity.
diagB=s.diag(R(9,14),R(5,14))
rzd,_=state(z,diagB);rqd,_=state(q,diagB)
deph=[pr(x),I-pr(x)]
eq(chan(ptr(rzd),deph),ptr(rzd))
eq(Pt*chan(ptr(rqd),deph)*Pt,chan(ptr(rqd),deph))
eq(chan(x*u.H,deph),s.zeros(3));assert joint(rz,deph)!=rz
# Orthogonal transverse control.
V=I-2*pr(z); Mt=(pr(x)+pr(z))/2
eq(V*Mz*V.H,Mz);eq(V*Mt*V.H,Mt);assert V*x*z.H*V.H!=x*z.H
# Drop pointer-local premise: same pointer marginals, old-only fixed permutation.
P=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
alt=clean(k(I,P)*rq*k(I,P).H)
eq(ptr(alt),Mq); assert prob(alt)>0
# All global matrix units under identity dilation are preserved, e.g. fixed coherent flag.
c=s.Matrix([R(3,5),4*s.I/5])
WI=k(I,c);eq(WI.H*WI,I)
for a in [z,x,u]:
    for b in [z,x,u]:
        eq(WI*(a*b.H)*WI.H,k(a*b.H,pr(c)))
# Coordinate permutation covariance.
perm=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
Pj=k(perm,perm)
eq(ptr(Pj*rq*Pj.H),perm*Mq*perm.H)
eq(s.trace(Pj*E*Pj.H*Pj*rot*Pj.H),prob(rot))
out={"first_marginal":str(clean(S.H*Mz*S)),"second_marginal":str(clean(T.H*Mq*T)),
"determinants":[str(s.det(S.H*Mz*S)),str(s.det(T.H*Mq*T))],
"coherence":str((x.H*Mz*u)[0]),"transverse_overlap":str((u.H*e)[0]),
"original_weights":[str(prob(rz)),str(prob(rq)),str(prob(rf))],
"reset_focus":str(prob(joint(rf,reset))),"reflection_quiet":str(prob(rot)),
"outside_local_scope_quiet":str(prob(alt)),"identity_matrix_units":9,
"scope":"conditional common CPTP pointer map; no native occurrence; no RNG"}
print(json.dumps(out,sort_keys=True,indent=2))
