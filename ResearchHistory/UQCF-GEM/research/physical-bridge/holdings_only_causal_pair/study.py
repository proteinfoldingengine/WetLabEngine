"""Decode parent relations from holdings and evaluate signed causal responses."""
import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
import counts

HERE=Path(__file__).resolve().parent
ATOMIC=HERE.parent/"one_loss_remote_receiver_geometry"/"atomic"
sys.path.insert(0,str(ATOMIC))
import engine
import verify as atomic_verifier


def fixture(depth):
    groups=[[f"p{i}.{j}" for j in range(4 if i==depth else 3)] for i in range(depth+1)]
    rows={f"L{i}.{j}":frozenset([x]) for i,group in enumerate(groups) for j,x in enumerate(group)}
    for i in range(depth+1):
        rows[f"C{i}"]=frozenset(["x",*(x for block in groups[i:] for x in block)])
    return rows


def completions(rows,cap=4):
    universe=frozenset.union(*rows.values())
    root,=(v for v,row in rows.items() if row==universe)
    possible={p for p in rows if sum(w!=p and row<=rows[p] for w,row in rows.items())>=2}
    initial={v:{p for p in possible if p!=v and row<=rows[p]} for v,row in rows.items() if v!=root}
    full=(len(rows)-1==cap*len(possible))
    results=[]
    def solve(dom):
        while True:
            if any(not group for group in dom.values()):
                return
            old=sum(map(len,dom.values()))
            for p in possible:
                fixed=[v for v,group in dom.items() if group=={p}]
                free=[v for v,group in dom.items() if len(group)>1 and p in group]
                low=cap if full else (2 if fixed or p==root else 0)
                if len(fixed)>cap or len(fixed)+len(free)<low:
                    return
                if len(fixed)==cap or (not fixed and len(free)<2):
                    for v in free:
                        dom[v].remove(p)
                elif low and len(fixed)+len(free)==low:
                    for v in free:
                        dom[v]={p}
            if any(not g for g in dom.values()):
                return
            if old==sum(map(len,dom.values())):
                break
        choices=[(len(g),v) for v,g in dom.items() if len(g)>1]
        if choices:
            _,v=min(choices)
            for p in sorted(dom[v]):
                nxt={w:g.copy() for w,g in dom.items()}
                nxt[v]={p}
                solve(nxt)
            return
        tree={v:next(iter(g)) for v,g in dom.items()}
        degree=Counter(tree.values())
        if not all(2<=c<=cap for c in degree.values()):
            return
        for v in tree:
            visited=set()
            while v in tree:
                if v in visited:
                    return
                visited.add(v);v=tree[v]
            if v!=root:
                return
        results.append(tree)
        if len(results)>100000:
            raise RuntimeError("Unresolved completion budget")
    solve(initial)
    return sorted(results,key=lambda t:sorted(t.items()))


def events(rows,tree):
    moves=set()
    for v,p in tree.items():
        moves.update((v,label,True) for label in rows[p]-rows[v])
        if len(rows[v])>1:
            below=set().union(*(rows[c] for c,u in tree.items() if u==v))
            moves.update((v,label,False) for label in rows[v]-below)
    return moves


def advance(rows,e):
    v,label,gain=e
    assert (label in rows[v])!=gain
    new=rows.copy()
    new[v]=rows[v]^frozenset([label])
    return new


def receipt(rows,tree,e):
    v,label,gain=e
    assert not gain
    names=sorted(rows,key=lambda s:(s in tree,s))
    palette=sorted(set.union(*(set(r) for r in rows.values())))
    p=[names.index(tree[w]) if w in tree else -1 for w in names]
    cols=[[i for i,w in enumerate(names) if x in rows[w]] for x in palette]
    d=engine.atomic(p,cols,palette.index(label),names.index(v))
    dh,trigger=atomic_verifier.verify_atomic(d)
    actual=advance(rows,e)
    assert d["after"]==[[i for i,w in enumerate(names) if x in actual[w]] for x in palette]
    return dict(site=v,label=label,parent=tree[v],local=[d["tau_before"],d["tau_after"]],
                global_cover=[d["h_before"],d["h_after"]],trigger=trigger,delta=dh)


def path(depth):
    rows=fixture(depth)
    trace=[]
    while True:
        tree,=completions(rows)
        losses=sorted(e for e in events(rows,tree) if not e[2])
        trace.append(dict(tree=tree,losses=losses))
        if not losses:
            return trace
        e,=losses
        trace[-1]["receipt"]=receipt(rows,tree,e)
        rows=advance(rows,e)


def event_lists(rows):
    tree,=completions(rows)
    first=events(rows,tree)
    records=[]
    for e in sorted(first):
        after=advance(rows,e)
        trees=completions(after)
        assert tree in trees
        sets=[events(after,t) for t in trees]
        def new(pool):
            return sorted(q for q in pool-first if q[0]!=e[0])
        records.append(dict(first=e,trees=trees,
                            carried=new(events(after,tree)),
                            exists=new(set.union(*sets)),every=new(set.intersection(*sets))))
    return records


def witnesses():
    rows=counts.original()
    data=json.loads(counts.FORK.read_bytes())
    names=data["names"]
    tree={names[i]:names[j] for i,j in enumerate(data["parents"]) if j>=0}
    swap=lambda n:{"H":"U","U":"H"}.get(n,n)
    reverse={swap(s):swap(p) for s,p in tree.items()}
    neither=dict(tree)
    only6,=(v for v in rows if rows[v]=={6})
    neither[only6]="H"
    out={}
    for arm,t in [("forward",tree),("reverse",reverse),("neither",neither)]:
        assert all(rows[v]<=rows[p] for v,p in t.items()) and all(2<=n<=4 for n in Counter(t.values()).values())
        before=events(rows,t)
        truths=[]
        for low,up in [("U","H"),("H","U")]:
            e=(low,6,False); q=(up,6,False)
            truth=e in before and q not in before and q in events(advance(rows,e),t)
            truths.append(truth)
            if truth:
                receipt(rows,t,e)
                receipt(advance(rows,e),t,q)
        out[arm]=dict(tree=t,orientations=truths)
    return out


def main(folder):
    assert hashlib.sha256(counts.FORK.read_bytes()).hexdigest()=="8136d5a7bc0ccfa463f0eb87b0d8f4b50823b321ab32549986753479eba7eb51"
    original=dict(counts=counts.main(),witnesses=witnesses())
    runs=[dict(depth=d,trace=path(d)) for d in range(2,9)]
    rows=fixture(2)
    records=event_lists(rows)
    controls=[]
    for t in completions(rows,5):
        losses=sorted(e for e in events(rows,t) if not e[2])
        controls.append(dict(tree=t,losses=losses))
    folder.mkdir(parents=True,exist_ok=True)
    for name,value in [("original",original),("depth",runs),("moves",records),("cap_five",controls)]:
        (folder/(name+".json")).write_text(json.dumps(value,sort_keys=True,separators=(",",":"))+"\n")
    for mode in ("carried","exists","every"):
        print(mode,sorted(Counter(len(r[mode]) for r in records).items()),
              [(r["first"],r[mode]) for r in records if len(r[mode])==1],flush=True)
    print("Depth-two cap-five trees",len(controls),"different loss sets",len({tuple(x["losses"]) for x in controls}))
    print("Intermediate tree counts",Counter(len(r["trees"]) for r in records))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
