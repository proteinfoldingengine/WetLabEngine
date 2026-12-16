"""Exact finite test of leaf ownership against stock reachability. Standard library."""
import runpy
from pathlib import Path
from hashlib import sha1
from itertools import product, combinations
from collections import Counter
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")
f=Path(__file__).resolve().parents[1]/"kl_leaf_access/stock/atomic.py"
r=f.read_bytes()
assert sha1(b'blob '+str(len(r)).encode()+b'\0'+r).hexdigest()=="c10ac57f988a439144e21898bd2b33ece0838a9b"
stock=runpy.run_path(str(f))
p=(-1,0,0,1,2)
def sources(k):
    return [s for s in product(stock["legal"](p), repeat=k)
            if set().union(*s)==set(range(len(p)))]

@cache
def steps(s):
    answers={}
    for i,row in enumerate(s):
        for v in row[1:]:
            try:
                d=stock["atomic"](p,s,i,v)
            except ValueError as e:
                assert str(e) in ("non-leaf","same union")
                continue
            t=tuple(map(tuple,d["after"]))
            assert t not in answers
            answers[t]=d
    return answers

@cache
def reach(s):
    return frozenset([s]).union(*(reach(t) for t in steps(s)))

def run(k):
    charts=sources(k)
    leaves=set(range(1,len(p)))-set(p)
    owners={s:[sum(1<<i for i,row in enumerate(s) if v in row)
               for v in sorted(leaves)] for s in charts}
    subsets=range(1<<k)
    def missing_view(t,kept):
        return tuple(row for i,row in enumerate(t) if not (kept>>i)&1)
    def projections(s,terminal):
        ends=[t for t in reach(s) if not terminal or not steps(t)]
        return [{missing_view(t,j) for t in ends} for j in subsets]
    allproj={s:projections(s,False) for s in charts}
    finalproj={s:projections(s,True) for s in charts}
    hist=Counter()
    cases=possible=0
    for s,t in combinations(charts,2):
        required={m for a,b in zip(owners[s],owners[t]) if not a&b for m in (a,b)}
        minimum=k+1
        for kept in subsets:
            predicted=all(kept&m for m in required)
            assert predicted == (not allproj[s][kept].isdisjoint(allproj[t][kept]))
            assert predicted == (not finalproj[s][kept].isdisjoint(finalproj[t][kept]))
            cases+=1
            possible+=predicted
            if predicted:
                minimum=min(minimum,kept.bit_count())
        assert minimum<=k
        hist[minimum]+=1
    print("rows",k,"ordered charts",len(charts),"pairs",sum(hist.values()),
          "pair/subset tests",cases,"compatible",possible,"blind",cases-possible)
    print("minimum rows with arbitrary retained tags -> pairs",dict(sorted(hist.items())))
    print("all descendants and terminals separately match the leaf test")
if __name__=="__main__":
    for k in (2,3):
        run(k)
    print("PASS")
