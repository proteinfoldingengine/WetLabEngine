"""Exact deterministic checks for F16 coarse carrier witness. Python/SymPy, no sampling."""
import sympy as s
from collections import Counter
Q=s.Rational; rt=s.sqrt; I=s.I
C=Counter()
def simp(v):
    return v.applyfunc(s.simplify) if isinstance(v,s.MatrixBase) else s.simplify(v)
def ck(k,v,w):
    d=simp(v-w)
    assert d==(s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else 0),(k,d)
    C[k]+=1
def pr(v): return v*v.H
def kr(a,b): return s.kronecker_product(a,b)
def tr(a): return s.trace(a)
eye=s.eye(3); z,x,u=[eye[:,i] for i in range(3)]
n=(z+x+u)/rt(3);a,b=Q(9,14),Q(5,14)
P0,P1,P2=[eye-pr(v) for v in (z,(z+x)/rt(2),n)]
L=P0*P2*P1*P0; O=L.H*L
A=s.Matrix.hstack(kr(x,n),kr(u,z)); S=s.Matrix.hstack(kr(x,z),kr(u,z))
B=[s.Matrix([[9,-rt(12)],[-rt(12),5]])/14,s.Matrix([[9,-6],[-6,5]])/14]
R=[simp(A*bb*A.H) for bb in B]
F=a*pr(n)+b*pr(z); C0=tr(O*F)
ck('source',C0,Q(17,168)); ck('source',O*z,s.zeros(3,1))
old=lambda M:s.Matrix(3,3,lambda i,j:sum(M[3*k+i,3*k+j] for k in range(3)))
ptr=lambda M:s.Matrix(3,3,lambda i,j:sum(M[3*i+k,3*j+k] for k in range(3)))
D=[simp(ptr(r)) for r in R]
for r,d,cc in zip(R,D,[-Q(1,7),-rt(3)/7]):
    ck('source',old(r),F); ck('source',d,s.Matrix([[0,0,0],[0,a,cc],[0,cc,b]]))
    ck('source',tr(r),1)
q0=Q(1,12); t0=Q(1,24)
def effect(alpha,gamma,c,zpop=0):
    return s.Matrix([[zpop,0,0],[0,alpha,c],[0,s.conjugate(c),gamma]])
def effectcheck(E):
    # Explicit block positive-contraction test, no numerical eigen solver.
    assert 0<=E[0,0]<=1 and 0<=E[1,1]<=1 and 0<=E[2,2]<=1
    assert simp(E[1:,1:].det())>=0 and simp((eye-E)[1:,1:].det())>=0
    ck('effect',E,E.H)
def block(E,R):
    return simp(old(kr(E,eye)*R))
def witness(E,r,d):
    effectcheck(E)
    # Explicit positive measure/prepare map, with three output labels; its
    # Stinespring isometry preserves all input information with the environment.
    G=(eye-E)/2
    Qout=sum((kr(pr(v),block(e,r)) for v,e in ((z,E),(x,G),(u,G))),s.zeros(9))
    ck('trace',tr(Qout),1); ck('old fixed',old(Qout),old(r))
    ck('effect trace',tr(kr(pr(z),eye)*Qout),tr(E*d))
    J=simp(tr(kr(pr(z),O)*Qout))
    ck('joint',J,C0*E[1,1])
    return simp(tr(E*d)),J
# Actual archived unread N: direct full 9x9 matrix evaluation, no assumed E.
E=Q(7,8)*pr(z)+eye/24
ck('N',tr(E[1:,1:]),q0)
for r,d in zip(R,D):
    out=Q(7,8)*r+kr(eye,old(r))/24
    ck('N',old(out),F); ck('N',tr(kr(pr(z),eye)*out),t0)
    ck('N',tr(kr(pr(z),O)*out),Q(17,4032))
    ck('N',witness(E,r,d)[1],Q(17,4032))
# Attaining both analytic endpoints.  r_z coordinate computed from
# normalized orthogonal direction to the Bloch vector, not the interval formula.
for i,(r,d,vx) in enumerate(zip(R,D,[-Q(2,7),-2*rt(3)/7])):
    vz=a-b; norm=rt(vx**2+vz**2)
    for sign in (-1,1):
        rz=sign*abs(vx)/norm; rx=-vz*rz/vx
        ck('unit Bloch',rx**2+rz**2,1); ck('perpendicular',vx*rx+vz*rz,0)
        T=effect(q0*(1+rz)/2,q0*(1-rz)/2,q0*rx/2,1-q0)
        ck('rank-one plane',T[1:,1:].det(),0); ck('unital trace',tr(T),1)
        t,j=witness(T,r,d); ck('endpoint t',t,t0)
        frac=[1/rt(2),rt(3)/2][i]
        ck('endpoint J',j,Q(17,4032)*(1+sign*frac))
        # Simultaneous basis re-expression by complex unitary.
        U=s.Matrix([[0,0,1],[I,0,0],[0,1,0]])
        rot=kr(U,U); rr=simp(rot*r*rot.H); ee=U*T*U.H
        ck('covariant J',tr(kr(ee,U*O*U.H)*rr),j)
        ck('covariant t',tr(ee*ptr(rr)),t)
# Two raw masses, exact shared trace: imaginary quadratures drop out.
for imag in (0,q0/4,q0/2):
    T=effect(q0/2,q0/2,I*imag,1-q0)
    for r,d in zip(R,D):
        t,j=witness(T,r,d); ck('two priors',t,t0); ck('two priors',j,Q(17,4032))
# Remove trace/return calibration: silent unital and nonunital models.
for anchor in (1-t0/b,Q(11,12)):
    T=effect(0,t0/b,0,anchor)
    for r,d in zip(R,D):
        t,j=witness(T,r,d); ck('no budget',t,t0); ck('no budget',j,0)
    if anchor==1-t0/b: ck('unital only',tr(T),1)
    else: assert tr(T)!=1
# Keep trace but remove t, and identity (outside target trace).
T=effect(0,q0,0,1-q0)
ck('trace only',tr(T),1)
for r,d in zip(R,D):
    t,j=witness(T,r,d); ck('trace only',t,b*q0); ck('trace only',j,0)
    ck('identity',tr(kr(pr(z),O)*r),0); ck('identity',tr(pr(z)*d),0)
# Settled old tag: same pointer can be altered but closure still zero.
r=simp(S*B[0]*S.H)
ck('settled',old(r),pr(z)); ck('settled',ptr(r),D[1])
ck('settled',tr(kr(E,O)*r),0)
# A nonzero difference of the two existing raw t values needs no trace budget.
# For any E<=I the smaller of alpha*gamma and (1-alpha)*(1-gamma)
# is <=alpha*(1-alpha). Attain with rank-one effect, gamma=1-alpha.
for v in (0,Q(3,10),Q(1,2)):
    alpha=(1-rt(1-4*v*v))/2
    T=effect(alpha,1-alpha,v,0)
    ck('difference endpoint',T[1:,1:].det(),0)
    vals=[witness(T,r,d) for r,d in zip(R,D)]
    delta=simp(vals[1][0]-vals[0][0])
    ck('difference endpoint',delta,2*(D[1][1,2]-D[0][1,2])*v)
    ck('difference bound',vals[0][1],C0*alpha)
    ck('difference bound',vals[1][1],C0*alpha)
# Purely imaginary compressed coherence is invisible to the two real D.
T=effect(Q(1,2),Q(1,2),I/2,0)
vals=[witness(T,r,d) for r,d in zip(R,D)]
ck('imaginary blind',vals[0][0],vals[1][0]); assert vals[0][1]>0
print('Checks:',sum(C.values()),dict(sorted(C.items())))
print('One-input exact sharp J for original: 17/4032*(1 +/- sqrt(2)/2); altered: 17/4032*(1 +/- sqrt(3)/2)')
print('Two existing raw inputs, shared trace 1/12, both t=1/24: J=17/4032')
print('Nonzero raw t difference fixes a strictly positive sharp bound without a trace budget; imaginary quadrature blind')
print('Without trace budget, unital or fixed-return alone allows J=0 at both t=1/24; identity and settled controls PASS')
