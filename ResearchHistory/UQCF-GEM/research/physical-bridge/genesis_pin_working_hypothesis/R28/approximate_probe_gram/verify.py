import numpy as np
from itertools import combinations, permutations
rng=np.random.default_rng(812)
v=np.array([[1,0],[0,1],[1,1],[1,1j]],complex); v[2:]/=np.sqrt(2)
H=v.conj()@v.T
pairs=list(combinations(range(4),2)); a=1+np.sqrt(2)
checks=0; worst=0.
def eq(x,y):
    global checks,worst
    e=float(np.max(np.abs(np.asarray(x)-np.asarray(y)))); assert e<3e-10,e
    checks+=1; worst=max(worst,e)
def le(x,y):
    global checks
    assert x<=y+3e-10,(x,y); checks+=1
def tn(x): return np.linalg.svd(x,compute_uv=False).sum()
def hs(x): return np.linalg.norm(x)
def adj(x): return x.conj().T
def root(x):
    s,U=np.linalg.eigh(x); return (U*np.sqrt(np.maximum(s,0)))@adj(U)
def unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return np.linalg.qr(z)[0]
def frame(t):
    x,y=t; return np.array([[x,-y.conjugate()],[y,x.conjugate()]])
def audit(rho,W,H,r,order=(0,1,2,3)):
    n=W.shape[0]//4; R=rho.reshape(4,n,4,n); ss=np.einsum('iaib->ab',R); S=root(ss)
    R_i=[R[i,:,i,:] for i in range(4)]; p=np.array([np.trace(t).real for t in R_i]); assert min(p)>0
    A=[W[i*n:(i+1)*n,i*n:(i+1)*n] for i in range(4)]
    G=np.array([[np.trace(ss@adj(x)@y) for y in A] for x in A]); eps=float(np.max(abs(G-H)))
    # Full channel: independently compute all coefficients used in G, and diagonal losses.
    for i in range(4):
        for j in range(4):
            E=np.zeros((4,4),complex);E[i,j]=1
            out=W@np.kron(E,ss)@adj(W)
            eq(np.einsum('iaja->ij',out.reshape(4,n,4,n))[i,j],G[j,i])
    eq(np.trace(ss),1);eq(adj(W)@W,np.eye(4*n)); out=W@rho@adj(W);eq(adj(W)@out@W,rho)
    delta=np.array([np.trace(ss@(np.eye(n)-adj(x)@x)).real for x in A]); le(max(delta),eps)
    B=[A[order.index(i)] for i in range(4)]; CC=[B[0],B[1],(B[0]+B[1])/np.sqrt(2),(B[0]+1j*B[1])/np.sqrt(2)]; C=[CC[i] for i in order]
    e=a*np.sqrt(eps); M=a*e+2*eps; Ebound=3*a*e+5*eps
    for i in range(4): le(hs((A[i]-C[i])@S),e)
    X=adj(B[0])@B[1]; le(tn(S@X@S),2*M)
    b=[x@t@adj(x) for x,t in zip(A,R_i)]; loss=np.array([np.trace(x-y).real for x,y in zip(R_i,b)])
    le(loss.sum(),4*eps)
    L=np.zeros_like(W)
    for i,x in enumerate(A): L[i*n:(i+1)*n,i*n:(i+1)*n]=x
    D=tn(out-rho)/2; le(tn(out-L@rho@adj(L))/2,4*np.sqrt(eps))
    t=np.array([tn(x-y)/2 for x,y in zip(R_i,b)]);le(t.sum(),D+4*np.sqrt(eps))
    Lw=0.; errsum=0.
    for i,j in pairs:
        Xij=adj(A[i])@A[j]-H[i,j]*np.eye(n);le(tn(S@Xij@S),Ebound)
        overlap=np.trace(R_i[i]@R_i[j]).real; other=np.trace(b[i]@b[j]).real
        err=abs(other-abs(H[i,j])**2*overlap); le(err,2*np.sqrt(p[i]*p[j])*Ebound);errsum+=err
        le(overlap-other,p[j]*(t[i]+loss[i]/2)+p[i]*(t[j]+loss[j]/2))
        Lw+=(1-abs(H[i,j])**2)*overlap
    le(errsum,3*Ebound);le((1/r-p@p)/4,Lw)
    le(Lw,(1-p.min())*(D+4*np.sqrt(eps)+2*eps)+3*Ebound)
    bound=max(0.,(1/r-p@p)/(4*(1-p.min()))-4*np.sqrt(eps)-2*eps-3*Ebound/(1-p.min()))
    le(bound,D)
    return eps,D,bound

def state(r,rank,p,small=False):
    n=2*r; V=rng.normal(size=(4*r,rank))+1j*rng.normal(size=(4*r,rank)); R=V@adj(V)
    if small:
        f=np.tile(np.geomspace(1,1e-5,r),4);R=f[:,None]*R*f[None,:]
    R=R.reshape(4,r,4,r); q=np.array([np.trace(R[i,:,i,:]).real for i in range(4)]);f=np.sqrt(np.array(p)/q);R=f[:,None,None,None]*R*f[None,None,:,None]
    ix=[i*n+j for i in range(4) for j in range(r)]; rho=np.zeros((4*n,4*n),complex);rho[np.ix_(ix,ix)]=R.reshape(4*r,4*r);return rho
for r in range(1,5):
    n=2*r; C=unit(n); W=np.zeros((4*n,4*n),complex)
    for i in range(4): W[i*n:(i+1)*n,i*n:(i+1)*n]=C@np.kron(frame(v[i]),np.eye(r))
    # generic Hermitian perturbation mixes all source labels, so the diagonal probe need not be exact.
    Z=rng.normal(size=W.shape)+1j*rng.normal(size=W.shape); q,V=np.linalg.eigh((Z+adj(Z))/2); q/=max(abs(q))
    for p in ([.25]*4,[.1,.2,.3,.4]):
        for small in (False,True):
            rho=state(r,4*r,p,small)
            for theta in (0,1e-8,1e-5,1e-3,.1,1.):
                Y=(V*np.exp(1j*theta*q))@adj(V); audit(rho,Y@W,H,r)
            audit(rho,np.eye(4*n),H,r)
# Exact stationary code with r=4, arbitrary coherent joint state; simultaneous label permutations.
n=8; W=np.zeros((32,32),complex)
for i in range(4):
    for j in range(4): W[i*n+2*j:i*n+2*j+2,i*n+2*j:i*n+2*j+2]=adj(frame(v[j]))@frame(v[i])
C=np.eye(32)[:,[i*n+2*i for i in range(4)]]
rho=C@np.ones((4,4))@adj(C)/4
for perm in permutations(range(4)):
    ids=[i*n+j for i in perm for j in range(n)]; ep,d,lb=audit(rho[np.ix_(ids,ids)],W[np.ix_(ids,ids)],H[np.ix_(perm,perm)],4,perm);eq(d,0);eq(ep,0)
# Small-eigenvalue test is deliberately algebraic rank, not numerical threshold; full-rank generated covariance.
# For uniform labels r=3 the bound is positive for the tested epsilon but identity (epsilon=1) is not excluded.
K=4+12*a*a; J=22
for eps in (0,1e-10,1e-8,1e-7):
    lower=1/36-K*np.sqrt(eps)-J*eps; assert lower>0; checks+=1
print(f'{checks} assertions PASS; max equality residual {worst:.3e}')
print(f'uniform r=3, epsilon=1e-8 lower={1/36-K*1e-4-J*1e-8:.12f}; K={K:.12f}')
