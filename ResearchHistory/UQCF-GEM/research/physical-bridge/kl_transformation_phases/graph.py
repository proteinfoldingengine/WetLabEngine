"""Exact chart incidence, diamonds and phase freedom, using the prior pinned loader."""
from pathlib import Path
from hashlib import sha1
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
import runpy

if not __debug__:
    raise RuntimeError("Use assertions")
path=Path(__file__).resolve().parents[1]/"kl_record_identity/access.py"
b=path.read_bytes()
assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=="40b2fcbc67248166d86f2e3580f3a76e6cd5a8b2"
a=runpy.run_path(str(path))

def coord(s):
    chain=[(2,0),(2,1),(2,2),(1,2),(0,2)]
    return tuple(chain.index(tuple(int(v in r)+int(w in r) for r in s))-2
                 for v,w in ((1,3),(2,4)))
chart={coord(s):s for s in a['sources'](2)}
nodes=sorted(chart)
assert nodes==list(product(range(-2,3),repeat=2))
out={s:sorted(map(coord,a['steps'](chart[s]))) for s in nodes}
edges=[(s,t) for s in nodes for t in out[s]]
def branch(s,t):
    j,=[j for j in range(2) if s[j]!=t[j]]
    assert abs(t[j])==abs(s[j])+1 and abs(t[j]-s[j])==1
    return j
assert len(edges)==40
for s,t in edges:
    j=branch(s,t)
    assert a['steps'](chart[s])[chart[t]]['leaf'] in [(1,3),(2,4)][j]
def act(s,g):
    x,y=s
    if g&1: x,y=-x,-y
    return (y,x) if g&2 else (x,y)
def orbit(*args):
    return min(tuple(act(s,g) for s in args) for g in range(4))
def param(s,t):
    # Assign two independent phases to the second global-leaf removal
    # when the other branch has not cleared its extra internal vertex.
    j=branch(s,t)
    if s[j]==0 and abs(s[1-j])==1:
        return 0 if t[0]*t[1]>0 else 1
    return 2

def diamonds():
    for s in nodes:
        for t in nodes:
            mids=sorted(set(out[s]).intersection(u for u in nodes if t in out[u]))
            if len(mids)>1:
                assert len(mids)==2
                mids.sort(key=lambda u: branch(s,u))
                x,y=mids
                assert branch(s,x)==0 and branch(s,y)==1
                yield s,x,y,t
faces=list(diamonds())
def matrix(keys):
    cols=sorted(set(keys(*e) for e in edges))
    rows=[]
    for s,x,y,t in faces:
        row=Counter([keys(s,x),keys(x,t)])
        row.subtract([keys(s,y),keys(y,t)])
        rows.append([row[c] for c in cols])
    return rows
def rank(rows):
    basis={}
    for r in rows:
        r=list(map(Fraction,r))
        for j in range(len(r)):
            c=r[j]
            if not c: continue
            if j not in basis:
                basis[j]=[z/c for z in r]
                break
            r=[z-c*w for z,w in zip(r,basis[j])]
    return len(basis)

if __name__=="__main__":
    assert len(faces)==16
    assert all((act(s,g),act(t,g)) in edges and
               param(s,t)==param(act(s,g),act(t,g)) for s,t in edges for g in range(4))
    print("charts",len(nodes),"arrows",len(edges),"diamonds",len(faces))
    print("vertex orbits",len({orbit(s) for s in nodes}),"edge orbits",len({orbit(*e) for e in edges}))
    U=matrix(lambda s,t:(s,t))
    M=matrix(orbit)
    P=matrix(param)
    assert rank(U)==16 and rank(M)==rank([r[:2] for r in P])==2
    print("exact ranks on edges, symmetric edges, two parameters",rank(U),rank(M),rank(P))
    print("source | endpoint | exponents of same, split | orders exchanged by symmetry")
    for (s,x,y,t),r,q in zip(faces,M,P):
        fixed=any((act(s,g),act(x,g),act(t,g))==(s,y,t) for g in range(4))
        assert fixed==(not any(r))==(not any(q[:2]))==(abs(s[0])==abs(s[1]))
        print(s,t,tuple(q[:2]),fixed)
    assert sum(not any(r) for r in M)==8
    # A diagonal vertex rephasing adds zero circulation everywhere.
    for v in nodes:
        assert all(sum(c*(int(t==v)-int(s==v)) for c,(s,t) in zip(r,sorted(edges)))==0 for r in U)
    # One-step overlaps including stays, and terminal receipt lower bound.
    col={s:set(out[s]+[s]) for s in nodes}
    shared=Counter(len(col[s]&col[t]) for s,t in combinations(nodes,2))
    assert max(shared)==1
    assert all(sum(z in col[s] for s in nodes)==3 for z in nodes if not out[z])
    print("common one-step outputs including stays -> pairs",dict(sorted(shared.items())))
    print("PASS")
