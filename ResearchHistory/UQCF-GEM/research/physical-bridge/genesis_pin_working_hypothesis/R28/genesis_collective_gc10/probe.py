"""GC10 numerical challenge only. Python + NumPy. Bloch dots, not amplitudes."""
import numpy as np
from itertools import combinations
X,Y,Z=np.eye(3)
p=np.sqrt(3)/(1+np.sqrt(3))
r=(X+Y+Z)/np.sqrt(3)

def ray(v):
    x,y,z=v
    return np.array([1+z,x+1j*y,0])/np.sqrt(2+2*z)

Q=np.array([ray(v) for v in (X,Y,Z)]+[
    np.sqrt(p)*ray(r)+np.sqrt(1-p)*np.exp(1j*t)*Z
    for t in (0,.05,.10)])
E=[(i,j) for i,j in combinations(range(6),2) if i//3==j//3 or j==i+3]
D=2*abs(Q.conj()@Q.T)**2-1
assert np.allclose(np.diag(D),1)
assert np.allclose([D[i,j] for i,j in E if i<3],0)
assert np.all(np.linalg.eigvalsh(D[3:,3:])>0)
h=1-min(D[i,j] for i,j in E if i>=3)
assert 24*h<1

def dots(q):
    q=q/np.linalg.norm(q,axis=1)[:,None]
    a=2*abs(q.conj()@q.T)**2-1
    return np.array([a[i,j] for i,j in E])

basis=np.eye(18).reshape(-1,6,3)
steps=[1e-6*f*b for f in (1,1j) for b in basis]
J=np.stack([(dots(Q+d)-dots(Q-d))/2e-6 for d in steps],axis=1)
def smallest(J):
    return np.linalg.svd(J,compute_uv=False)[-1]
print('24h, smallest qutrit singular value',24*h,smallest(J))
assert smallest(J)>1e-4

for k in range(6):
    i,j=sorted(set(range(3))-{k%3})
    u,v=np.eye(3)[[i,j]]
    w=-np.eye(3)[k%3]
    c=D[i+3,j+3]
    s=np.sqrt(1-c*c)
    B=np.zeros((6,3))
    B[:3]=np.eye(3)
    B[i+3]=w
    B[j+3]=c*w+s*u
    if k<3:
        a=D[i+3,k+3]
        b=(D[j+3,k+3]-a*c)/s
        B[k+3]=a*w+b*u+np.sqrt(1-a*a-b*b)*v
    V=sorted(set(range(6))-{k})
    L=[(i,j) for i,j in E if k not in (i,j)]
    assert np.allclose(np.linalg.norm(B[V],axis=1),1)
    assert max(B[i]@B[j] for i,j in combinations(V,2))<1-1e-6
    assert np.allclose([B[i]@B[j]-D[i,j] for i,j in L],0)
    A=np.zeros((len(L),6,3))
    for t,(i,j) in enumerate(L):
        A[t,i]=B[j]-D[i,j]*B[i]
        A[t,j]=B[i]-D[i,j]*B[j]
    sig=smallest(A.reshape(len(L),-1))
    print('delete',k,'smallest qubit singular value',sig)
    assert sig>1e-5
