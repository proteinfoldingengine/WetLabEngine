"""Verify the original certificate, replay the worker, and compare physical trajectories."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import gzip
import hashlib
import json
import sys

ARCHIVE = Path(__file__).resolve().parents[3] / "demos" / "v16.43-star-fiber-classification"
sys.path.insert(0, str(ARCHIVE))
import producer
import verifier

LEAVES = "SJKD"
ORDERS = tuple(product(permutations(range(4)), permutations(range(3))))
STOP = None


def row_masks(columns):
    return tuple(sum(1 << j for j, col in enumerate(columns) if col & (1 << (v+1)))
                 for v in range(4))


def cover(rows):
    return min(mask.bit_count() for mask in range(1,8) if all(mask & row for row in rows))


def edit(left, right):
    [(i, delta)] = [(i, a ^ b) for i,(a,b) in enumerate(zip(left,right)) if a!=b]
    assert delta.bit_count()==1
    return i, delta.bit_length()-1, 1 if right[i] & delta else -1


def archive():
    data=(ARCHIVE / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    digest=hashlib.sha256(data).hexdigest()
    assert digest=="f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25"
    doc=json.loads(gzip.decompress(data))
    [entry]=[e for e in doc["entries"] if (e["m"],e["k"])==(4,3)]
    audited=verifier.verify({"schema":1,"domain":[[4,3]],"entries":[entry]},domain=((4,3),))
    assert audited["status"]=="VERIFIED" and not audited["construction_failures"] and not audited["classification_failures"]
    graph=entry["graph"]
    states=graph["states"]
    rows=[row_masks(s) for s in states]
    assert len(set(rows))==len(states)==2401
    routes={}
    for record in entry["normalizations"]:
        idx=record["state"]
        path=[rows[i] for i in record["path"]]
        q=cover(rows[idx])
        assert record["q"]==q and all(cover(frame)==q for frame in path)
        regenerated=producer.normalize(states[idx],4,3,q)
        assert regenerated==[states[i] for i in record["path"]]
        routes[rows[idx]]=(idx,record["path"],path)
    return routes


def label_map(labels):
    return [sum(1<<labels[j] for j in range(3) if mask & (1<<j)) for mask in range(8)]


def physical(frame,sites,lookup):
    rows=[0]*4
    for v,s in enumerate(sites):
        rows[s]=lookup[frame[v]]
    return tuple(rows)


def get_route(routes,start,sites,labels):
    lookup=label_map(labels)
    ordered=tuple(lookup.index(start[s]) for s in sites)
    idx,ids,path=routes[ordered]
    return idx,ids,[physical(frame,sites,lookup) for frame in path]


def pretty(event):
    if event is None:
        return "STOP"
    i,j,sign=event
    return LEAVES[i]+("+" if sign==1 else "-")+str(j)


def show(rows):
    return ["".join(str(j) for j in range(3) if mask & (1<<j)) for mask in rows]


def trace(routes,start,sites,labels):
    idx,ids,path=get_route(routes,start,sites,labels)
    return {"archived_state_index":idx,"archive_path_ids":ids,"physical_frames":[show(r) for r in path],
            "events":[pretty(edit(a,b)) for a,b in zip(path,path[1:])]}


def focal(routes):
    start=(5,4,2,1)
    common=(1,4,2,1)
    goal=(1,2,4,1)
    front=(0,1,2,3)
    back=(3,1,2,0)
    palette=(0,1,2)
    a=trace(routes,start,front,palette)
    b=trace(routes,start,back,palette)
    assert a["events"][:2]==["S-2","D+2"] and b["events"][:2]==["S-2","S+2"]
    assert a["physical_frames"][:2]==b["physical_frames"][:2]==[show(start),show(common)]
    assert a["physical_frames"][-1]==b["physical_frames"][-1]==show(goal)
    for s in (0,3):
        alt=list(common)
        alt[s] |= 4
        assert cover(alt)==cover(common)==3 and edit(alt,common)==(s,2,-1)
    first=Counter()
    next_by_loss=Counter()
    next_at_goal=Counter()
    fixed_palette=Counter()
    for sites,labels in ORDERS:
        _,_,path=get_route(routes,start,sites,labels)
        first[pretty(edit(path[0],path[1]))]+=1
        if path[1]!=common:
            continue
        nxt=pretty(edit(path[1],path[2]) if len(path)>2 else STOP)
        next_by_loss[nxt]+=1
        if path[-1]==goal:
            next_at_goal[nxt]+=1
            if labels==palette:
                fixed_palette[nxt]+=1
    compact=(4,4,2,1)
    ctl=trace(routes,compact,front,palette)
    restart=trace(routes,common,front,palette)
    assert ctl["events"][:3]==["S+0","S-2","D+2"]
    assert ctl["physical_frames"][2:]==a["physical_frames"][1:]==restart["physical_frames"]
    assert ctl["archived_state_index"]!=a["archived_state_index"]
    return {"forward":a,"rollback":b,"two_edit_control":ctl,"fresh_start":restart,
            "all_first":dict(first),"after_named_loss":dict(next_by_loss),
            "after_named_loss_same_endpoint":dict(next_at_goal),
            "after_named_loss_same_endpoint_and_palette":dict(fixed_palette)}


if __name__=="__main__":
    print(json.dumps(focal(archive()),indent=2,sort_keys=True))
