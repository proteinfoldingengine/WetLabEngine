"""Independent child-block, direct-edit, and two-layer distance proofs."""
import argparse
import gzip
import hashlib
import json
import sys
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/"holdings_only_causal_pair"
sys.path.insert(0,str(PARENT))
from audit import blocks,changed,direct_events,rank,signature


def frozen(rows):
    return tuple(sorted((v,tuple(sorted(xs))) for v,xs in rows.items()))


@cache
def decoded(raw):
    return blocks({v:set(xs) for v,xs in raw},4)


def check_paths(d):
    parent=PARENT/"results/cover.json"
    assert hashlib.sha256(parent.read_bytes()).hexdigest()=="00de5c8ff1fd394f4c3cf9d6596c4ef3b53302669193885b5cdc2d5e15013643"
    start={v:set(xs) for v,xs in json.loads(parent.read_bytes())["rows"].items()}
    raw=[{v:set(xs) for v,xs in zip(d["names"],s["rows"],strict=True)} for s in d["states"]]
    assert raw[0]==start and len(set(map(frozen,raw)))==len(raw)
    lookup={frozen(r):i for i,r in enumerate(raw)}
    table={signature(t):i for i,t in enumerate(d["trees"])}
    assert len(table)==len(d["trees"])
    sets=[]
    for obj,r in zip(d["states"],raw):
        ids={table[t] for t in decoded(frozen(r))}
        assert sorted(ids)==obj["trees"]
        sets.append(ids)
    assert set.union(*sets)==set(table.values())
    root,=sets[0]
    t0=d["trees"][root]
    initial=direct_events(start,t0)
    assert len(initial)==len(d["records"]) and initial=={tuple(r["first"]) for r in d["records"]}
    active={0}
    for r in d["records"]:
        e=tuple(r["first"]); a=changed(start,e);ai=r["A"];active.add(ai)
        assert raw[ai]==a and root in sets[ai] and r["reverse_universal"]==(sets[ai]=={root})
        moves=set.union(*(direct_events(a,d["trees"][i]) for i in sets[ai]))
        want={k for k in moves-initial-direct_events(a,t0) if k[0]!=e[0]}
        assert want=={tuple(t["second"]) for t in r["trials"]} and len(want)==len(r["trials"])
        for t in r["trials"]:
            f=tuple(t["second"]);bi=t["B"];di=t["D"];active.update([bi,di])
            assert raw[bi]==changed(a,f) and raw[di]==changed(start,f)
            path=[sets[0],sets[ai],sets[bi],sets[di]]
            shared=[sorted(x&y) for x,y in zip(path,path[1:])]
            assert t["shared"]==shared and t["possible"]==all(shared)
            assert t["forward_universal"]==[x<=y for x,y in zip(path,path[1:])]
            assert t["reverse_universal"]==[y<=x for x,y in zip(path,path[1:])]
            forced={}
            if t["possible"]:
                assert root not in sets[di] and not set.intersection(*path)
                for v,p in t0.items():
                    if v in [e[0],f[0]]:
                        continue
                    parents={d["trees"][i][v] for i in sets[di]}
                    if p not in parents:
                        forced[v]=sorted(parents)
            assert t["forced_untouched_parents"]==forced
    cols=[v for v,p in t0.items() if p=="C0"]
    s=start;walk=[0];covers=[rank([s[v] for v in cols])]
    for v,g in [("C2",False),("C1",False),("C1",True),("C2",True)]:
        event=(v,"x",g)
        assert event in direct_events(s,t0)
        s=changed(s,event);i=lookup[frozen(s)]
        assert sets[i]=={root}
        walk.append(i);covers.append(rank([s[v] for v in cols]))
    assert s==start and d["reversal"]==dict(frames=walk,root_cover=covers)
    assert active|set(walk)==set(range(len(sets)))
    return start,t0,raw,sets


def adjacent(a,b,k):
    changed_sites=[v for v in a if a[v]!=b[v]]
    if len(changed_sites)==1:
        return True
    if not 2<=len(changed_sites)<=k:
        return False
    old=[a[v] for v in changed_sites]
    for shift in permutations(range(1,len(old))):
        cycle=(0,)+shift
        if all(b[changed_sites[i]]==old[j] for i,j in zip(cycle,cycle[1:]+(0,))):
            return True
    return False


def layer(trees,ids,k,start):
    # Count minimum-length walks by exact-length frontiers, one holdings layer at a time.
    now={start:1};known={}
    depth=0
    while now:
        known.update({i:(depth,n) for i,n in now.items()})
        later=Counter()
        for i,n in now.items():
            for j in ids-known.keys():
                if adjacent(trees[i],trees[j],k):
                    later[j]+=n
        now=later;depth+=1
    return known


def verify_topology(d,top,raw,sets):
    expected=[(r,t) for r in d["records"] for t in r["trials"] if t["possible"]]
    assert len(top)==len(expected)
    trees=d["trees"];tid={signature(t):i for i,t in enumerate(trees)}
    for row,(r,t) in zip(top,expected):
        fr=[0,r["A"],t["B"],t["D"]]
        assert row["frames"]==fr and row["first"]==r["first"] and row["second"]==t["second"]
        root,=sets[0]
        for k,records in enumerate(row["regimes"],1):
            assert [item["tree"] for item in records]==sorted(sets[fr[3]])
            to_mid=layer(trees,sets[fr[1]],k,root)
            for item in records:
                end=item["tree"]
                to_end=layer(trees,sets[fr[2]],k,end) if end in sets[fr[2]] else {}
                costs=Counter()
                for mid in to_mid.keys()&to_end.keys():
                    left,n=to_mid[mid];right,m=to_end[mid]
                    costs[left+right]+=n*m
                shortest=min(costs,default=None)
                assert item["moves"]==shortest and item["count"]==costs[shortest]
                w=item["witness"]
                if shortest is None:
                    assert not w
                    continue
                assert w[0]==[0,root] and w[-1]==[3,end] and len(w)==shortest+4
                for (i,a),(j,b) in zip(w,w[1:]):
                    assert a in sets[fr[i]] and b in sets[fr[j]]
                    assert ((j==i+1 and a==b) or (j==i and i in (1,2) and adjacent(trees[a],trees[b],k)))
            if k>1:
                sample=records[0]["witness"];images=set()
                for shift in range(4):
                    def rename(v):
                        if v.startswith("L2."):
                            return "L2."+str((int(v[3:])+shift)%4)
                        if v.startswith("p2."):
                            return "p2."+str((int(v[3:])+shift)%4)
                        return v
                    image=[]
                    for level,a in sample:
                        s=raw[fr[level]]
                        assert {rename(v):{rename(x) for x in xs} for v,xs in s.items()}==s
                        b=tid[signature({rename(v):rename(p) for v,p in trees[a].items()})]
                        assert b in sets[fr[level]]
                        image.append((level,b))
                    images.add(image[-1][1])
                assert images==sets[fr[-1]]


def check_neighbors(cases,start,t0):
    labels=start["C0"]
    bits={(v,x,x not in start[v]) for v in t0 for x in labels if start[v]^{x}}
    assert len(cases)==len(bits) and {tuple(c["bit"]) for c in cases}==bits
    first=direct_events(start,t0)
    initial={e:decoded(frozen(changed(start,e))) for e in first}
    def flip(x):
        return {"L0.1":"L0.2","L0.2":"L0.1","p0.1":"p0.2","p0.2":"p0.1"}.get(x,x)
    def rename(e):
        return flip(e[0]),flip(e[1]),e[2]
    successes=set()
    for c in cases:
        f=tuple(c["bit"]);d=changed(start,f);cd=decoded(frozen(d))
        assert len(cd)==len(c["trees"]) and cd=={signature(t) for t in c["trees"]}
        status="empty" if not cd else "direct" if signature(t0) in cd else "indirect"
        assert c["category"]==status
        words={tuple(w["first"]):w for w in c["words"]}
        assert len(words)==len(c["words"])
        if status!="indirect":
            assert not words and not c["forced"]
            continue
        forced={v:sorted({dict(t)[v] for t in cd}) for v,p in t0.items() if all(dict(t)[v]!=p for t in cd)}
        assert c["forced"]==forced
        accepted=set()
        for e in first:
            if e[:2]==f[:2]:
                continue
            a=changed(start,e);b=changed(a,f)
            if any(not v for v in b.values()):
                continue
            cb=decoded(frozen(b))
            left=initial[e]&cb;right=cb&cd
            if left and right:
                accepted.add(e);w=words[e]
                assert left=={tuple(map(tuple,t)) for t in w["left"]} and right=={tuple(map(tuple,t)) for t in w["right"]}
                successes.add((e,f))
        assert accepted==words.keys()
    assert successes=={(rename(e),rename(f)) for e,f in successes}


def main(folder):
    d=json.loads(gzip.decompress((folder/"paths.json.gz").read_bytes()))
    start,t0,raw,sets=check_paths(d)
    top=json.loads((folder/"topology.json").read_text())
    verify_topology(d,top,raw,sets)
    ns=json.loads((folder/"neighbors.json").read_text());check_neighbors(ns,start,t0)
    readout=json.loads((folder/"readout.json").read_text())
    def independent_cover(i,t):
        children=[raw[i][v] for v,p in d["trees"][t].items() if p=="C0"]
        k=rank(children)
        # Choose one witness per child, then remove repeated choices.
        from itertools import product
        minima={frozenset(picks) for picks in product(*children) if len(set(picks))==k}
        return dict(rank=k,minimum_covers=sorted(sorted(a) for a in minima))
    assert readout["initial"]==independent_cover(0,0)
    final_ids=sorted({r["frames"][-1] for r in top})
    assert readout["endpoints"]==[dict(state=i,readings=[
        dict(tree=t,**independent_cover(i,t)) for t in sorted(sets[i])]) for i in final_ids]
    line=top[0];w=line["regimes"][1][0]["witness"]
    full=[(line["frames"][stage],t) for stage,t in w+w[-2::-1]]
    assert readout["roundtrip"]==[dict(state=i,tree=t,**independent_cover(i,t)) for i,t in full]
    for (i,t),(j,u) in zip(full,full[1:]):
        if i==j:
            assert adjacent(d["trees"][t],d["trees"][u],2)
        else:
            assert t==u and t in sets[i]&sets[j]
            assert sum(len(raw[i][v]^raw[j][v]) for v in start)==1
    trials=[t for r in d["records"] for t in r["trials"]];good=[t for t in trials if t["possible"]]
    numerous=Counter((len(sets[r["A"]]),r["first"][2]) for r in d["records"] if len(sets[r["A"]])>1)
    sums=dict(first=len(d["records"]),reverse_universal=sum(len(sets[r["A"]])==1 for r in d["records"]),
              strict_expansion_by_size_sign=sorted([n,g,v] for (n,g),v in numerous.items()),trials=len(trials),
              successful=len(good),final_states=len({t["D"] for t in good}),
              unique_tree_paths=sum(len(sets[t["D"]])==1 for t in good),
              unique_final_states=len({t["D"] for t in good if len(sets[t["D"]])==1}),
              forced_untouched=sum(bool(t["forced_untouched_parents"]) for t in good),
              failures_empty=sum(not sets[t["D"]] for t in trials),
              failures_disjoint=sum(not t["possible"] and bool(sets[t["D"]]) for t in trials))
    assert sums==json.loads((folder/"summary.json").read_text())
    # Alter a concrete schedule multiplicity and one stored completion list.
    obj=top[0]["regimes"][1][0];obj["count"]+=1
    try: verify_topology(d,top,raw,sets)
    except AssertionError: pass
    else: raise RuntimeError("False path count accepted")
    d["states"][0]["trees"]=[]
    try: check_paths(d)
    except AssertionError: pass
    else: raise RuntimeError("Missing initial realization accepted")
    print("Verified all completion sets, 354 selected trials, full one-bit census, explicit topology paths and renamed witnesses. Both corruptions rejected.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
