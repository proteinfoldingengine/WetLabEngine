import numpy as np
from itertools import permutations
rng=np.random.default_rng(813)
count=0; worst=0.
def ck(a,b):
    global count,worst
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<2e-10,e
    count+=1; worst=max(worst,e)
def dag(a):return a.conj().T
def pr(v):return np.outer(v,v.conj())
def frame(v):
    k=len(v); Q=np.linalg.qr(np.column_stack([v,np.eye(k)]))[0]
    Q[:,0]=v
    return Q
# Rows of V are unit rays; H is the ordinary Gram.
def audit(V,p):
    m,k=V.shape;n=m*k; H=V.conj()@V.T
    F=[frame(v) for v in V]; I=np.eye(n,dtype=complex)
    code=I[:,::k]; sigma=(code*p)@dag(code)
    U=[]
    for i in range(m):
        A=np.zeros((n,n),complex)
        for j in range(m): A[j*k:(j+1)*k,j*k:(j+1)*k]=dag(F[j])@F[i]
        U.append(A);ck(dag(A)@A,I);ck(A@code[:,i],code[:,i])
    Y=np.array([[A@code[:,j] for A in U] for j in range(m)])
    for j in range(m):ck(Y[j].conj()@Y[j].T,H)
    for i in range(m):ck(Y[:,i].conj()@Y[:,i].T,np.eye(m))
    for i in range(m):
        for j in range(m):ck(np.trace(U[i]@sigma@dag(U[j])),H[j,i])
    W=np.zeros((m*n,m*n),complex)
    for i,A in enumerate(U):W[i*n:(i+1)*n,i*n:(i+1)*n]=A
    C=np.column_stack([np.kron(np.eye(m)[:,i],code[:,i]) for i in range(m)])
    ck(W@C,C);ck(dag(W)@W,np.eye(m*n))
    for rank in (1,m):
        Z=rng.normal(size=(m,rank))+1j*rng.normal(size=(m,rank)); R=Z@dag(Z)
        scale=np.sqrt(p/R.diagonal().real);R=R*scale[:,None]*scale[None,:]
        rho=C@R@dag(C);ck(W@rho@dag(W),rho);ck(dag(W)@rho@W,rho)
    return H
V=np.array([[1,0],[0,1],[1,1],[1,1j]],complex);V[2:]/=np.sqrt(2)
H=audit(V,np.full(4,.25))
ck(np.max(np.abs(1-H)),np.sqrt(1.5))
for perm in permutations(range(4)):
    ix=np.array(perm);p=np.array([1,2,3,4])/10
    ck(audit(V[ix],p[ix]),H[np.ix_(ix,ix)])
for _ in range(12):
    R=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2));R/=np.linalg.norm(R,axis=1)[:,None]
    audit(R,np.full(4,.25))
# Extreme-projector span in ranks 2,3.
for k in (2,3):
    E=np.eye(k,dtype=complex);R=list(E)
    for i in range(k):
        for j in range(i+1,k):
            for phase in (1,1j):R.append((E[i]+phase*E[j])/np.sqrt(2))
    R=np.array(R);ck(np.linalg.matrix_rank(np.array([pr(v).ravel() for v in R])),k*k)
    audit(R,np.full(k*k,1/(k*k)))
# Nonextreme rank-two Gram with memory n=m=4, versus extreme bound 8.
ph=np.array([1,-1,1,-1]);I=np.eye(4);U=[I,np.diag(-ph),I,np.diag(-ph)]
G=np.array([[np.trace(dag(A)@B)/4 for B in U] for A in U]);ck(G,(np.ones((4,4))+np.outer(ph,ph))/2);ck(np.linalg.matrix_rank(G),2)
for i in range(4):ck(U[i]@I[:,i],I[:,i])
# Opposite-phase probe with same fixed code; sharp off-code exposure bound.
U=[np.diag(ph[i]*ph) for i in range(4)];W=np.diag(np.concatenate([np.diag(A) for A in U]));C=np.eye(16)[:,[0,5,10,15]];ck(W@C,C)
for i in range(4):
    for j in range(4):ck(np.trace(U[i]@dag(U[j]))/4,ph[i]*ph[j])
for t in np.linspace(0,.5,51):
    psi=np.sqrt(1-t)*np.eye(16)[:,0]+np.sqrt(t)*np.eye(16)[:,1]
    ck(np.abs(np.linalg.eigvalsh(pr(psi)-pr(W@psi))).sum()/2,2*np.sqrt(t*(1-t)))
    if t>0:ck(np.linalg.norm(dag(C)@psi)**2,1-t)
# Uniform product-probe support weight is 1/4 for every source density.
for _ in range(16):
    X=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));X=X@dag(X);X/=np.trace(X)
    ck(np.trace(dag(C)@np.kron(X,I/4)@C),.25)
print(f'{count} assertions PASS; max residual {worst:.3e}')
