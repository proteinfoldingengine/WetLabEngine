"""Replay the stock chart and compute the joint dimension of sharp endpoint sectors."""
from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import runpy
from itertools import product
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
base=Path(__file__).resolve().parents[1]/'kl_correction_reference_reuse'
for f,h in [('response.py','fc3623572f5104356d576b67b9bae53bce85b728'),
            ('pins.json','6c95f56692f907d87a9663000e1771e8a032b291')]:
    b=(base/f).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
with redirect_stdout(StringIO()):
    stock=runpy.run_path(str(base/'response.py'))['stock']
S,T,legal,lift=[stock[k] for k in ('S','T','legal','lift')]
idx=[S.index(t) for t in T]
def eq(a,b):
    assert np.max(abs(np.asarray(a)-np.asarray(b)))<1e-10
def flip(s):return tuple(3-i if i!=3 else i for i in s)
def check(name,V,expect,uniform=False):
    assert V.shape[::2]==(4,9)
    E=np.array([M.T@M for M in V])
    eq(sum(E),np.eye(9))
    for f in (flip,lambda s:s[::-1]):
        pi=[S.index(f(s)) for s in S]
        for i,t in enumerate(T):eq(E[T.index(f(t))],E[i][np.ix_(pi,pi)])
    for i,t in enumerate(T):
        for j,s in enumerate(S):
            if t not in legal[s]:eq(V[i,:,j],0)
            if uniform:eq(E[i,j,j],float(t in legal[s])/len(legal[s]))
            if s in T:eq(E[i,j,j],int(s==t))
    ranks=[int(np.linalg.matrix_rank(M,tol=1e-9)) for M in E]
    assert sum(ranks)==expect
    # Compression to direct sum of the actual endpoint ranges.
    W=np.vstack([np.linalg.svd(M,full_matrices=False)[0][:,:r].T@M for M,r in zip(V,ranks)])
    eq(W.T@W,np.eye(9))
    assert W.shape==(expect,9)
    print(name,ranks,'sum',expect,'extra',expect-9)
    return E
print('input charts',len(S),'terminals',len(T),'incidences',sum(map(len,legal.values())))
for t in T:
    pre=[s for s in S if t in legal[s]]
    masks=[tuple(int(i==3) for i in s) for s in pre]
    assert len(set(masks))==4
    cols=np.array([[1,x,y,x*y] for x,y in masks])
    assert abs(round(np.linalg.det(cols)))==1
    for i,s in enumerate(pre):
        for u in pre[:i]:
            if (3,3) not in (s,u):assert legal[s]&legal[u]=={t}
print('Each origin set has four independent functions 1, x, y, xy')
dims=[r for r in product(range(1,10),repeat=4) if sum(r)==9]
sym=[r for r in dims if r[0]==r[3] and r[1]==r[2]]
assert len(dims)==56 and not sym
print('positive rank partitions of nine',len(dims),'holder symmetric',len(sym))
q=2**-.5
def stockmap(u,v):return lift(u,v).reshape(9,3,9)[idx]
check('stock axis',stockmap(1,0),10)
check('stock unequal',stockmap(.6,.8),12)
A=stockmap(q,q)
E=check('stock balanced',A,12,True)
W=np.pad(A,((0,0),(0,1),(0,0)))
W[:,:,-1]=0
W[:,3,-1]=.5
F=check('separate fourth direction',W,16,True)
eq(E.diagonal(axis1=1,axis2=2),F.diagonal(axis1=1,axis2=2))
for i,M in enumerate(E):
    assert np.linalg.norm(M@M-M)>.01
    for j,N in enumerate(E):
        if i!=j:assert np.trace(M@N)>0
print('Balanced effects on nine dimensions are nonprojective and have overlapping ranges')
# Equivalent size 9 is possible if the holder-exchange condition is dropped.
# Send every 3 to 1, preserving both input identity and existing definite digits.
assign=lambda s:tuple(1 if i==3 else i for i in s)
assert all(assign(s) in legal[s] for s in S)
assert any(assign(flip(s))!=flip(assign(s)) for s in S)
print('holder-biased regrouping',[sum(assign(s)==t for s in S) for t in T])
print('PASS')
