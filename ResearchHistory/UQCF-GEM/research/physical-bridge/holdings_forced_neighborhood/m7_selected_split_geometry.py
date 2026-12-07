"""A paired stock M7 split excludes different old geometries at a live returned frame."""
from collections import Counter
from copy import deepcopy
import json
import m4_unlabeled_topology as m

K=21
Q=4
COMMON=[2,20,112,114,93,122]
SOURCE0=4
SOURCE1=1
def labels(mask):
    return [i for i in range(K) if mask>>i&1]

def phase_geometry(frame,names):
    h={i+1:frozenset(row) for i,row in zip(names,frame)}
    h[0]=frozenset(range(K))
    assert len(h)==len(set(h.values()))
    trees=m.infer(h,4)
    return h,trees,sorted({m.canonical(t,h) for t in trees})

def stock(z,names,probe_mutant=False):
    H=[z,*COMMON]
    rows=[labels(H[i]) for i in names]
    c=m.case("M7","split_path",K,list(map(len,rows)),Q,rows,{})
    r=m.produce(c)
    assert r["status"]=="PASS" and not m.verify_record(c,r)
    f=r["facts"]
    assert len(f["left_splits"])>=2
    assert [v["peak"] for v in f["layers"]]==[7,6,5]
    raw=f["left_path"]
    assert raw[:5]==r["path"][:5] and all(t<=Q for t in r["tau"][:5])
    event=[]
    for j in range(2):
        before=raw[2*j]
        freq=Counter(x for s in before for x in s)
        x=min(x for x,n in freq.items() if n>1)
        i=next(i for i,s in enumerate(before) if x in s)
        y=min(set(range(K))-set(freq))
        mid=[s[:] for s in before]
        mid[i]=sorted(set(mid[i])|{y})
        fin=[s[:] for s in mid]
        fin[i]=[z for z in fin[i] if z!=x]
        assert [mid,fin]==raw[2*j+1:2*j+3]
        assert f["left_splits"][j]==dict(choice=[x,i,y],start=2*j,end=2*j+2)
        event.append([x,names[i]+1,y])
    H0,A,initial=phase_geometry(r["path"][0],names)
    HM,M,middle=phase_geometry(r["path"][1],names)
    H1,B,first=phase_geometry(r["path"][2],names)
    _,C,second=phase_geometry(r["path"][4],names)
    _,Z,terminal=phase_geometry(r["path"][-1],names)
    assert B<=M<=A and terminal==initial and Z==A
    assert r["path"][-1]==[sorted(K-1-x for x in s) for s in rows]
    if probe_mutant:
        wrong=deepcopy(r)
        wrong["facts"]["left_splits"][0]["choice"][0]=2
        assert "prescribed splitting trace" in m.verify_record(c,wrong)
    return A,B,C,dict(events=event,initial=initial,middle=middle,
                       first=first,second=second,terminal=terminal,first_trees=sorted(B),
                       first_shape_count=len(first),path_length=len(r["path"]))

def run():
    names=tuple(range(7))
    a,A,C,x=stock(SOURCE0,names,True)
    b,B,D,y=stock(SOURCE1,names)
    assert a==b and len(a)==6 and len(x["initial"])==3
    assert len(A)==len(B)==1 and A!=B and x["first"]!=y["first"]
    assert x["events"]==[[1,2,7],[1,5,8]]
    assert y["events"]==[[0,1,7],[1,2,8]]
    def root_arity(edges):
        return sum(p==0 for _,p in edges)
    assert root_arity(next(iter(A)))==3 and root_arity(next(iter(B)))==4
    assert not C and not D
    # An arbitrary row presentation decides only which holder is first.
    # Exhaust every possible first holder and use one genuine stock replay
    # for each holder not already realized by the nominal run.
    how={}
    for z,summary,prior in [(SOURCE0,x,a),(SOURCE1,y,b)]:
        H=[z,*COMMON]; raw=[labels(v) for v in H]
        counts=Counter(v for row in raw for v in row)
        old=min(v for v,n in counts.items() if n>1)
        fresh=min(set(range(K))-set(counts))
        relays={}
        for i,row in enumerate(raw):
            if old not in row:continue
            plus=[s[:] for s in raw]
            plus[i]=sorted(set(plus[i])|{fresh})
            after=[s[:] for s in plus]
            after[i]=[v for v in after[i] if v!=old]
            assert max(m.tau(state) for state in (raw,plus,after))<=Q
            _,B0,sh=phase_geometry(after,names)
            assert len(B0)==1 and B0<=prior and sh==summary["first"]
            if i+1!=summary["events"][0][1]:
                ns=(i,*[j for j in names if i!=j])
                _,Br,_,alt=stock(z,ns)
                assert alt["events"][0]==[old,i+1,fresh] and Br==B0
            relays[i+1]=sh
        how[z]=relays
    assert [sorted(how[z]) for z in [SOURCE0,SOURCE1]]==[[2,5,7],[1,6]]
    return {"source_singleton_2":x,"source_singleton_0":y,"all_first_holders":how}
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
