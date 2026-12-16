"""Same partial polar exchange on two separate fixed chart spaces, with no auxiliary."""
from pathlib import Path
from hashlib import sha1
from itertools import product,permutations
import runpy
import numpy as np
if not __debug__: raise RuntimeError("enable assertions")
path=Path(__file__).resolve().parents[1]/"kl_leaf_access/stock/atomic.py"
b=path.read_bytes()
assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
stock=runpy.run_path(str(path))
def eq(a,b):
    assert np.max(abs(np.asarray(a)-np.asarray(b)))<1e-10
def rows(s):
    return tuple((0,)+tuple(j for j,x in enumerate(s,1) if x&h) for h in (1,2))
def marginal(rho,code,j):
    labels=sorted({s[j] for s in code})
    B=np.zeros((len(labels),len(labels)))
    for i,s in enumerate(code):
        for k,t in enumerate(code):
            if s[:j]+s[j+1:]==t[:j]+t[j+1:]:
                B[labels.index(s[j]),labels.index(t[j])]+=rho[i,k]
    return B
def check(pair,W,goal):
    R,Q=pair
    for r in pair:
        eq(np.trace(r),1)
        eq(r,r.T)
        assert np.linalg.eigvalsh(r).min()>-1e-10
    eq(R@Q,0)
    eq(R.diagonal(),Q.diagonal())
    for code in (sources,list(map(rows,sources))):
        for j in range(len(code[0])):
            eq(marginal(R,code,j),marginal(Q,code,j))
    probs=[]
    for r in pair:
        after=W@r@W.T
        eq(np.trace(after),1)
        probs.append(np.trace(split@after))
    eq(probs,goal)
    return probs
for n in [2,3]:
    tree=(-1,)+(0,)*n
    charts=list(product([1,2,3],repeat=n))
    sources=sorted([s for s in charts if s.count(3)==2],
                   key=lambda s: [(i,v) for i,v in enumerate(s) if v!=3])
    targets=[s for s in charts if s.count(3)==1]
    C=np.zeros((len(targets),len(sources)))
    target_rows=list(map(rows,targets))
    for j,s in enumerate(sources):
        for k,v in product(range(2),range(1,n+1)):
            try:r=stock["atomic"](tree,rows(s),k,v)
            except ValueError as err:
                assert str(err) in ("leaf","same union")
                continue
            C[target_rows.index(tuple(map(tuple,r['after']))),j]=1
    eq(C.sum(0),4)
    L,r,V=np.linalg.svd(C,full_matrices=False)
    assert min(r)>1e-8
    W=L@V
    eq(W.T@W,np.eye(len(sources)))
    I=np.eye(len(charts))
    X=I[:,[charts.index(s) for s in sources]]
    Y=I[:,[charts.index(t) for t in targets]]
    J=Y@W@X.T-X@W.T@Y.T
    U=I+J+J@J
    eq(U.T@U,I)
    eq(U@X,Y@W)
    for g in permutations(range(n)):
        for flip in (0,1):
            rule=lambda s:tuple(3-s[j] if flip and s[j]!=3 else s[j] for j in g)
            G=I[[charts.index(rule(s)) for s in charts]]
            eq(G@U,U@G)
    for s in charts:
        if 3 not in s: eq(U[:,charts.index(s)],I[:,charts.index(s)])
    print(n,'leaves, fixed dimension',len(charts),'edges',int(C.sum()),
          'squared singular values',np.rint(r*r).astype(int).tolist())
    if n==2:
        eq(W,np.full((4,1),.5))
        continue
    assert all(stock['h'](tree,rows(s))==1 for s in sources)
    split=np.diag([int(stock['h'](tree,rows(s))==2) for s in targets])
    A=np.ones((3,3))-np.eye(3)
    F=np.eye(2)[::-1]
    eq(C.T@C,4*np.eye(6)+np.kron(A,np.eye(2)+F))
    eq(C.T@split@C,2*np.eye(6)+np.kron(A,F))
    eq(W.T@split@W,.5*np.eye(6)-np.kron(A,np.eye(2)-F)/8)
    assert np.count_nonzero((abs(W)>1e-10)&(C==0))>0
    x=np.eye(6)[sources.index((1,3,3))]
    y=np.eye(6)[sources.index((3,2,3))]
    pure=[np.outer(x+i*y,x+i*y)/2 for i in [1,-1]]
    print("Pure P(h=2)",*[round(v,6) for v in check(pure,W,[5/8,3/8])])
    D=A/4
    absD=(np.eye(3)+np.ones((3,3))/3)/4
    mixed=[(np.kron(absD,np.eye(2))+i*np.kron(D,F))/2 for i in [1,-1]]
    print("Symmetric P(h=2)",*[round(v,6) for v in check(mixed,W,[5/8,1/4])])
    print("Zero terminal population, equal initial probabilities and one-part marginals.")
print('PASS')
