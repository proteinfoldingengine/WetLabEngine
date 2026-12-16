"""Exact support check and reversible receipt constructions on the inherited grid."""
import runpy
from hashlib import sha1
from pathlib import Path
from itertools import combinations
from collections import Counter
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
src=Path(__file__).resolve().parents[1]/'kl_transformation_phases/graph.py'
b=src.read_bytes()
assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='7849d723111c5962907d72c964c7446565a7954b'
G=runpy.run_path(str(src))
nodes,edges,out,branch,act,faces=[G[k] for k in ('nodes','edges','out','branch','act','faces')]
moves=edges+[(s,s) for s in nodes]
def eq(x,y):
    assert np.max(abs(np.asarray(x)-np.asarray(y)))<1e-10

def check(shell):
    # Direct support up to k edits. No assumption of execution or iteration.
    sets={s:{s} for s in nodes}
    for _ in range(shell):
        sets={s:T.union(*(out[t] for t in T)) for s,T in sets.items()}
    gram={t:np.diag([1/len(sets[s]) if t in sets[s] else 0. for s in nodes]) for t in nodes}
    counts=Counter()
    eps=1/20000
    for i,j in combinations(range(25),2):
        s,u=nodes[i],nodes[j]
        common=sets[s]&sets[u]
        counts[min(len(common),2)]+=1
        if common:
            m=tuple(a if abs(a)>=abs(b) else b for a,b in zip(s,u))
            assert m in common
            assert all(sum(map(abs,m))<sum(map(abs,t)) for t in common-{m})
            for t in common:
                gram[t][i,j]=gram[t][j,i]=eps*((len(common)-1) if m==t else -1)
    for t,M in gram.items():
        assert np.linalg.eigvalsh(M)[0]>-1e-12
        for g in range(4):
            perm=[nodes.index(act(s,g)) for s in nodes]
            eq(M,gram[act(t,g)][np.ix_(perm,perm)])
    eq(sum(gram.values()),np.eye(25))
    print("allowed depth",shell,"pairs with 0, 1, multiple common outputs",counts[0],counts[1],counts[2])

def verify(R,A):
    m=len(R[0])
    assert set(A)==set(moves)
    V=np.zeros((25,m,25))
    for s,t in moves:
        v=A[s,t]
        eq(v@v,1.)
        V[nodes.index(t),:,nodes.index(s)]=v/np.sqrt(1+len(out[s]))
        for g in range(4):
            eq(A[act(s,g),act(t,g)],R[g]@v)
    eq(V.reshape(-1,25).T@V.reshape(-1,25),np.eye(25))
    for s,x,y,t in faces:
        eq(A[x,t]@A[y,t],0.)
    for t in nodes:
        M=np.array([A[z,t] for z,u in moves if u==t])
        eq(M@M.T,np.eye(len(M)))
    def overlap(inc):
        return max(abs(A[s,t]@A[s,u]) for s in nodes
                   for t,u in combinations(out[s]+([s] if inc else []),2))
    return overlap(False),overlap(True)

def three(all_moves):
    e,a,b=np.eye(3)
    n=(a+b)/np.sqrt(2)
    m=(a-b)/np.sqrt(2)
    p=(e+a)/np.sqrt(2)
    q=(e+b)/np.sqrt(2)
    seed=.5*e+np.sqrt(3/8)*(a+b) if all_moves else (e+a+b)/np.sqrt(3)
    R=[np.eye(3),np.diag([1,-1,-1]),np.diag([1,-1,1]),np.diag([1,1,-1])]
    A={}
    def put(s,t,v):
        for g in range(4):
            pair=act(s,g),act(t,g)
            if pair in A: eq(v@R[g].T,A[pair])
            A[pair]=R[g]@v
    for t,v in [((0,0),e),((1,0),m),((2,0),e if all_moves else n),
                ((1,1),b if all_moves else e),((1,-1),a if all_moves else e),
                ((2,1),(e-a)/np.sqrt(2)),((2,-1),(e-b)/np.sqrt(2)),
                ((2,2),e),((2,-2),e)]:
        put(t,t,v)
    put((0,0),(1,0),seed)
    put((1,0),(2,0),n if all_moves else e)
    put((1,0),(1,1),p if all_moves else n)
    put((1,0),(1,-1),q if all_moves else m)
    put((2,0),(2,1),b)
    put((2,0),(2,-1),a)
    put((1,1),(2,1),p)
    put((1,-1),(2,-1),q)
    put((2,1),(2,2),n)
    put((2,-1),(2,-2),n)
    return verify(R,A)

def more(k):
    arms=out[(0,0)]+([(0,0)] if k==5 else [])
    R=[np.eye(k)[[arms.index(act(t,g)) for t in arms]] for g in range(4)]
    A={}
    for s,t in edges:
        v=tuple(y-x for x,y in zip(s,t))
        A[s,t]=np.eye(k)[arms.index(v)]
    for t in nodes:
        v=np.eye(5)[-1] if k==5 else np.ones(4)-sum(A[u,t] for u,w in edges if w==t)
        A[t,t]=v/np.linalg.norm(v)
    return verify(R,A)

def simplex():
    arms=out[(0,0)]
    R=[np.eye(4)[[arms.index(act(t,g)) for t in arms]] for g in range(4)]
    f={t:v for t,v in zip(arms,np.eye(4))}
    A={}
    for s,t in edges:
        v=tuple(y-x for x,y in zip(s,t))
        A[s,t]=f[v] if s!=(0,0) else (1-np.sqrt(5))/8+np.sqrt(5)/2*f[v]
    for t in nodes:
        v=sum(f[x] for x in arms if np.dot(t,x)<0)
        if t==(0,0):
            v=np.ones(4)
        elif t in arms:
            z=A[(0,0),t]
            v=v-z*(z@v)
        A[t,t]=v/np.linalg.norm(v)
    return verify(R,A)

for k in range(1,5):check(k)
print("all",len(faces),"two-order squares have distinct last parents with one common output")
for label,observed in [('three, strict',three(False)),('three, including stay',three(True)),
                       ('four, strict',more(4)),('four, including stay',simplex()),('five, including stay',more(5))]:
    print(label,'max normalized |overlap| without/with stay: %.9f %.9f'%observed)
eq(three(False)[0],1/3)
eq(three(True)[1],1/2)
eq(more(4)[0],0)
eq(simplex()[1],1/4)
eq(more(5)[1],0)
print("PASS")
