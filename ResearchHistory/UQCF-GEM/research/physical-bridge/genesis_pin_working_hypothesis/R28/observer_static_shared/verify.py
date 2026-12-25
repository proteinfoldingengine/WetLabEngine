import itertools as it
import math
import numpy as np
rng=np.random.default_rng(20261225)
tol=1e-10

def close(a,b):
    assert np.max(np.abs(a-b)) < tol
def distance(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
def haar(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))

pairs=slots=swaps=cov=0
for d in (3,4,5):
    n=d-1
    V=np.zeros((d**n,d),complex)
    for h in range(d):
        rest=[i for i in range(d) if i!=h]
        for p in it.permutations(rest):
            inv=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
            V[np.ravel_multi_index(p,(d,)*n),h]=(-1)**(h+inv)/math.sqrt(math.factorial(n))
    close(V.conj().T@V,np.eye(d))
    T=V.reshape((d,)*n+(d,))
    U=haar(d)
    W=T.copy()
    for k in range(n):
        W=np.moveaxis(np.tensordot(U,W,axes=(1,k)),0,k)
    close(W.reshape(V.shape),np.linalg.det(U)*V@U.conj());cov+=1
    close(np.swapaxes(T,0,1),-T)
    F=haar(d)
    for r in (1,0,.25,.81):
        u=F[:,0];v=math.sqrt(r)*u+1j*math.sqrt(1-r)*F[:,1]
        A,B=[(np.eye(d)-np.outer(x,x.conj()))/n for x in (u,v)]
        X,Y=[V@Z@V.conj().T for Z in (A,B)]
        for Z,G in ((A,X),(B,Y)):
            close(V.conj().T@G@V,Z)
            close(np.sort(np.linalg.eigvalsh(G))[-d:],np.sort(np.linalg.eigvalsh(Z)))
            close(G.reshape((d,)*(2*n)).swapaxes(0,1).swapaxes(n,n+1),G.reshape((d,)*(2*n)));swaps+=1
            close(np.eye(len(G))@G,G)
        for k in range(n):
            M=np.moveaxis(T,k,0).reshape(d,-1,d)
            reds=[np.einsum('aji,il,bjl->ab',M,Z,M.conj()) for Z in (A,B)]
            for Z,R in zip((A,B),reds):close(R,(np.eye(d)-Z.T)/n)
            close(distance(*reds),math.sqrt(1-r)/n**2);slots+=1
        close(distance(X,Y),distance(A,B))
        close(distance(A,B),math.sqrt(1-r)/n)
        close(np.eye(d)@A,A);close(np.eye(d)@B,B)
        pairs+=1
print(dict(pairs=pairs,slot_pairs=slots,swap_controls=swaps,covariance=cov,failed=0))
