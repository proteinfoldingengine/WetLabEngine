"""Single-use channel comparison. Exact rational arithmetic for the real controls."""
from graph import nodes, edges, branch, param, act, out, faces
from collections import defaultdict
from fractions import Fraction
from math import lcm
from itertools import product
import numpy as np

N=len(nodes)
ix={s:i for i,s in enumerate(nodes)}
degrees=[1+len(out[s]) for s in nodes]
L=lcm(*degrees)**2
def arrays(angles):
    dtype=complex if any(isinstance(x,complex) for x in angles) else np.int64
    A=np.zeros((3,N,N),dtype=dtype)
    A[2]=np.eye(N,dtype=dtype)
    for s,t in edges:
        A[branch(s,t),ix[t],ix[s]]=(*angles,1)[param(s,t)]
    return A

def verify(A):
    assert np.array_equal(sum(K.conj().T@K for K in A),np.diag(degrees))
    for g in range(4):
        perm=[ix[act(s,g)] for s in nodes]
        for j in range(3):
            k=1-j if g&2 and j<2 else j
            assert np.array_equal(A[k][np.ix_(perm,perm)],A[j])
    assert np.array_equal(abs(A),arrays((1,1)))

def moments(A):
    # S=M diag(1/sqrt(D)). S* S is similar to M* M diag(1/D).
    # Each nonzero M entry is unique by its pair of directed edges or stay.
    # Build sparse integer columns of M, accumulating M* M by rows.
    rows=defaultdict(list)
    for K in A:
        nz=[(int(i),int(j),int(K[i,j])) for i,j in zip(*np.nonzero(K))]
        for (i,j,u),(k,l,v) in product(nz,repeat=2):
            rows[i,k].append(((j,l),u*v))
    assert all(len(v)==len(dict(v)) for v in rows.values())
    gram=defaultdict(lambda:defaultdict(int))
    for terms in rows.values():
        for (a,x),(b,y) in product(terms,repeat=2):
            gram[a][b]+=x*y*(L//(degrees[b[0]]*degrees[b[1]]))
    one=sum(gram[a][a] for a in gram)
    two=sum(x*gram[b][a] for a in gram for b,x in gram[a].items())
    three=sum(x*y*gram[c].get(a,0) for a in gram for b,x in gram[a].items()
              for c,y in gram[b].items())
    return [Fraction(z,L**k) for k,z in enumerate((one,two,three),start=1)]

def numeric(A):
    K=A/np.sqrt(degrees)
    S=sum(np.kron(B,B.conj()) for B in K)
    G=S.conj().T@S
    # Cross-check without repeated application of the chart channel.
    return [np.trace(G).real,np.vdot(G,G).real,np.vdot(G,G@G).real]

if __name__=='__main__':
    print("Equal weights per input including stay. Each column norm is one after normalization.")
    results=[]
    for pair in product([1,-1],repeat=2):
        A=arrays(pair)
        verify(A)
        m=moments(A)
        assert np.allclose(list(map(float,m)),numeric(A),atol=1e-10,rtol=0)
        print(pair,*(str(x) for x in m),"M3 %.9f"%float(m[2]))
        results.append(m)
    assert all(m[:2]==results[0][:2] for m in results)
    assert all(m[2]<results[0][2] for m in results[1:])
    print("nonflat phases lower M3 even with fixed edge probabilities")
    for pair in [(1j,1),(1j,-1j)]:
        A=arrays(pair)
        verify(A)
        m=numeric(A)
        assert m[2]<float(results[0][2])
        print(pair,"M3 %.9f"%m[2])
    print("PASS")
