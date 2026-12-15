"""Run OPENBLAS_NUM_THREADS=1 python intrinsic.py next to relational.py and stock/."""
import io,contextlib
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import relational as r
p=r.p
k=np.kron
P=r.V@r.V.conj().T
I=np.eye(81)
W=k(P,r.I)
D=r.H
M=sum(k(r.G[i],p.pr(r.I[i])) for i in range(3))
checks=[]
def ck(a,b):
    e=np.linalg.norm(np.asarray(a)-np.asarray(b))
    assert e<1e-11,e
    checks.append(e)
def value(A,rho):return np.trace(A@rho).real
from scipy.linalg import expm
rng=np.random.default_rng(531)
focus=p.unit(r.z+r.x)
for t in range(35):
    q=[focus,r.x,r.z][t] if t<3 else p.unit(rng.normal(size=3)+1j*rng.normal(size=3))
    B=k(p.token(q)[:,None],r.I)
    Q=B@B.conj().T
    F=r.write(q)@r.axes(0,1,2)
    rho=r.act(F,r.M);rho/=p.tr(rho)
    R=p.J-P
    S=R@Q@R
    token=k(Q,r.I)
    gaps=B.conj().T@P@B
    ck(np.linalg.eigvalsh(gaps),[1/18,1/18,2/9])
    v=R@B
    span=P+v@np.linalg.inv(v.conj().T@v)@v.conj().T
    outside=p.J-span
    ck(outside@P,0)
    ck(outside@Q,0)
    ck(k(outside,r.I)@rho,0)
    weights=[];lines=[]
    for projector,c in [(p.pr(q),2/9),(r.I-p.pr(q),1/18)]:
        line=v@projector@v.conj().T/(1-c)
        lines.append(line)
        ck(line@line,line)
        weights.append(value(k(B@projector@B.conj().T,r.I),rho).real)
    ck(sum(weights),1)
    ck(S,7/9*lines[0]+17/18*lines[1])
    if t in (0,1):assert min(weights)>.1
    for h,coeff in [(R,(1,1)),(S,(7/9,17/18)),(lines[0]-lines[1],(1,-1)),(outside,(0,0))]:
        ck(h@P,0)
        H=k(h,r.I)
        curvature=value(H@(I-token)@H,rho).real
        ck(curvature,sum(w*c*(1-c)*a*a for w,c,a in zip(weights,[2/9,1/18],coeff)))
        U=k(expm(-.83j*h),r.I)
        ck(value(I-token,r.act(U,rho)).real,sum(4*w*c*(1-c)*np.sin(.83*a/2)**2 for w,c,a in zip(weights,[2/9,1/18],coeff)))
        ck(k(outside,r.I)@U@rho,0)
    if t<3:
        print('focus, quiet in plane, quiet perpendicular index',t,'weights',weights)
    if t==0:
        for gen in [D,M]:
            state=r.act(I-2*gen,rho)
            outside_mass=value(k(outside,r.I),state).real
            print('outside weight',outside_mass)
            ck(outside_mass,56/561)
        eig,s=np.linalg.eigh(rho)
        assert sum(eig>1e-10)==2
        A=s[:,-2:]
        K=(A*(-np.log(eig[-2:])))@A.conj().T
        ck(K@rho-rho@K,0)
        obs=np.outer(A[:,0],A[:,1].conj())
        print('positive spectrum',eig[-2:],'modular observable commutator',np.linalg.norm(K@obs-obs@K))
        assert np.linalg.norm(K@obs-obs@K)>.1
print('PASS',len(checks),'max residual',max(checks))
