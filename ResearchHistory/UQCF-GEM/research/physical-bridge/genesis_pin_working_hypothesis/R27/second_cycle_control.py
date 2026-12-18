"""Construct alternatives in physical sector coordinates without resultants."""
import numpy as np
from itertools import combinations
p=np.sqrt([64/72,3/72,5/72])
Q=p*np.array([[1,1,1],[1,1,-1],[1,1j,1],[1,1j,-1]])
G=Q.conj()@Q.T
def loop(g,i,j,k):return g[i,j]*g[j,k]*g[k,i]
rng=np.random.default_rng(2723)
for i,j in combinations(range(3),2):
    k=3-i-j
    # Decompose ray 3 into its projection onto the shared pair and its complement.
    U=np.linalg.qr(Q[[i,j]].T)[0]
    x=U@(U.conj().T@Q[3]);y=Q[3]-x
    c=np.vdot(Q[k],x);d=np.vdot(Q[k],y)
    # Reflect the remaining complex overlap about the center line.
    eta=(c/c.conjugate())*(d.conjugate()/d)
    R=Q.copy();R[3]=x+eta*y
    H=R.conj()@R.T
    assert np.max(abs(abs(H)-abs(G)))<1e-12
    assert abs(loop(H,i,j,3)-loop(G,i,j,3))<1e-12
    assert abs(loop(H,0,1,2)-loop(G,0,1,2))<1e-12
    shift=abs(np.angle(H[k,3]/G[k,3]))
    assert (shift>1e-6)==(k!=2)
    assert np.max(abs(R[:3]-Q[:3]))==0
    for _ in range(64):
        T=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        J=(R@T)*np.exp(2j*np.pi*rng.random((4,1)))
        K=J.conj()@J.T
        assert max(abs(loop(H,*ids)-loop(K,*ids)) for ids in combinations(range(4),3))<1e-12
    print('cycle',i,j,3,'loop phase difference on omitted edge triangle (rad)',shift,'fourth populations',abs(R[3])**2)
