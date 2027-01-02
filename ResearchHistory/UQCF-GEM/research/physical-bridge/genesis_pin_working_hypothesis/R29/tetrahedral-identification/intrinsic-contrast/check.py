"""Independent numeric controls from the archived projectors and rotated coordinates."""
import numpy as np
from fractions import Fraction
from itertools import permutations,product,combinations
from hashlib import sha256
from pathlib import Path
from types import ModuleType
import sys

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType('original')
exec(compile(raw,'history_algebra.py','exec'),src.__dict__)
P=src.tetrahedral_projectors()
k=src.tetrahedral_weight()
I=np.eye(3,dtype=complex)
L=range(4)
A=np.array(P)
N=I-A
rng=np.random.default_rng(8229)
tol=2e-11

def near(x,y):
    assert np.max(abs(np.asarray(x)-y))<tol

def rotation():
    return np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]

def native(X):
    return k*sum(p@X@p for p in P)

def intrinsic_basis(B):
    # Include all three differences to avoid privileging a starting index.
    D=np.stack([(B[j]-B[(j+1)%3]).reshape(-1) for j in range(3)])
    _,v,s=np.linalg.svd(D)
    near(v[-1],0)
    assert v[1]>0
    # SVD may use complex linear combinations. Use a real representation instead.
    rows=np.concatenate([D.real,D.imag],axis=1)
    _,vals,vec=np.linalg.svd(rows)
    near(vals[-1],0)
    return [z[:9].reshape(3,3)+1j*z[9:].reshape(3,3) for z in vec[:2]]

for trial in range(32):
    Q=rotation()
    indices=rng.permutation(4)
    original=Q@A[indices]@Q.conj().T
    B=original if trial%2==0 else I-original
    for i in L:
        others=np.delete(B,i,axis=0)
        X,Y=intrinsic_basis(others)
        C=X@Y-Y@X
        K=C.conj().T@C
        near(2*K/np.trace(K),original[i])
        # Recover the underlying plane via an ordinary variance of the triple.
        V=others-others.mean(axis=0)
        W=np.sum(V@V,axis=0)
        near(W,20*original[i]/27+8*(I-original[i])/27)
        vals,U=np.linalg.eigh(W)
        n=U[:,0]
        H=U[:,1:]
        for _ in range(16):
            a,b=rng.normal(size=2)
            T=(a*X+b*Y)/np.hypot(a,b)
            near(np.linalg.norm(T@n)**2,1/6)
            near(np.linalg.eigvalsh(H.conj().T@T@T@H),[1/3,1/2])
            near(n.conj()@T@n,0)
            near((H.conj().T@T@H)@(H.conj().T@T@H),np.eye(2)/3)
print('32 complex coordinate changes, 128 omitted-plane recoveries, 2048 contrasts passed')

# Alternative real Kraus factors and Levi-Civita cross products for comparison.
modes=[]
modes.append([[np.sqrt(k)*p] for p in P])
modes.append([[(I+np.sqrt(3)*m)/4,(I-np.sqrt(3)*m)/4] for m in N])
assert all(np.linalg.svd(H,compute_uv=False).min()>.15 for ops in modes[1] for H in ops)
modes.append([[np.sqrt(k)*np.cross(n,np.eye(3)).T]
              for n in [np.linalg.eigh(m)[1][:,-1].real for m in N]])

def act(ops,X):
    return sum(a@X@a.conj().T for a in ops)

for E in np.eye(9).reshape(9,3,3):
    near(sum(act(ops,E) for ops in modes[1]),native(E))
    near(sum(act(ops,E) for ops in modes[2]),(np.trace(E)*I-E.T)/2)
words=[w for n in range(4) for w in product(L,repeat=n)]
rows=[]
for w in words:
    values=[]
    for mode,ops in enumerate(modes):
        X=I/3
        for i in w:
            X=act(ops[i],X)
        if mode==0:
            near(np.trace(X),src.branch_probability(I/3,P,w,k))
        if mode==1:
            assert np.linalg.eigvalsh(X)[0]>0
        value=Fraction(float(np.trace(X).real)).limit_denominator(10**5)
        near(np.trace(X),float(value))
        values.append(str(value))
    rows.append(''.join(map(str,w))+'|'+'|'.join(values)+'\n')
digest=sha256(''.join(rows).encode()).hexdigest()
assert digest=='1573978dd09eb3fc6f19a67d8d1fb89188917b9e532432cfccc1a60525753402'
print('pinned source, invertible real factors, 85 words per model',digest)

# The matching theorem is analytic. These are controls on geometry only.
n=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])/np.sqrt(3)
pi=list(permutations(L))
O=[np.eye(3),-np.eye(3)]
for _ in range(100):
    M=np.linalg.qr(rng.normal(size=(3,3)))[0]
    O.extend([M,-M])
for U in O:
    r=n@U@n.T
    for sign in [1,-1]:
        W=np.ones((4,4))/4-sign*3*r/4
        near(W@W.T,np.eye(4))
        near(W.sum(axis=1),np.ones(4))
        best=max(min(sign*r[j,p[j]] for j in L) for p in pi)
        assert best>=1/3-tol
        if np.allclose(sign*U,-np.eye(3)):
            near(best,1/3)
print('anonymous sign matches checked in 202 geometric orientations, including two sharp controls')

# Independently use the archived branch states. Check all 12 contrasts.
for i in L:
    for j,l in combinations([r for r in L if r!=i],2):
        X=src.branch_state(I/3,P,(j,i),k)
        Y=src.branch_state(I/3,P,(l,i),k)
        near((X-Y)@(X-Y),12*P[i]/25)
        near(np.linalg.eigvalsh(X-Y),[-2*np.sqrt(3)/5,0,2*np.sqrt(3)/5])
        for m,value in enumerate([27/64,33/64]):
            out=[act(ops,I) for ops in modes[m]]
            near(sum(np.linalg.eigvalsh(f@f@f).sum() for f in out),value)
print('12 state-difference spectra from original source and both cubic diagnostics checked')
