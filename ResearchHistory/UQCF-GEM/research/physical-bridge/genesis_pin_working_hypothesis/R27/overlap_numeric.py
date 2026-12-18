"""Independent coordinate check with rephasing and unitary embeddings."""
import numpy as np
from itertools import combinations
rng=np.random.default_rng(2727)
z=np.array([[np.sqrt(8/9),x*np.sqrt(1/24),y*np.sqrt(5/72)] for x in (1,1j) for y in (1j,-1j)]).T
for n in (3,4,9,27):
 for trial in range(32):
    Q=np.linalg.qr(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))[0]
    V=Q@z*np.exp(2j*np.pi*rng.random(4))
    G=V.conj().T@V
    for i,j in combinations(range(4),2):
        k,l=sorted(set(range(4))-{i,j})
        W=V[:,[i,j]]
        P=W@np.linalg.pinv(W)
        X=P@V[:,k];Y=P@V[:,l]
        # Conjugate Y in an orthonormal basis where the two shared rays are real.
        e=V[:,i];f=V[:,j]*np.exp(-1j*np.angle(G[i,j]))
        f=f-e*np.vdot(e,f); f=f/np.linalg.norm(f)
        F=np.column_stack((e,f))
        Yflip=F@(F.conj().T@Y).conj()
        R=np.linalg.norm(V[:,k]-X)*np.linalg.norm(V[:,l]-Y)
        t=abs(G[k,l])
        assert abs(abs(np.vdot(X,Y))-t)<=R+1e-12
        gap=t-abs(np.vdot(X,Yflip))-R
        assert (gap>1e-9)==(abs(G[i,j])>0.95)
        if gap>0:assert abs(gap-0.000631160)<1e-9
print('128 frames, 768 shared edges passed')
