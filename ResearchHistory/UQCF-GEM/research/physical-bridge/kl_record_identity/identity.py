"""Check the record, all legal edges, and two relative-phase controls."""
import numpy as np
from itertools import product
from access import p, sources, stock, steps, reach
charts=sources(2)
n=len(charts)
assert n==25
index={s:i for i,s in enumerate(charts)}
def word(s):
    return '/'.join(''.join(map(str,row)) for row in s)
def lengths(s):
    return tuple(tuple(int(v in row)+int(w in row) for row in s)
                 for v,w in [(1,3),(2,4)])
chain=[(2,0),(2,1),(2,2),(1,2),(0,2)]
assert set(map(lengths,charts))==set(product(chain,repeat=2))
C=np.zeros((n,n),dtype=int)
for s in charts:
    for t in steps(s):
        C[index[t],index[s]]=1
d=np.zeros((5,5),dtype=int)
d[0,1]=d[1,2]=d[3,2]=d[4,3]=1
order=sorted(range(n),key=lambda i:tuple(chain.index(z) for z in lengths(charts[i])))
I=np.eye(5,dtype=int)
assert np.array_equal(C[np.ix_(order,order)],np.kron(d,I)+np.kron(I,d))
def transform(s,row,tree):
    perm=(0,2,1,4,3) if tree else tuple(range(5))
    return tuple(tuple(sorted(perm[v] for v in r)) for r in (s[::-1] if row else s))
def orbit(s):
    return {transform(s,*a) for a in product(range(2),repeat=2)}
def blind(L,R):
    a=set().union(*(reach(s) for s in L))
    b=set().union(*(reach(s) for s in R))
    for i in range(2):
        assert {r[i] for r in a}.isdisjoint({r[i] for r in b})
    return len(a),len(b)
L=orbit(((0,1,2,3),(0,1,2,4)))
R=orbit(((0,1,2,3,4),(0,1,2)))
assert len(L)==len(R)==2 and L.isdisjoint(R)
print("chart count",n,"edges",C.sum())
for s in sorted(L|R):
    assert stock["h"](p,s)==1 and len(steps(s))==2
    assert not any(x['trigger'] for x in steps(s).values())
    hist=sorted(stock["h"](p,t) for t in reach(s))
    assert hist==[1,1,1,2 if s in L else 1]
    print("split" if s in L else "together",word(s),"two quiet moves, reachable h",hist)
print("disjoint projections on either lost row, descendant set sizes",blind(L,R))
L1=orbit(((0,1,3),(0,1,2,4)))
R1=orbit(((0,1,2,3,4),(0,1)))
assert len(L1)==len(R1)==4 and L1.isdisjoint(R1)
assert ((0,1,2,3),(0,2,4)) in L1
for s in L1|R1:
    assert len(steps(s))==1 and next(iter(steps(s).values()))['trigger']==(s in L1)
print("09/10 orbit vs quiet orbit",len(L1),len(R1),"disjoint lost-row projections",blind(L1,R1))
# Unnormalized plus and minus states for integer identities.
u=np.array([int(s in L|R) for s in charts])
v=np.array([int(s in L)-int(s in R) for s in charts])
assert u@u==v@v==4 and u@v==0 and np.array_equal(u*u,v*v)
K=C@C.T-C.T@C
assert np.array_equal(K@u,2*u) and np.array_equal(K@v,-2*v)
E=(K+2*np.eye(n,dtype=int))@(K+2*np.eye(n,dtype=int))
assert np.array_equal(E@u,16*u) and not (E@v).any()
print("integer identities K eigenvalues +2,-2 and effect probabilities 1,0")
print("K spectrum and multiplicities",list(zip(*[a.tolist() for a in np.unique(np.rint(np.linalg.eigvalsh(K)).astype(int),return_counts=True)])))
# Common predecessor interference, including unrelated outgoing edges.
assert len({j for l in L for t in R for j in range(n)
            if C[index[l],j] and C[index[t],j]})==4
for l,t in product(L,R):
    assert C[index[l]]@C[index[t]]==1 and C[:,index[l]]@C[:,index[t]]==0
for alpha,beta in product([0,1,1j,1+2j,-3],repeat=2):
    W=C.astype(complex)*(2-1j)
    for z in L|R:
        W[index[z]]=C[index[z]]*(alpha if z in L else beta)
    G=W@W.conj().T-W.conj().T@W
    assert (u@G@u-v@G@v)/4 == 4*(alpha*complex(beta).conjugate()).real
print("4 common predecessors, weighted mean difference verified for 25 pairs")
# Rephase the graph with inputs held fixed. No state-dependent edge deletion.
phase=np.array([1j if s in R else 1 for s in charts])
for x in product(range(2),repeat=2):
    q=[index[transform(s,*x)] for s in charts]
    assert np.array_equal(C[np.ix_(q,q)],C)
    for w in (u,v,phase):
        assert np.array_equal(w[q],w)
B=phase[:,None]*C*phase.conj()[None,:]
assert np.array_equal(abs(B),C)
H=B@B.conj().T-B.conj().T@B
assert np.array_equal(H,phase[:,None]*K*phase.conj()[None,:])
for w in (u,v):
    assert np.array_equal(H@H@w,4*w) and w@H@w==0
print("rephased graph, fixed records, both K-prime distributions {-2: 1/2, +2: 1/2}")
# Keep one orthogonal label per edge. Tracing labels eliminates all cross-edge products.
tagged=np.zeros_like(K)
for i,j in zip(*np.nonzero(C)):
    A=np.zeros_like(C)
    A[i,j]=1
    tagged+=A@A.T-A.T@A
assert np.array_equal(tagged,np.diag(C.sum(axis=1)-C.sum(axis=0)))
assert np.array_equal(tagged@u,0*u) and np.array_equal(tagged@v,0*v)
print("separate edge sum gives eigenvalue zero on both")
# A positive-weight support control. Keep orthogonal (input,endpoint) flags.
# Same retained reductions for both signs by explicit partial trace.
keys=[(s,t) for s in sorted(L|R) for t in sorted(reach(s))]
for lost in (0,1):
    retained=[(t[1-lost],s,t) for s,t in keys]
    assert len(set(retained))==len(keys)
    outputs=[]
    for vec in (u,v):
        M=np.array([[vec[index[s]]*int(t[lost]==row) for row in stock["legal"](p)]
                    for s,t in keys])
        assert np.trace(M@M.T)==16
        outputs.append(M@M.T)
    assert np.array_equal(*outputs)
print("all-descendant coherent tagged control, either erasure gives identical reductions")
print("PASS")
