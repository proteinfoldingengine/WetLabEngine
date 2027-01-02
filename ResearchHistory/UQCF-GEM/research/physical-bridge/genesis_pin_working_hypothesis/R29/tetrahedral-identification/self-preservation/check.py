"""Independent numerical controls, Python 3.11+, NumPy. Use with pinned history_algebra.py."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType('archived')
exec(compile(raw,'history_algebra.py','exec'),src.__dict__)
I=np.eye(3,dtype=complex)
L=range(4)
P0=src.tetrahedral_projectors()
k=src.tetrahedral_weight()
rng=np.random.default_rng(130831)
tol=3e-11

def near(x,y):
    assert np.max(abs(np.asarray(x)-y))<tol

def trdist(x,y):
    return np.sum(abs(np.linalg.eigvalsh(x-y)))/2

def reconstruct(frame):
    # Cyclic sum of all pair commutators, followed by normalization via total trace.
    squares=[]
    for a in L:
        t=np.delete(frame,a,axis=0)
        J=sum(t[j]@t[(j+1)%3]-t[(j+1)%3]@t[j] for j in range(3))
        squares.append(J.conj().T@J)
    scale=3/np.trace(sum(squares))
    return scale*np.array(squares),scale

def iso(m):
    return np.linalg.qr(rng.normal(size=(m,3))+1j*rng.normal(size=(m,3)))[0]

def act(K,X):
    return np.sum(K@X@K.conj().transpose(0,2,1),axis=0)

# Independent coordinate basis for 3 freely chosen traceless matrices with the
# fourth equal to their negative sum. Null lines recovered from plane overlaps.
units=np.eye(9).reshape(9,3,3)
basis=[np.diag([1,-1,0]),np.diag([1,1,-2])]
for a,b in combinations(range(3),2):
    m=units[3*a+b]
    basis.extend([m+m.T,1j*(m-m.T)])
coeff=np.vstack([np.eye(3),-np.ones((1,3))])
edges=list(combinations(L,2))

def null_test(p):
    rows=[]
    for a,b in edges:
        val,directions=np.linalg.eigh(p[a]+p[b])
        near(val[-1],2)
        u=directions[:,-1]
        cols=[c*M@u for c in coeff[a]-coeff[b] for M in basis]
        mat=np.array(cols).T
        rows.append(np.vstack([mat.real,mat.imag]))
    counts=Counter()
    for mask in range(64):
        idx=[a for a in range(6) if (mask>>a)&1]
        rank=np.linalg.matrix_rank(np.vstack([rows[j] for j in idx]),tol=tol) if idx else 0
        counts[len(idx),24-rank]+=1
    assert counts=={(0,24):1,(1,19):6,(2,14):15,(3,9):20,(4,4):15,(5,1):6,(6,1):1}

J=[]
for a,b in combinations(range(3),2):
    m=units[3*a+b]
    J.append((m-m.T)/np.sqrt(2))

frames=0
for count in range(12):
    U=iso(3)
    P=U@np.stack(P0)@U.conj().T
    N=I-P
    E=k*P
    # Form the rival as a sum of two positive-output branches.
    T=np.array([sum(m.conj().T@m for m in ((I+np.sqrt(3)*n)/4,(I-np.sqrt(3)*n)/4)) for n in N])
    near(E+T,I/2)
    for order in permutations(L):
        for family in (E,T):
            rec,mult=reconstruct(family[list(order)])
            near(mult,32)
            near(rec,E[list(order)])
            frames+=1
    null_test(P)
    old=np.stack([U@src.branch_state(I/3,P0,[a],k)@U.conj().T for a in L])
    new=4*T/3
    near(old,4*E/3)
    near(np.linalg.eigvalsh(I-2*new),[-1/3,2/3,2/3])
    for a,b in edges:
        near(trdist(old[a],old[b]),trdist(new[a],new[b]))
    for K in [U@np.stack(J)@U.conj().T,np.array([I]), *[iso(12).reshape(4,3,3) for _ in range(16)]]:
        near(sum(h.conj().T@h for h in K),I)
        z=sum(np.trace(n@act(K,n)).real for n in N)/4
        assert -tol<z<1+tol
        for A,B in ((old,new),(new,old)):
            error=[trdist(act(K,x),y) for x,y in zip(A,B)]
            assert np.mean(error)>=1/6+z/2-tol
            if len(K)==3:
                near(z,0)
                near(error,1/6)
                for x,y in zip(A,B):
                    near(act(K,x),(y+I/3)/2)
    # Positivity alone permits unrelated effects.
    for _ in range(12):
        ops=iso(12).reshape(4,3,3)
        frame=ops.conj().transpose(0,2,1)@ops
        near(sum(frame),I)
        rec,_=reconstruct(frame)
        assert np.linalg.norm(frame-rec)>1e-5
print('archive hash verified, conjugated reconstructions',frames)
print('nullity tests',12*64,'channel-direction tests',12*18*2,'unrelated positive controls',12*12)
print('attaining Kraus matrices tested for 12 complex bases, both directions and all four inputs')
