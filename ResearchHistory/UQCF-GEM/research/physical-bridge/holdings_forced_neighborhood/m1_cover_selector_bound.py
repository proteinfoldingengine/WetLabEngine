"""Exact rank of snapshot M1 batches; archived relay replay as application."""
from itertools import combinations
import json
from m1_m4_single_record import dbl, go, m, K, cover

def oracle(rows):
    rows=list(rows); labs=sorted(set().union(*rows))
    for n in range(len(labs)+1):
        for c in combinations(labs,n):
            cs=frozenset(c)
            if all(r&cs for r in rows):
                return n
    raise AssertionError("no cover")

def identity(rows,pairs):
    additions=sorted({x for x,y in pairs})
    V=[]
    for j in range(len(additions)+1):
        for T in combinations(additions,j):
            use=set(T)
            bypass=use|{y for x,y in pairs if x in use}
            H=[r for r in rows if not (r&bypass)]
            V.append([T,oracle(H)])
    return min(len(T)+d for T,d in V),V

def run():
    rows=[frozenset(x) for x in [{0},{2},{1,4},{3,4}]]
    ps=[(0,1),(2,3)]
    assert oracle(rows)==3
    assert all(identity(rows,[a])[0]==3 for a in ps)
    assert identity(rows,ps)[0]==2
    # The actual stock double-packet case consumes the same pre-batch anchor rows.
    c=m.case("M1","double_packet",5,[1]*len(rows),3,[sorted(r) for r in rows],[list(a) for a in ps])
    p=m.produce(c)
    assert not m.verify_record(c,p) and p["tau"][-1]==2
    out={}
    for z in (2,5):
      for w in (10,11):
        h=m.preparation(z); N=tuple(h)
        _,T=go(h,N,K,"M4",[(8,9),(9,w)])
        pre=T[-1]; rows=list(pre.values())
        for d in (9,w):
          b=9+w-d; ps=[(8,d),(b,0)]
          q,V=identity(rows,ps)
          assert q==8 and sorted((len(T),j) for T,j in V)==[(0,8),(1,7),(1,7),(2,6)]
          for x,y in ps:
            assert identity(rows,[(x,y)])[0]==8
            rank=oracle(rows)
            assert oracle(r for r in rows if not (r & {x,y}))==rank-1
            # Independent: both labels never occur in any minimum cover.
            assert not any(all(r&(frozenset(S)|{x,y}) for r in rows)
                           for S in combinations(set(K)-{x,y},rank-2))
          r,U,e=dbl(pre,N,K,ps); assert not e and r["tau"]==[8]*4
          assert oracle(U[-1].values())==cover(U[-1].values())==q
          out[str((z,w,d))]=V
    return dict(relay=out,joint_only_rank_drop=[3,2])
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
