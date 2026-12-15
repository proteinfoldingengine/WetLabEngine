"""Brute-force validation of the 'unlabeled (leaf-symmetrized) lift' lemmas on small set systems.
World W = incidence matrix (charts x leaves). Lift: |W~> = normalized sum over DISTINCT column-permutations of W
(computational basis = incidence bits, qubit (chart i, leaf v)). Erasure of chart set S = all qubits of those charts.
Lemmas (proved in RESULT.md, tested here against exact partial traces):
 L1 diag(Tr_Sc|A~><A~|) == diag(Tr_Sc|B~><B~|)  <=>  S-column histograms of A and B are equal
 L2 Tr_Sc|A~><B~| == 0                          <=>  S^c-column histograms differ
 L3 no 'mixed class' (two columns equal on S^c, different on S) in a world  =>  its reduced state on S is diagonal"""
import numpy as np, itertools, json, random
from collections import Counter
from kl_checker import kl_partial_trace, reduced_blocks

def lift(W):
    n,M=W.shape; vecs=set()
    for p in itertools.permutations(range(M)):
        vecs.add(tuple(W[:,p].reshape(-1)))
    v=np.zeros(2**(n*M))
    for bits in vecs: v[int(''.join(map(str,bits)),2)]=1
    return v/np.linalg.norm(v)
def hist(W,S): return Counter(tuple(W[list(S),m]) for m in range(W.shape[1]))
def mixed(W,S):
    Sc=[i for i in range(W.shape[0]) if i not in S]; seen={}
    for m in range(W.shape[1]):
        k=tuple(W[Sc,m]); s=tuple(W[list(S),m])
        if k in seen and seen[k]!=s: return True
        seen.setdefault(k,s)
    return False
def check(A,B):
    n,M=A.shape; a,b=lift(A),lift(B); assert abs(a@b)<1e-12
    dims=[2]*(n*M); rows=[]
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            q=[i*M+v for i in S for v in range(M)]
            R=reduced_blocks([a,b],dims,q)
            diag_eq=np.allclose(np.diag(R[(0,0)]),np.diag(R[(1,1)]))
            cross0=np.allclose(R[(0,1)],0)
            assert diag_eq==(hist(A,S)==hist(B,S)),('L1',S)
            Sc=[i for i in range(n) if i not in S]
            assert cross0==(hist(A,Sc)!=hist(B,Sc) if Sc else False),('L2',S)
            for W,Rw in ((A,R[(0,0)]),(B,R[(1,1)])):
                if not mixed(W,S): assert np.allclose(Rw,np.diag(np.diag(Rw))),('L3',S)
            pt=kl_partial_trace([a,b],dims,q)
            rows.append(dict(S=list(S),**pt))
    return rows
out={}
# 3-chart XOR toy: A: chart0={u,z}, B: chart0={v,w}; chart1={u,v}, chart2={u,w}; leaves u,v,w,z
A=np.array([[1,0,0,1],[1,1,0,0],[1,0,1,0]]); B=np.array([[0,1,1,0],[1,1,0,0],[1,0,1,0]])
r=check(A,B); out['xor_toy_3charts']=r
# random small instances (3 or 4 charts, 3 leaves), distinct column multisets
random.seed(20261206); n_inst=0; n_sets=0
while n_inst<40:
    n=random.choice([3,4]); M=3
    A=np.array([[random.randint(0,1) for _ in range(M)] for _ in range(n)])
    B=A.copy(); i=random.randrange(n); B[i]=[random.randint(0,1) for _ in range(M)]
    if random.random()<0.5: j=random.randrange(n); B[j]=[random.randint(0,1) for _ in range(M)]
    if hist(A,range(n))==hist(B,range(n)): continue
    n_sets+=len(check(A,B)); n_inst+=1
out['random_instances']=dict(instances=n_inst,erasure_sets_checked=n_sets,lemmas_L1_L2_L3='all held (asserted)')
print(json.dumps(out,indent=1))
