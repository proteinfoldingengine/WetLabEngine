"""Exhaust the fixed leaf-ownership sector and check the induced quantum effects."""
from pathlib import Path
from hashlib import sha1
from itertools import product
import runpy
import numpy as np
if not __debug__: raise RuntimeError("Use assertions")
f=Path(__file__).resolve().parents[1]/"kl_leaf_access/stock/atomic.py"
r=f.read_bytes()
assert sha1(b'blob '+str(len(r)).encode()+b'\0'+r).hexdigest()=="c10ac57f988a439144e21898bd2b33ece0838a9b"
a=runpy.run_path(str(f))
p=(-1,0,0,1,2)
rows=a["legal"](p)
def legal_moves(t):
    for i,row in enumerate(t):
        for x in row[1:]:
            try:
                yield a["atomic"](p,t,i,x)
            except ValueError as e:
                assert str(e) in ("same union","non-leaf")
def sector(n):
    charts={}
    active=0
    for t in product(rows,repeat=n):
        if set().union(*map(set,t))!=set(range(5)):continue
        if any(m['leaf'] in (3,4) for m in legal_moves(t)):active+=1
        if (set(t[0])&{3,4},set(t[1])&{3,4})!=({3},{4}):continue
        bits=int(2 not in t[0]),int(1 not in t[1])
        assert bits not in charts
        charts[bits]=t
    return charts,active
charts,active=sector(2)
bits=list(product((0,1),repeat=2))
assert sorted(charts)==bits and active>0
labels={0:2,1:1}
effects=[]
print("bits | rows | cover | available edits (row, vertex, trigger)")
for b in bits:
    t=charts[b]
    moves=list(legal_moves(t))
    assert all(m["leaf"] not in (3,4) for m in moves)
    assert {m['index'] for m in moves}=={i for i,x in enumerate(b) if x==0}
    for m in moves:
        i=m['index']
        assert m['leaf']==labels[i] and m['trigger']==b[1-i]
        assert m['delta_h']==b[1-i]
        end=tuple(map(tuple,m['after']))
        assert end==charts[b[:i]+(1,)+b[i+1:]]
    swap={0:0,1:2,2:1,3:4,4:3}
    assert tuple(tuple(sorted(swap[x] for x in row)) for row in t[::-1])==charts[b[::-1]]
    h=a["h"](p,t)
    effects.append(h-1)
    print(b,t,h,[(m['index'],m['leaf'],int(m['trigger'])) for m in moves])
def same(x,y): assert np.max(np.abs(x-y))<1e-12
X=np.diag([i for i,j in bits])
Y=np.diag([j for i,j in bits])
E=np.diag(effects)
I=np.eye(4)
S=I[[0,2,1,3]]
same(E,X@Y)
same(S@E@S,E)
same(S@X@S,Y)
# Complete the basis columns of the leaf-only rotation within this tree.
# Other (tagged or blank) directions perpendicular to these planes stay fixed.
pairs=[]
for t in product(rows,repeat=2):
    if set().union(*map(set,t))!=set(range(5)):continue
    targets=[(tuple(map(tuple,m["after"])),m["index"],m["leaf"]) for m in legal_moves(t) if m["leaf"] in (3,4)]
    if targets:pairs.append((t,targets))
assert len(pairs)==active
keys=[(charts[b],) for b in bits]+[(t,) for t,L in pairs]+[u for t,L in pairs for u in L]
assert len(keys)==len(set(keys))
U=np.eye(len(keys))
for t,L in pairs:
    x=np.zeros(len(keys)); x[keys.index((t,))]=1
    y=np.zeros(len(keys)); y[[keys.index(u) for u in L]]=1/np.sqrt(len(L))
    U-=np.outer(x-y,x-y)
same(U.T@U,np.eye(len(U)))
same(U[:,:4],np.eye(len(U))[:,:4])
print("Fixed columns in the sector: 4. Nontrivial leaf-only swaps in this same tree:",active)
states=[(I[0]+I[3])/np.sqrt(2),(I[1]+I[2])/np.sqrt(2)]
for j,v in enumerate(states):
    same(S@v,v)
    M=v.reshape(2,2)
    same(M@M.T,np.eye(2)/2)
    same(M.T@M,np.eye(2)/2)
    rho=np.outer(v,v)
    same(np.trace(E@rho),(.5,0)[j])
    same(np.trace(E@np.diag(np.diag(rho))),(.5,0)[j])
    same(np.trace(X@rho),.5)
    same(np.trace(Y@rho),.5)
same(states[0]@states[1],0)
print("Matched single rows I/2. P(h=2) = 1/2 vs 0, unchanged by dephasing.")
# A state invariant under EVERY unitary on the finite valid chart x tag space.
full=[t for t in product(rows,repeat=2) if set().union(*map(set,t))==set(range(5))]
valid=np.eye(len(full))/len(full)
ids=[full.index(charts[b]) for b in bits]
restricted=valid[np.ix_(ids,ids)]
same(np.trace(restricted),4/len(full))
same(restricted/np.trace(restricted),I/4)
same(np.trace(E)/4,.25)
for k in (1,3,9):
    maximally_mixed=np.kron(valid,np.eye(k)/k)
    same(maximally_mixed,np.eye(k*len(full))/(k*len(full)))
print("Full ordered two-row chart space:",len(full),"sector weight 4/"+str(len(full)))
print("Uniform conditional sector: P(h=2)=1/4, P(trigger | legal test, opposite bit 0 or 1)=0 or 1.")
print("PASS")
