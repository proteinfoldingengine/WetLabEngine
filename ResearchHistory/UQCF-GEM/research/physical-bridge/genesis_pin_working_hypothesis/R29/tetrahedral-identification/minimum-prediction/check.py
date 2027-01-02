"""Independent numerical controls from the archived matrices. Assertions required."""
from hashlib import sha256
from itertools import permutations,product
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType("source")
exec(compile(raw,"history_algebra.py","exec"),src.__dict__)
I=np.eye(3)
P=np.array(src.tetrahedral_projectors()).real
k=src.tetrahedral_weight()
j=np.arange(3)
L=range(4)
S=3*(I-P)[:,(j+1)%3,(j+2)%3]
M=np.einsum('ij,ikl->jkl',S,2*I-3*P)/4
basis=np.stack([I,*M])
rng=np.random.default_rng(20270101)
def near(x,y):
    assert np.max(np.abs(x-y))<2e-10
def adj(X):
    return X.conj().swapaxes(-1,-2)
def phi(X):
    return k*np.sum(P@X@P,axis=0)
def T(G):
    ans=0.
    for i in L:
        A,B,C=np.delete(G,i,axis=0)
        D=A@B+B@C+C@A
        ans+=np.linalg.norm(D-adj(D))**2
    return ans
def instrument(Bs):
    eig,V=np.linalg.eigh(Bs)
    assert eig.min()>-1.e-12
    return np.einsum('iaj,ijk,abc->ikbc',V,np.array([np.diag(np.sqrt(np.maximum(e,0)/24)) for e in eig]),basis)
def test(A,minimum=True):
    def act(i,X):
        return np.sum(A[i]@X@adj(A[i]),axis=0)
    for X in np.eye(9).reshape(9,3,3):
        near(sum(act(i,X) for i in L),phi(X))
    G=np.stack([act(i,I) for i in L])
    for i in L:
        X=G[i]/3
        for h in range(1,5):
            for a in L:
                near(np.trace(act(a,X)),1/16+(1/32 if a==i else -1/96)*(5/6)**(h-1))
            X=phi(X)
    q=sum(np.trace(act(i,act(a,G[b]/3))) for i,a,b in product(L,repeat=3) if len({i,a,b})==2)
    near(q.imag,0)
    if minimum:
        near(T(G),3/32)
        near(G.imag,0)
        scores=[]
        for i in L:
            y=-8*G[i,(j+1)%3,(j+2)%3].real
            Z=np.sqrt(24)*A[i][:,(j+1)%3,(j+2)%3]
            C=(adj(Z)@Z).real
            w=np.trace(C)/3
            near(np.diag(C),w)
            V=y@C@y
            D=1536*(np.trace(G[i]@act(i,G[i])).real-27/256)+w-1
            near(D,17-18*np.prod(y)-8*w+V)
            scores.append(D)
            if np.min(np.linalg.norm(S-y,axis=1))<1e-8:
                near(D,0)
            else:
                assert 3-np.max(S@y)>=2/11-1e-9
                assert D>=1-1e-9
        near(sum(scores)/1536,131/192-q)
        assert max(abs(z) for z in scores)<1.e-8 or q.real<=87/128+1.e-10
    return q.real,T(G)
for pi in permutations(L):
    near(test(np.sqrt(k)*P[list(pi),None])[0],131/192)
N=I-P
near(test(np.stack([np.tile(I/np.sqrt(8),(4,1,1)),np.sqrt(k)*N],axis=1))[0],113/192)
print("Pinned archive, 24 plane permutations and opposite response passed")
U=np.array([[12,-5,0],[5,12,0],[0,0,13]])/13
def rotated(U,noise):
    # Add small variations preserving the output, allowed by the remaining
    # coefficient degrees of freedom. Vary the imaginary identity couplings.
    Bs=np.zeros((4,4,4),complex)
    Bs[:,0,0]=4
    Bs[:,1:,1:]=(I+np.einsum('ij,ik->ijk',S,S))/2
    Bs[:,1:,0]=(6*S@U.T-S)/4
    if noise:
        pert=S@rng.uniform(-.008,.008,(3,7))
        Bs[:,0,0]-=2*pert[:,0]
        Bs[:,1:,1:]+=np.einsum('ij,jab->iab',pert[:,:4],basis)
        Bs[:,1:,0]+=1j*pert[:,4:]-pert[:,1:4]/2
    Bs[:,0,1:]=Bs[:,1:,0].conj()
    return Bs
near(test(instrument(rotated(U,False)))[0],39677/64896)
count=0
for _ in range(256):
    v=rng.normal(size=3)
    v=v/np.linalg.norm(v)*rng.uniform(.01,.58)
    D=np.cross(I,v)
    Q=(I+D/2)@np.linalg.inv(I-D/2)
    Bs=rotated(Q,True)
    if np.linalg.eigvalsh(Bs).min()>1e-8:
        test(instrument(Bs))
        count+=1
assert count>=100
print("Rotated rational example and at least 100 positive perturbed instruments with complex Kraus operators passed")
for t in np.linspace(-1,1,17):
    H=np.array([[16,5,5,5],[5,4,2,2],[5,2,4,2],[5,2,2,4]])
    D=np.zeros((4,4),complex)
    D[1:3,1:3]=[[1,1j],[-1j,-1]]
    Bs=np.array([(np.diag([1,*v])@H@np.diag([1,*v])+v[2]*t*D)/4 for v in S])
    q,c=test(instrument(Bs),abs(t)<1e-10)
    near(c,3/32+t*t/1152)
    near(q,229/384)
print("17 continuous-family controls passed using direct Kraus propagation")
