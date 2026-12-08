"""Phase-anchor normal form for anonymous terminal M9 active sets."""
from itertools import combinations
from pathlib import Path
from functools import lru_cache
import json,sys

D=next(p for p in Path(__file__).resolve().parents if (p/"demos").is_dir())/"demos"/"v16.54-parent-support-connectivity"
sys.path.insert(0,str(D))
from mechanisms import produce
from universe import case, m9
from verifier import verify_record

def rows(path):
    return [tuple(map(frozenset,s)) for s in path]

@lru_cache(None)
def cover(frame):
    alphabet=sorted(set.union(set(),*frame))
    for n in range(1,len(alphabet)+1):
        for c in combinations(alphabet,n):
            if all(t.intersection(c) for t in frame):
                return c
    raise AssertionError("empty row")

def splice(start,end):
    now=list(start)
    for up in (True,False):
        for i,(a,b) in enumerate(zip(start,end)):
            for x in sorted((b-a) if up else (a-b)):
                now[i]=now[i]|{x} if up else now[i]-{x}
                yield tuple(now)
    assert tuple(now)==end

def track_clip(raw,q,pins):
    path=raw[:]; spans=[]
    while (peak:=max(len(cover(s)) for s in path))>q:
        lowered=[]
        for s in path:
            c=cover(s)
            if len(c)==peak:
                x,y=c[:2]
                s=tuple(t|{x} if y in t else t for t in s)
            lowered.append(s)
        update=[lowered[0]]
        remap=[0]
        for v in lowered[1:]:
            update.extend(splice(update[-1],v))
            remap.append(len(update)-1)
        spans.append([peak,len(path),len(update)])
        pins=[remap[p] for p in pins]
        path=update
    return path,pins,spans

def phase_schedule(raw,co,target):
    pins=[0,co]
    start=raw[co];j=co
    for i,want in enumerate(target):
        if start[i]!=want:
            l=next(k for k in range(i+1,len(start)) if start[k]==want)
            n=list(start);n[i],n[l]=n[l],n[i]
            n=tuple(n)
            j+=sum(len(a^b) for a,b in zip(start,n))
            assert raw[j]==n
            pins.append(j)
            start=n
    assert j==len(raw)-1 and start==target
    return pins

def canonical(active,target,h):
    keep=active&target
    return keep|frozenset(sorted(target-keep)[:h-len(keep)])

def active_at(r,t):
    v=r["nested_path"][r["facts"]["parent_boundaries"][t]]
    return [frozenset(x for child in r["nodes"][i] for x in v[child]) for i in r["nodes"][0]]

def prove_instance(c):
    r=produce(c)
    assert r["status"]=="PASS" and not verify_record(c,r)
    _,p,_,ch=c["identity"];q=p["q"];h=p["h"]
    pf=r["facts"]["parent_record"]["facts"]
    raw=rows(pf["preliminary_path"])
    T=tuple(map(frozenset,ch["target"]))
    before=phase_schedule(raw,pf["coexist_end"],T)
    assert all(len(cover(raw[i]))<=q for i in before)
    lowered,after,spans=track_clip(raw,q,before)
    assert lowered==rows(r["path"])
    assert spans==[[s[k] for k in ("peak","before","after")] for s in pf["layers"]]
    assert [lowered[i] for i in after]==[raw[i] for i in before]
    assert lowered[after[1]:]==raw[before[1]:]
    checks=[]
    for a,b,u,v in zip(before,before[1:],after,after[1:]):
        for i,A in enumerate(active_at(r,u)):
            t=lowered[v][i]
            pivot=next(j for j in range(a,b+1) if t<=raw[j][i])
            assert all(A<=raw[j][i] for j in range(a,pivot+1))
            assert all(t<=raw[j][i] for j in range(pivot,b+1))
            assert any(all(A<=lowered[j][i] for j in range(u,k+1)) and
                       all(t<=lowered[j][i] for j in range(k,v+1))
                       for k in range(u,v+1))
            assert active_at(r,v)[i]==canonical(A,t,h)
        checks.append([a,b,u,v])
    return active_at(r,after[-1]),checks,spans

def time_order_control():
    # Same initial and final sets, but the input removes active 3
    # before the target's low labels 1 and 2 are available.
    x=[{3,5},{3,5,8},{5,8},{1,5,8},{1,2,5,8},{1,2,8}]
    a=frozenset({3,5});initial=a
    for old,new in zip(x,x[1:]):
        lost=a-new
        if lost:
            assert len(lost)==1
            a=(a-lost)|{min(old-a)}
    assert a=={1,8}
    assert canonical(initial,x[-1],2)=={1,2}
    assert not any(all(initial<=f for f in x[:i+1]) and all(x[-1]<=f for f in x[i:])
                   for i in range(len(x)))

def run():
    time_order_control()
    report={"archive":[],"paired":{},"adverse_without_anchor":[1,8]}
    for c in m9(None):
        _,p,_,_=c["identity"]
        _,steps,spans=prove_instance(c)
        report["archive"].append([p["h"],p["q"],len(steps),len(spans)])
    def lbl(mask): return [i for i in range(9) if mask>>i&1]
    T=(11,55,25,33,258,192,192,192)
    for shift in (1,4,7):
        end=[];evidence=[]
        for z in (21,5):
            H=(43,55,24,z,40,192,192,192)
            c=case("M9","native",9,[2]*8,3,list(map(lbl,H)),
                   {"shift":shift,"reversal":0,"target":list(map(lbl,T))},h=2,N=4)
            a,steps,spans=prove_instance(c)
            end.append(a)
            evidence.append({"source_mask":z,"phases":steps,"clipping":spans})
        assert end[0]==end[1]
        assert any(e["clipping"] for e in evidence)
        assert (len(evidence[0]["phases"])>1)==(shift!=4)
        report["paired"][shift]=evidence
    return report
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
