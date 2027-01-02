"""Numerical cross-checks in complex coordinates and from the pinned projectors."""
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType("archived")
exec(compile(raw,"history_algebra.py","exec"),src.__dict__)
P=np.array(src.tetrahedral_projectors())
k=src.tetrahedral_weight()
I=np.eye(3,dtype=complex)
N=I-P
rng=np.random.default_rng(20270101)
tol=2.e-10
def near(x,y):
    assert np.max(np.abs(x-y))<tol
def adj(B):
    return B.conj().swapaxes(-1,-2)
def unitary():
    return np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
def ops(A):
    R=I-A
    return [np.array([np.sqrt(k)*A[j] for j in range(4)])[:,None,:,:],
            np.array([[I/np.sqrt(8),np.sqrt(k)*R[j]] for j in range(4)]),
            np.array([[np.sqrt(k/24)*I,np.sqrt(k/2)*(R[j]+I/2),*(np.sqrt(k/8)*R)] for j in range(4)])]
def act(K,X):
    return np.sum(K@X@adj(K),axis=0)
def channel(A,X):
    return k*np.sum(A@X@A,axis=0)
def strength(G):
    total=0
    for j in range(4):
        a,b,c=np.delete(G,j,axis=0)
        M=a@b+b@c+c@a
        total+=np.linalg.norm(M-adj(M))**2
    return total
for pi in permutations(range(4)):
    U=unitary()
    A=U@P[list(pi)]@adj(U)
    for model,target in zip(ops(A),(131/192,113/192,229/384)):
        for X in np.eye(9).reshape(9,3,3):
            near(sum(act(B,X) for B in model),channel(A,X))
        G=np.stack([act(B,I) for B in model])
        near(strength(G),3/32)
        for j in range(4):
            Y=G[j]/3
            for h in range(1,6):
                for l in range(4):
                    near(np.trace(act(model[l],Y)),1/16+(1/32 if l==j else -1/96)*(5/6)**(h-1))
                Y=channel(A,Y)
        q=sum(np.trace(act(model[i],act(model[j],G[l]/3))) for i,j,l in product(range(4),repeat=3) if len({i,j,l})==2)
        near(q,target)
print("Archive hash and 24 label permutations with complex basis changes: all channel, pair, T and q controls passed")
# Normalize at each step, grouping prefixes by their final label.
for model_index,K in enumerate(ops(P)):
    Y=(I/3)[None,:,:]
    count=0
    for depth in range(1,8):
        groups=[]
        for j in range(4):
            out=sum(r@Y@r.conj().T for r in K[j])
            out/=np.trace(out,axis1=-2,axis2=-1)[:,None,None]
            vals=np.linalg.eigvalsh(out)
            if model_index==0:
                near(out@N[j],0)
                assert np.all(np.abs(vals[:,0])<tol) and vals[:,1].min()>tol
            elif model_index==1:
                assert vals.min()>tol
            else:
                assert vals.min()>=1/576-tol
            groups.append(out)
        Y=np.concatenate(groups)
        count+=len(Y)
    assert count==21844
    print(("L","F","R")[model_index],count,"nonempty words through length seven passed")
# Validate the two-step lower bound also on rank-one inputs.
K=ops(P)[2]
for _ in range(64):
    B=unitary()
    X=np.outer(B[:,0],B[:,0].conj())
    for j,l in product(range(4),repeat=2):
        Y=act(K[l],act(K[j],X))
        assert np.linalg.eigvalsh(Y).min()>=1/2304-tol
        assert np.trace(Y).real<=1/4+tol
print("1024 two-step pure input controls passed")

# Evaluate the null map of each symmetric coefficient independently.
def evalmap(x):
    return np.array([[x[0],0,x[2],x[1]],[x[1],x[2],0,x[0]],[x[2],x[1],x[0],0]])
for _ in range(512):
    v=unitary()[:,0]
    B=evalmap(v)
    assert np.linalg.matrix_rank(B)==3
    c=np.linalg.svd(B,full_matrices=True)[2][-1].conj()
    near(B@c,0)
    c*=np.sqrt(18/(3*abs(c[0])**2+2*np.linalg.norm(c[1:])**2))
    assert (abs(c[0])**2/16+np.linalg.norm(c[1:])**2/4)>1
for s in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)):
    near(evalmap(s)@np.array([2,*(-np.array(s))]),0)
print("512 generic complex null vectors violate the channel bound. Four native nulls pass")

# Exercise the real-part angle inequality for both orientations and the bound.
om=np.exp(2j*np.pi/3)
for r in np.linspace(0,4/11,33):
    for _ in range(16):
        a,b=np.exp(2j*np.pi*rng.random(2))
        p=np.exp(2j*np.pi*rng.random())*om**np.arange(3)
        z=a*p+r*b*p.conj()
        z=z/np.abs(z)
        assert (z*np.roll(z.conj(),1)).real.max()<=13/62+tol
near(2/9-13/62,7/558)
print("528 triangular configurations and strict cosine gap passed")
