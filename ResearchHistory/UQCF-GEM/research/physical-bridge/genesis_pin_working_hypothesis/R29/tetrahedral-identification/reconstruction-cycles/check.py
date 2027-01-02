"""Numerical cross-checks using the pinned source. Run with assertions enabled."""
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import sys
from types import ModuleType
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType('archived')
exec(compile(raw,'history_algebra.py','exec'),src.__dict__)
P=np.array(src.tetrahedral_projectors())
k=src.tetrahedral_weight()
I=np.eye(3)
L=range(4)
N=I-P
E=k*P
F=I/2-E
rng=np.random.default_rng(20270101)
tol=3e-11
s=np.stack([3*N[:,a,b].real for a,b in [(1,2),(2,0),(0,1)]],axis=1)
def near(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<tol

def adj(A):
    return A.conj().swapaxes(-1,-2)

def basis(iscomplex=False):
    q=rng.standard_normal((3,3))
    if iscomplex:
        q=q+1j*rng.standard_normal((3,3))
    return np.linalg.qr(q)[0]

def faces(A):
    W=[]
    for i in L:
        v=np.delete(A,i,axis=0)
        t=sum(v[j]@v[(j+1)%3] for j in range(3))
        W.append((-1)**i*(t-adj(t)))
    near(sum(W),0)
    return np.array(W)

def reconstruct(A):
    W=faces(A)
    K=adj(W)@W
    c=np.trace(sum(K)).real/3
    assert c>tol
    near(sum(K),c*I)
    return K/c,c

def off(V):
    B=np.zeros((len(V),3,3),dtype=complex)
    B[:,[1,2,0],[2,0,1]]=V
    return B+adj(B)

def phase(theta):
    return I/4-off(s*np.exp(1j*theta))/8

near(phase(0),E)
near(phase(np.pi),F)
for j in range(24):
    U=basis()
    if j%2:
        U[:,0]*=-1
    T=U@s.T
    scale=rng.uniform(0.21,0.67)
    A=I/4-off(T.T)*scale/8
    near(sum(A),I)
    assert np.min(np.linalg.eigvalsh(A))>0
    V=basis(True)
    X=V@A@adj(V)
    H=V@U@E@U.T@adj(V)
    for pi in permutations(L):
        Y,c=reconstruct(X[list(pi)])
        near(c,scale**4/32)
        near(Y,H[list(pi)])
        B,c=reconstruct(Y)
        near(B,Y)
        near(c,1/32)
    Y,c=reconstruct(I/4-off(T.T)/8)
    near(Y,U@E@U.T)
    near(c,1/32)
print("Archive digest passed. Real frames: 24 coordinate and scale trials x 24 permutations, output and repeat reconstruction passed")

C=np.array([phase(t*2*np.pi/7) for t in (1,4,2)])
assert len(set(np.round(np.linalg.det(C[:,0]).real,10)))==3
near(reconstruct(phase(np.pi/4))[0],F)
for j,t in enumerate([2*np.pi*r/7 for r in (1,4,2)]+list(rng.uniform(-np.pi,np.pi,60))):
    A=phase(t)
    near(sum(A),I)
    eig=np.sort((1-np.cos(t+2*np.pi*np.arange(3)/3))/4)
    near(np.linalg.eigvalsh(A),eig)
    for a,b in permutations(L,2):
        near(np.linalg.eigvalsh(A[a]-A[b]),np.sqrt(2)*np.array([-1,0,1])/4)
    if j<3:
        assert eig[0]>tol
        near(reconstruct(A)[0],C[(j+1)%3])
        assert np.trace(A[0].T@A[0]).real<9/32-tol
    V=basis(True)
    g,c=reconstruct(V@A@adj(V))
    near(c,1/32)
    near(g,V@phase(4*t)@adj(V))
print("Complex controls: 63 phases with coordinate changes, full-rank three-cycle, transpose-pairing mismatch and preimage of F passed")

def orig(i,Y):
    return k*P[i]@Y@P[i]

def rev(i,Y):
    return Y/8+k*N[i]@Y@N[i]

def phi(Y):
    return sum(orig(i,Y) for i in L)

for fn,B,target in [(orig,E,131/192),(rev,F,113/192)]:
    near(reconstruct(B)[0],E)
    for h in range(1,9):
        for i,j in product(L,repeat=2):
            Y=fn(i,I/3)
            for _ in range(h-1):
                Y=phi(Y)
            near(np.trace(fn(j,Y)),1/16+(1/32 if i==j else -1/96)*(5/6)**(h-1))
    total=sum(np.trace(fn(i,fn(j,fn(m,I/3)))) for i,j,m in product(L,repeat=3) if len({i,j,m})==2)
    near(total,target)
print("Both archived orientations: all label pairs at separations 1..8, reconstruction and three-position predictions passed")

def state():
    B=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    A=B@adj(B)
    return A/np.trace(A)

def score(B,T):
    return np.trace(B[:,None]@T,axis1=-2,axis2=-1).real.max(axis=1).sum()/len(T)

for a in L:
    T=[]
    for b in L:
        if a!=b:
            v=np.linalg.eigh(P[a]+P[b])[1][:,-1]
            T.append(np.outer(v,v.conj()))
    near(score(E,T),1/2)
    near(score(F,T),5/12)
    near(score(E,np.delete(N,a,axis=0)),4/9)
    near(score(F,np.delete(N,a,axis=0)),5/9)
for _ in range(512):
    T=np.array([state() for _ in range(3)])
    near(score(E,T[:2]),score(F,T[:2]))
    gap=score(E,T)-score(F,T)
    X=np.trace(N[:,None]@T,axis1=-2,axis2=-1).real
    near(gap,(np.median(X,axis=1).sum()-4/3)/8)
    assert gap<=1/12+tol
print("All native triples and 512 complex state triples: binary equality, median identity and sharp upper bound passed")

# Residual tests. These algebraic frames need not all be realizable instruments.
plane=np.array([[1,-1,0],[1,1,-2]],float)/np.sqrt([[2],[6]])
def skew(v):
    return np.cross(v,I).T
for rank in [1,2]:
    for _ in range(128):
        U=basis()
        B=basis()
        b=B[:,2]
        D=plane[:rank].T@np.diag(rng.uniform(.03,.25,rank))@B[:,:rank].T
        A=basis()@D/np.sqrt(2)
        near(D.T@D,2*A.T@A)
        near(A@b,0)
        H=off(I)+np.array([np.diag(d)+1j*skew(a) for d,a in zip(D.T,A.T)])
        G=I/4-np.einsum('ij,jkl->ikl',s@U.T,H)/8
        for a,m in product(L,repeat=2):
            near(np.trace(G[a].T@G[m]),np.trace(E[a]@E[m]))
            near(np.trace(G[a].T@phi(G[m])),np.trace(E[a]@phi(E[m])))
        brackets=np.array([H[j]@H[m]-H[m]@H[j] for j,m in [(1,2),(2,0),(0,1)]])
        cost=np.linalg.norm(brackets)**2/2
        near(cost,32*np.linalg.norm(faces(G))**2)
        u=np.roll(D,-2,axis=0)-np.roll(D,-1,axis=0)
        V=np.cross(u,I)
        W=np.cross(u,A)
        cof=np.cross(np.roll(A,-1,axis=0),np.roll(A,-2,axis=0))
        Y=A.T-np.trace(A)*I+W
        Q=I-np.outer(b,b)
        near(W@Q,0)
        near(np.linalg.norm(Y@Q),np.linalg.norm(Q@A))
        assert np.linalg.norm(Q@A)**2>=2*abs(np.trace(cof))-tol
        d=np.linalg.norm(np.diagonal(brackets,axis1=1,axis2=2))**2/2
        near(cost,3+np.linalg.norm(V-cof)**2-2*np.trace(cof)+np.linalg.norm(Y)**2+d)
        assert cost>3+tol
print("256 residual controls at ranks one and two: pair calibration, trace expansion, projection inequality and strictness passed")
