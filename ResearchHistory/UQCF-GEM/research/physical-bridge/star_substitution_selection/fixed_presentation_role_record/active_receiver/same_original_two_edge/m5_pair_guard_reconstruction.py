"""Reconstruct pair-compatible tables and check the exact-guard theorem."""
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


def four_holes(rows,n):
    rs={frozenset(r) for r in rows}
    return [s for s in combinations(range(n),4) if not any(frozenset(t) in rs for t in combinations(s,3))]

def compare(g,baseline,all_tables):
    n=sum(map(len,g));typ={x:i for i,b in enumerate(g) for x in b}
    histogram=Counter();bounds=[]
    for other in all_tables:
        holes=four_holes(other,n);histogram[len(holes)]+=1
        removed=baseline-other;added=other-baseline
        assert counts(other)==counts(baseline)
        counts_d=Counter()
        counts_f=Counter()
        for e in removed:
            z=Counter(typ[v] for v in e)
            assert len(z)==2
            double=next(i for i in z if z[i]==2)
            assert z[(double+1)%3]==1
            counts_d[double]+=1
        for e in added:
            z=Counter(typ[v] for v in e)
            assert len(z)==2
            double=next(i for i in z if z[i]==2)
            assert z[(double-1)%3]==1
            counts_f[double]+=1
        assert counts_d==counts_f
        d=counts_d[0]
        assert counts_d[1]==counts_d[2]==d
        bound=d*(max(map(len,g))-min(map(len,g)))
        assert len(holes)>=bound
        if removed:bounds.append([len(holes),bound])
    return dict(total=len(all_tables),hole_hist=dict(histogram),min_actual_and_bound=min(bounds) if bounds else None)

p=json.loads((archive/"protocol.json").read_text())
target={(4,2,1),(2,1,4),(1,4,2)}
stop=[]
for c in m5(p):
    family,par,before,choice=c["identity"]
    if par["kind"]!="balance" or par["form"]!="cyclic" or tuple(par["sizes"]) not in target or par["d"]!=0:continue
    r=produce(c)
    assert not verify_record(c,r)
    g=[set(t) for t in groups(par["sizes"])]
    for move in r["facts"]["balancing"]:
        g[move["source"]].remove(move["label"])
        g[move["destination"]].add(move["label"])
    at=r["facts"]["balancing"][-1]["end"]
    core={tuple(row) for row in r["path"][at] if len(row)==3}
    assert core==bucket_core(g) and sorted(map(len,g))==[2,2,3]
    w=counts(core)
    other=exact_inverse(7,w)
    valid=[q for q in other if not four_holes(q,7)]
    assert valid==[core] and len(other)>1
    stop.append(dict(sizes=par["sizes"],frame=at,**compare(g,core,other)))
assert len(stop)==3

g=groups((2,2,2))
base=bucket_core(g)
rev=bucket_core((g[0],g[2],g[1]))
assert base!=rev and counts(base)==counts(rev)
other=exact_inverse(6,counts(base))
fitted=[q for q in other if not four_holes(q,6)]
assert base in fitted and rev in fitted
control=compare(g,base,other)
control["guard_compatible"]=len(fitted)
print(json.dumps(dict(stock_stop=stop,equal_size_control=control),indent=2,sort_keys=True))
