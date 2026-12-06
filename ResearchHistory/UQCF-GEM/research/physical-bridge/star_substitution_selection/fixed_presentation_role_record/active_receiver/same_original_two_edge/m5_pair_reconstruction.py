"""Check the singleton uniqueness certificate and exact pair-count trade."""
from collections import Counter
from hashlib import sha1
from itertools import combinations
from pathlib import Path
import json
import sys
archive=Path(sys.argv[1])
for f,d in (
 ("model.py","a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"),
 ("mechanisms.py","ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
 ("verifier.py","e19999dfd46cd134d8191a59da7b8bf2cdb74b43"),
 ("universe.py","517ab8e20bc364c106e9a9b3ffaac23dc3a3b258"),
 ("protocol.json","bfdddee9ae99cbb32257f786f9913d2a65b306e6"),
):
    b=(archive/f).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==d
sys.path.insert(0,str(archive))
from universe import m5
from mechanisms import produce
from verifier import verify_record

def counts(rows):
    return Counter(pair for t in rows for pair in combinations(sorted(t),2))
def supports(N):
    return list(combinations(range(N),3))
def bucket_core(g):
    d={x:i for i,G in enumerate(g) for x in G}
    relation={(0,1),(1,2),(2,0)}
    out=set()
    for t in supports(len(d)):
        hit=Counter(d[x] for x in t)
        if len(hit)==1 or len(hit)==2 and (next(i for i in hit if hit[i]==2),next(i for i in hit if hit[i]==1)) in relation:
            out.add(t)
    return out
def groups(w):
    p=0;g=[]
    for n in w:g.append(list(range(p,p+n)));p+=n
    return g

# The generic pair-only search neither knows a partition nor restricts candidates to cyclic cores.
def exact_inverse(n,w):
    ts=[t for t in supports(n) if all(w[p]>0 for p in combinations(t,2))]
    ps=list(combinations(range(n),2))
    index={p:i for i,p in enumerate(ps)}
    links=[tuple(index[p] for p in combinations(t,2)) for t in ts]
    left=[0]*len(ps)
    for ls in links:
        for i in ls:left[i]+=1
    need=[w[p] for p in ps]
    found=[]
    def visit(i,path):
        if len(found)>1:return
        if i==len(ts):
            assert not any(need)
            found.append(set(path))
            return
        for j in links[i]:left[j]-=1
        for use in (0,1):
            for j in links[i]:need[j]-=use
            if all(0<=need[j]<=left[j] for j in links[i]):
                visit(i+1,path+[ts[i]] if use else path)
            for j in links[i]:need[j]+=use
        for j in links[i]:left[j]+=1
    assert all(x<=y for x,y in zip(need,left))
    visit(0,[])
    return found

def degree_orientation(n,w):
    dvals=Counter()
    for (u,v),m in w.items():
        dvals[u]+=m;dvals[v]+=m
    buckets={}
    for i in range(n):buckets.setdefault(dvals[i],[]).append(i)
    alone,other,third=sorted(buckets.values())
    assert len(buckets)==3
    orientations=[(alone,other,third),(alone,third,other)]
    return [g for g in orientations if counts(bucket_core(g))==w]

def hitting(rows,n):
    rs=[set(r) for r in rows]
    return next(j for j in range(n+1) for h in combinations(range(n),j) if all(set(h)&r for r in rs))

# Replay exact stock calls; compare the six full width-three frames to the independent inverse.
target={(4,2,1),(2,1,4),(1,4,2)}
p=json.loads((archive/"protocol.json").read_text())
positive=[]
for c in m5(p):
    family,par,before,choice=c["identity"]
    if par["kind"]!="balance" or par["form"]!="cyclic" or tuple(par["sizes"]) not in target or par["d"]!=0:continue
    r=produce(c)
    assert not verify_record(c,r)
    for at in (0,r["facts"]["balancing"][0]["end"]):
        core={tuple(row) for row in r["path"][at] if len(row)==3}
        w=counts(core)
        assert exact_inverse(7,w)==[core]
        g=degree_orientation(7,w)
        assert len(g)==1 and sorted(map(len,g[0]))==([1,2,4] if at==0 else [1,3,3])
        positive.append(dict(sizes=par["sizes"],frame=at,deg=sorted(sum(v for pair,v in w.items() if x in pair)//2 for x in range(7)),oriented_groups=g[0]))
assert len(positive)==6

# Check all possible types in a representative singleton family with both large groups.
g=groups((4,4,1)); n=9
mat={(0,0):3,(1,1):1,(0,1):-1,(0,2):-3,(1,2):0}
gmap={x:i for i,q in enumerate(g) for x in q}
actual=bucket_core(g)
scores={t:sum(mat[tuple(sorted((gmap[x],gmap[y])))] for x,y in combinations(t,2)) for t in supports(n)}
assert all(scores.values()) and {t for t,v in scores.items() if v>0}==actual

negative=[]
for sizes in ((2,2,2),(4,2,2),(5,3,2),(4,4,2)):
    g=groups(sizes);n=sum(sizes)
    parent=bucket_core(g)
    a,b,c=(z[:2] for z in g)
    directed=[(a,b),(b,c),(c,a)]
    minus={tuple(sorted((*pair,z))) for pair,nxt in directed for z in nxt}
    plus={tuple(sorted((z,*nxt))) for pair,nxt in directed for z in pair}
    assert len(minus)==len(plus)==6 and minus<=parent and not (plus&parent)
    moved=(parent-minus)|plus
    assert counts(parent)==counts(moved) and len(parent)==len(moved)
    old,new=hitting(parent,n),hitting(moved,n)
    assert (old,new)==(n-3,n-(3 if max(sizes)==2 else 4))
    witness=next((s for s in combinations(range(n),4) if not any(set(t)<=set(s) for t in moved)),None)
    assert (witness is None)==(max(sizes)==2)
    negative.append(dict(sizes=sizes,old_rank=old,new_rank=new,independent_four=witness,
      removed=sorted(minus),added=sorted(plus)))
print(json.dumps(dict(positive=positive,negative=negative,generic_inverse_only_uses_pair_counts=True),indent=2,sort_keys=True))
