"""Run OPENBLAS_NUM_THREADS=1 python persistence.py next to relational.py and stock/."""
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
c=np.sqrt(2)/3
rng=np.random.default_rng(328)
focus=p.unit(r.z+r.x)
for t in range(33):
    q=focus if not t else p.unit(rng.normal(size=3)+1j*rng.normal(size=3))
    B=k(p.token(q)[:,None],r.I)
    Q=B@B.conj().T
    K=(r.I+p.pr(q))/np.sqrt(2)
    ck(B.conj().T@r.V,K/3)
    ck(np.linalg.eigvalsh(B.conj().T@P@B),[1/18,1/18,2/9])
    ck(np.linalg.eigvalsh(P+Q)[-1],1+c)
    bis=p.unit(r.V@q+B@q)
    ck([p.expect(A,bis) for A in (P,Q)],[(1+c)/2]*2)
    T=k(Q,r.I)
    F=r.write(q)@r.axes(0,1,2)
    rho=r.act(F,r.M);den=p.tr(rho);rho/=den
    ck(value(T,rho),1)
    ck(value(W,rho),(2.5-1/den)/9)
    # Nontrivial T-only phase dynamics leaving this resolved state exactly stationary.
    for angle in [.2,1.,np.pi]:
        U=I+(np.exp(-1j*angle)-1)*T
        ck(r.act(U,rho),rho)
    # Projector compression controls
    ck(T@W@T,k(B@(K@K/9)@B.conj().T,r.I))
    for a,b in [(0,0),(0,np.pi),(np.pi,0),(.3,.6),(np.pi,np.pi)]:
        U=I+(np.exp(-1j*a)-1)*M+(np.exp(-1j*b)-1)*D
        ck(U@W,W);ck(W@U,W)
        post=r.act(U,rho)
        ck(value(W,post),value(W,rho))
        if not t:
            print('phases',round(a,4),round(b,4),'writer',value(W,post),'token',value(T,post))
            ck(value(W,post),163/990)
            if a+b==np.pi:ck(value(T,post),89/99)
    # Use the identity branch with a spectator, including conditional coherence.
    f,j=p.A.minimal_face_path(P,0.)
    ck(r.act(k(f,r.I),rho)+r.act(k(j,r.I),rho),rho)
    # Even forcing dephasing of writer membership cannot improve its probability.
    f,j=p.A.minimal_face_path(P,1.)
    y=r.act(k(f,r.I),rho)+r.act(k(j,r.I),rho)
    ck(value(W,y),value(W,rho))
print('minimax miss',(1-c)/2)
print('PASS',len(checks),'largest residual',max(checks))
