import numpy as np
from scipy.optimize import minimize
from itertools import combinations
import sympy as S
R=S.Rational; I=S.eye(3); Z=S.zeros(3); n=I[:,2]; a=I[:,0]
T=S.Matrix([[-R(1,3),-2*S.sqrt(2)/3,0],[2*S.sqrt(2)/3,-R(1,3),0],[0,0,1]])
h=T*a; b=T*h; y=S.Matrix([R(1,4),-R(1,3),S.sqrt(119)/12]); w=T*y
K=S.Matrix([[0,-h[2],h[1]],[h[2],0,-h[0]],[-h[1],h[0],0]])
idx=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]; bits=[(1,1),(1,0),(0,1),(0,0)]
def mat(x):
    A=np.zeros((3,3))
    for v,(i,j) in zip(x,idx): A[i,j]=A[j,i]=v
    return A
def vec(A): return np.array([A[i,j] for i,j in idx])
def eig(A): return np.linalg.eigvalsh(A)
def qm(A): return S.Matrix(3,3,lambda i,j:R(round(float(A[i,j])*10**8),10**8))
def psd(A):
    return all(A.extract(k,k).det()>=0 for r in (1,2,3) for k in combinations(range(3),r))
def tr(A): return S.trace(A)
for c,s in [(R(1),R(0)),(R(0),R(1)),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(R(5,13),R(12,13))]:
    U=c*I+(1-c)*h*h.T+s*K
    rays=[a,h,y,h,U*b,U*w]; exact=[(x*x.T).applyfunc(S.simplify) for x in rays]; target=[0,0,R(119,144),0,0,R(119,144)]
    P=n*n.T; Q=(U*n*(U*n).T).applyfunc(S.simplify)
    assert (U.T*U-I).applyfunc(S.simplify)==Z
    if c in (0,1):
        G=[P*Q,P*(I-Q),(I-P)*Q,(I-P)*(I-Q)]
        assert sum(G,Z).applyfunc(S.simplify)==I and all((g*g-g).applyfunc(S.simplify)==Z for g in G)
        print(f'{c}: exact minimum 0; compatible control'); continue
    approx=[qm(x) for x in exact]; tol=R(1,10**8)
    for A,B in zip(exact,approx):
        for x in A-B: assert abs(x)<tol
    rr=np.array([np.array(x,float) for x in exact]); t=np.array(target,float)
    def unpack(x):
        g=[mat(x[6*k:6*k+6]) for k in range(3)]; return g+[np.eye(3)-sum(g)]
    def probs(g): return np.array([np.trace(rr[k]@sum(g[j] for j in range(4) if bits[j][k//3])) for k in range(6)])
    def pc(x):
        g=unpack(x); d=probs(g)-t; return np.r_[*(eig(A) for A in g),x[-1]-d,x[-1]+d]
    x0=np.r_[np.tile(vec(np.eye(3)/4),3),.6]
    pr=minimize(lambda x:x[-1],x0,method='SLSQP',bounds=[(None,None)]*18+[(0,1)],constraints={'type':'ineq','fun':pc},options={'ftol':1e-11,'maxiter':500})
    # Dual independent optimization: lambda=positive-negative, sum abs <=1.
    def dc(x):
        l=x[:6]-x[6:12]; Y=mat(x[12:]); return np.r_[1-sum(x[:12]),*(eig(Y-sum((l[k]*rr[k] for k in range(6) if z[k//3]),np.zeros((3,3)))) for z in bits)]
    du=minimize(lambda x:np.trace(mat(x[12:]))-(x[:6]-x[6:12])@t,np.r_[np.zeros(12),vec(np.eye(3))],method='SLSQP',bounds=[(0,1)]*12+[(None,None)]*6,constraints={'type':'ineq','fun':dc},options={'ftol':1e-11,'maxiter':500})
    # Exact certificate, repaired numerically proposed matrices, no trust in solver status.
    g=[qm((1-1e-5)*A+1e-5*np.eye(3)/4) for A in unpack(pr.x)[:3]]; g+=[I-sum(g,Z)]
    assert all(psd(A) for A in g)
    E=g[0]+g[1]; F=g[0]+g[2]; err=[tr(A*(E if k<3 else F))-target[k] for k,A in enumerate(approx)]
    upper=max(map(abs,err))+9*tol
    l=[R(round(float(z)*10**8),10**8) for z in du.x[:6]-du.x[6:12]]; scale=max(1,sum(map(abs,l))); l=[z/scale for z in l]
    Y=qm(mat(du.x[12:]))+R(1,10**5)*I
    assert sum(map(abs,l))<=1
    for z in bits:
        A=sum((l[k]*approx[k] for k in range(6) if z[k//3]),Z)
        assert psd(Y-A-3*tol*I)
    lower=sum(l[k]*target[k] for k in range(6))-tr(Y)
    assert lower>R(1,2000) and upper>=lower
    assert (I*P*I-P).applyfunc(S.simplify)==Z and (I*Q*I-Q).applyfunc(S.simplify)==Z
    print(f'{c}: lower={float(lower):.9f}, upper={float(upper):.9f}, gap={float(upper-lower):.9f}, errors={[round(float(x),7) for x in err]}, optimizer_status={pr.success}/{du.success}')
