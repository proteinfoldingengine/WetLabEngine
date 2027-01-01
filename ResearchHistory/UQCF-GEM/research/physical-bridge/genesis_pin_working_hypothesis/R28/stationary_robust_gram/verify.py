import numpy as np
from itertools import combinations, permutations
rng=np.random.default_rng(811)
v=np.array([[1,0],[0,1],[1,1],[1,1j]],complex); v[2:]/=np.sqrt(2)
H=v.conj()@v.T
pairs=list(combinations(range(4),2)); checks=0; worst=0.
def check(x,y):
    global checks,worst
    e=float(np.max(np.abs(np.asarray(x)-np.asarray(y)))); assert e<2e-10,e
    checks+=1; worst=max(worst,e)
def ge(x,y):
    global checks
    assert x>=y-2e-10,(x,y); checks+=1
def td(a,b): return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return np.linalg.qr(z)[0]
def rho_rand(n,k):
    z=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)); a=z@z.conj().T; return a/np.trace(a)
def audit(rho,W,r):
    n=W.shape[0]//4; R=rho.reshape(4,n,4,n); out=W@rho@W.conj().T; O=out.reshape(4,n,4,n)
    sigma=np.einsum('iaib->ab',R); p=np.array([np.trace(R[i,:,i,:]).real for i in range(4)])
    check(np.linalg.matrix_rank(sigma,tol=1e-10),r)
    check(W.conj().T@W,np.eye(4*n)); check(W.conj().T@out@W,rho)
    for i in range(4):
        for j in range(4):
            E=np.zeros((4,4),complex); E[i,j]=1
            probe=W@np.kron(E,sigma)@W.conj().T
            check(np.einsum('iaja->ij',probe.reshape(4,n,4,n)),H.T*E)
    a=[R[i,:,i,:]/p[i] for i in range(4)]; b=[O[i,:,i,:]/p[i] for i in range(4)]
    d=np.array([td(a[i],b[i]) for i in range(4)]); D=td(rho,out); ge(D,p@d)
    L=0.; Lw=0.
    for i,j in pairs:
        q=np.trace(a[i]@a[j]).real; q2=np.trace(b[i]@b[j]).real; h2=abs(H[i,j])**2
        check(q2,h2*q); ge(d[i]+d[j],(1-h2)*q); L+=(1-h2)*q; Lw+=p[i]*p[j]*(1-h2)*q
    ge(3*D/p.min(),L); ge((1-p.min())*D,Lw)
    ge(D,max(0.,p.min()*(16/r-4)/12,(1/r-(p@p))/(4*(1-p.min()))))
    # Label permutations are a simultaneous change of coordinates, not an operation.
    for perm in permutations(range(4)):
        ix=np.array(perm); idx=np.concatenate([np.arange(i*n,(i+1)*n) for i in ix]); check(td(rho[np.ix_(idx,idx)],out[np.ix_(idx,idx)]),D)
    return D
for r in range(1,6):
    n=2*r; C=unitary(n); Ws=[]
    for a,b in v:
        F=np.array([[a,-b.conjugate()],[b,a.conjugate()]])
        Ws.append(C@np.kron(F,np.eye(r)))
    W=np.zeros((4*n,4*n),complex)
    for i,A in enumerate(Ws): W[i*n:(i+1)*n,i*n:(i+1)*n]=A
    # Mix only the unoccupied input complement to make a globally noncontrolled unitary.
    off=[i*n+r+j for i in range(4) for j in range(r)]
    X=np.eye(4*n,dtype=complex); X[np.ix_(off,off)]=unitary(4*r); W=W@X
    ix=[i*n+j for i in range(4) for j in range(r)]
    for k in (1,2,4*r):
        for weights in ([1,1,1,1],[1,2,3,4]):
            for cq in (False,True):
                small=rho_rand(4*r,k).reshape(4,r,4,r)
                if cq:
                    small=small.copy()
                    for i,j in permutations(range(4),2): small[i,:,j,:]=0
                p=np.array([np.trace(small[i,:,i,:]).real for i in range(4)])
                scale=np.sqrt(np.array(weights)/sum(weights)/p); small=small*scale[:,None,None,None]*scale[None,None,:,None]
                full=np.zeros((4*n,4*n),complex); full[np.ix_(ix,ix)]=small.reshape(4*r,4*r)
                # A pure state on 4 source labels cannot give memory rank >4.
                if np.linalg.matrix_rank(np.einsum('iaib->ab',full.reshape(4,n,4,n)),tol=1e-10)!=r: continue
                audit(full,W,r)
# Exact stationary witness: pre-existing orthogonal supports, arbitrary coherence.
n=8; W=np.zeros((32,32),complex)
for i in range(4):
    U=np.zeros((n,n),complex)
    for j in range(4):
        def F(t):
            a,b=t;return np.array([[a,-b.conjugate()],[b,a.conjugate()]])
        U[2*j:2*j+2,2*j:2*j+2]=F(v[j]).conj().T@F(v[i])
    W[i*n:(i+1)*n,i*n:(i+1)*n]=U
C=np.eye(32)[:,[i*n+2*i for i in range(4)]]
for k in (1,2,4):
    R=rho_rand(4,k); rho=C@R@C.conj().T; check(audit(rho,W,4),0.)
    check(td(rho,np.eye(32)@rho@np.eye(32)),0.)
# Wrong-probe control: identity preserves state but cannot implement H on E01.
E=np.zeros((4,4));E[0,1]=1;check(H.T[0,1],0);ge(np.linalg.norm(E-H.T*E),1)
for r,expected in [(1,1/4),(2,1/12),(3,1/36),(4,0)]:check((4/r-1)/12,expected)
print(f'{checks} assertions PASS; max equality residual {worst:.3e}')
print('Uniform p rank 1,2,3 lower bounds: 1/4, 1/12, 1/36; rank 4 exact stationary controls PASS')
