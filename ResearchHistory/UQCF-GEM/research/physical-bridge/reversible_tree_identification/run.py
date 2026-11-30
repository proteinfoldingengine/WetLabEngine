"""Enumerate temporary-edit paths at the pinned 17-site preparation."""
import argparse
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/"holdings_only_causal_pair"
sys.path.insert(0,str(PARENT))
from study import completions, advance, events
from cover import preparation


def invert(e):
    return e[0],e[1],not e[2]


def run(rows):
    names=sorted(rows)
    pool={}
    tree_ids={}
    trees=[]
    states=[]
    def state(rows):
        key=tuple(tuple(sorted(rows[v])) for v in names)
        if key not in pool:
            ids=[]
            for tree in completions(rows):
                identity=tuple(sorted(tree.items()))
                if identity not in tree_ids:
                    tree_ids[identity]=len(trees);trees.append(tree)
                ids.append(tree_ids[identity])
            pool[key]=len(states)
            states.append(dict(rows=key,trees=sorted(ids)))
        idx=pool[key]
        return idx,set(states[idx]["trees"])
    start,c0=state(rows)
    original,=(trees[t] for t in c0)
    initial=events(rows,original)
    records=[]
    for e in sorted(initial):
        a=advance(rows,e); ai,ca=state(a)
        potential=set.union(*(events(a,trees[t]) for t in ca))
        options=sorted(f for f in potential-initial-events(a,original) if f[0]!=e[0])
        trials=[]
        for f in options:
            b=advance(a,f);bi,cb=state(b)
            d=advance(b,invert(e));di,cd=state(d)
            assert d==advance(rows,f) and d[e[0]]==rows[e[0]]
            path=[c0,ca,cb,cd]
            overlaps=[sorted(left&right) for left,right in zip(path,path[1:])]
            ok=all(overlaps)
            assert overlaps[0] and overlaps[1] and not c0&cd
            forced={}
            if ok:
                for v,p in original.items():
                    if v in (e[0],f[0]):
                        continue
                    parents=sorted({trees[k][v] for k in cd})
                    if p not in parents:
                        forced[v]=parents
            trials.append(dict(second=f,B=bi,D=di,shared=overlaps,possible=ok,
                               forward_universal=[left<=right for left,right in zip(path,path[1:])],
                               reverse_universal=[right<=left for left,right in zip(path,path[1:])],
                               forced_untouched_parents=forced))
        records.append(dict(first=e,A=ai,reverse_universal=ca<=c0,trials=trials))
    # Reuse the actual positive-cover trace rather than selecting its moves anew.
    local_rows=rows.copy()
    walk=[start]
    ranks=[]
    from audit import rank
    parent_of_root_children=[v for v,p in original.items() if p=="C0"]
    ranks.append(rank([local_rows[v] for v in parent_of_root_children]))
    pair=[("C2","x",False),("C1","x",False)]
    for event in pair+[invert(q) for q in reversed(pair)]:
        assert event in events(local_rows,original)
        local_rows=advance(local_rows,event)
        i,cs=state(local_rows);assert cs==c0
        walk.append(i);ranks.append(rank([local_rows[v] for v in parent_of_root_children]))
    assert local_rows==rows
    return dict(names=names,states=states,trees=trees,records=records,
                reversal=dict(frames=walk,root_cover=ranks))


def summary(data):
    items=[(r,t) for r in data["records"] for t in r["trials"]]
    good=[(r,t) for r,t in items if t["possible"]]
    states=data["states"]
    return dict(first=len(data["records"]),reverse_universal=sum(r["reverse_universal"] for r in data["records"]),
                strict_expansion_by_size_sign=sorted([k[0],k[1],n] for k,n in Counter(
                    (len(states[r["A"]]["trees"]),r["first"][2]) for r in data["records"] if not r["reverse_universal"]).items()),
                trials=len(items),successful=len(good),final_states=len({t["D"] for r,t in good}),
                unique_tree_paths=sum(len(states[t["D"]]["trees"])==1 for r,t in good),
                unique_final_states=len({t["D"] for r,t in good if len(states[t["D"]]["trees"])==1}),
                forced_untouched=sum(bool(t["forced_untouched_parents"]) for r,t in good),
                failures_empty=sum(not states[t["D"]]["trees"] for r,t in items),
                failures_disjoint=sum(not t["possible"] and bool(states[t["D"]]["trees"]) for r,t in items))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("folder",type=Path)
    folder=parser.parse_args().folder
    parent=json.loads((PARENT/"results/cover.json").read_text())
    rows={v:frozenset(xs) for v,xs in parent["rows"].items()}
    assert rows==preparation()
    data=run(rows)
    sums=summary(data)
    folder.mkdir(parents=True,exist_ok=True)
    with (folder/"paths.json.gz").open("wb") as dest, gzip.GzipFile(filename="", fileobj=dest, mode="wb", mtime=0) as stream:
        stream.write((json.dumps(data,sort_keys=True,separators=(",",":"))+"\n").encode())
    (folder/"summary.json").write_text(json.dumps(sums,sort_keys=True,indent=2)+"\n")
    print(sums, data["reversal"])
