"""Pinned M4 clip with the addressed final repair omitted."""
from functools import lru_cache
from itertools import combinations
import json
import m4_unlabeled_topology as m

K=tuple(range(14))
BASE=((8,9),(4,7),(8,6))
SUFFIX=((6,10),(3,4))
# Each priority prefix is followed by all other labels in their stock order.
CONTROLS={
    (): (None,None),
    (1,2,8): (None,1),
    (2,1,8): (None,2),
    (2,8): (2,2),
}

@lru_cache(None)
def hitting(rows):
    for n in range(1,15):
        for c in combinations(K,n):
            if all(not r.isdisjoint(c) for r in rows):
                return c
    raise AssertionError("no cover")

def point_cover(s):
    return hitting(frozenset(s))

def endpoint_union_walk(s,t):
    x=list(s)
    for src,dest,add in ((s,t,True),(t,s,False)):
        for i in range(len(x)):
            for v in sorted(dest[i]-src[i]):
                if add:
                    x[i]=x[i]|{v}
                else:
                    x[i]=x[i]-{v}
                yield tuple(x)
    assert tuple(x)==t

def independently_clip(raw):
    cover=[point_cover(s) for s in raw]
    assert max(map(len,cover))==8 and len(cover[0])==len(cover[-1])==7
    shadow=[]
    for s,c in zip(raw,cover):
        if len(c)==8:
            x,y=c[:2]
            s=tuple(r|{x} if y in r else r for r in s)
            assert len(point_cover(s))==7
        shadow.append(s)
    p=[shadow[0]]
    for a,b in zip(shadow,shadow[1:]):
        p.extend(endpoint_union_walk(a,b))
    assert max(len(point_cover(s)) for s in p)==7
    return p,shadow

def records(priority,z,reverse):
    priority=tuple(priority)+tuple(x for x in K if x not in priority)
    L={k:i for i,k in enumerate(priority)}
    initial=m.preparation(z)
    N=tuple(initial)[::(-1 if reverse else 1)]
    rows=[sorted(map(L.get,initial[n])) for n in N]
    def stock(old,ops,q):
        c=m.case("M4","clone_sequence",14,[1]*len(N),q,old,
                 {"operations":[[L[u],L[v]] for u,v in ops]})
        r=m.produce(c)
        assert r["status"]=="PASS" and not m.verify_record(c,r)
        return r
    seam=stock(rows,BASE,8)["path"][-1]
    P,=(i for i,r in enumerate(seam) if set(r)=={L[5],L[8]})
    Z=N.index("Z")
    def frames(path):
        return [tuple(map(frozenset,s)) for s in path]
    r=stock(seam,SUFFIX,7)
    raw=frames(r["facts"]["preliminary_path"])
    p,shadow=independently_clip(raw)
    assert p==frames(r["path"])
    assert [v["peak"] for v in r["facts"]["layers"]]==[8]
    assert raw==frames(stock(seam,SUFFIX,8)["path"])
    assert p[0]==raw[0] and p[-1]==raw[-1]
    assert all(s[P]=={L[5],L[8]} for s in raw)
    assert all(s[Z]=={L[z],L[9]} for s in raw)
    assert r["facts"]["completed_tau"]==[7,8,7]
    retained=stock(seam,SUFFIX+((8,9),),7)
    assert set(retained["path"][-1][P])=={L[8],L[z]}
    extra={priority[v] for s in p for v in s[P]-raw[0][P]}
    shadow_extra={priority[v] for s in shadow for v in s[P]-raw[0][P]}
    assert extra==shadow_extra
    return raw,P,Z,extra,{"max_peak":8,"raw_frames":len(raw),"clipped_frames":len(p),
       "receiver":N[P],"shadow_payloads":sorted(extra),"retained_without_command":False,
       "retained_with_command":z}

def run():
    out={}
    for priority,want in CONTROLS.items():
        for reverse in (False, True):
            arms=[records(priority,z,reverse) for z in (2,5)]
            a,A,Z,e,_=arms[0]
            b,B,Z2,f,_=arms[1]
            assert A==B and Z==Z2 and len(a)==len(b)
            assert all({i for i,(r,s) in enumerate(zip(x,y)) if r!=s}=={Z} for x,y in zip(a,b))
            assert (e,f)==tuple(set() if y is None else {y} for y in want)
            out[str((priority,reverse))]={str(z):r[-1] for z,r in zip((2,5),arms)}
    return out
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
