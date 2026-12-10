"""Possible and universal native moves over all rooted inclusion trees."""
import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

from study import advance,events,fixture


def menus(rows):
    labels=frozenset.union(*rows.values())
    root,=(v for v,r in rows.items() if r==labels)
    possible=set()
    universal=set()
    for v,row in rows.items():
        if v==root:
            continue
        supersets=[other for w,other in rows.items() if w!=v and row<=other]
        subsets=[other for w,other in rows.items() if w not in (root,v) and other<=row]
        for x in labels-row:
            e=(v,x,True)
            possible.add(e)
            if all(x in sup for sup in supersets):
                universal.add(e)
        if len(row)>1:
            for x in row:
                e=(v,x,False)
                possible.add(e)
                if all(x not in sub for sub in subsets):
                    universal.add(e)
    return possible,universal


def compare(rows,mode):
    before=menus(rows)[mode]
    out=[]
    for e in sorted(before):
        after=menus(advance(rows,e))[mode]
        new=sorted(a for a in after-before if e[0]!=a[0])
        out.append([e,new])
    return out


def direct_start(rows):
    root,=(v for v,r in rows.items() if r==frozenset.union(*rows.values()))
    others=sorted(rows.keys()-{root})
    assert len(set(rows.values()))==len(rows)
    choices=[[p for p in rows if r<rows[p]] for r in (rows[v] for v in others)]
    first=("C2","x",False)
    second=("C1","x",False)
    total=Counter()
    after=advance(rows,first)
    for receivers in itertools.product(*choices):
        tree=dict(zip(others,receivers))
        start=events(rows,tree)
        if first not in start:
            key="first_illegal"
        elif second in start:
            key="second_already_legal"
        elif second in events(after,tree):
            key="second_new"
        else:
            key="second_still_illegal"
        total[key]+=1
    return dict(total)


def main(folder):
    data=[]
    for depth in range(2,9):
        rows=fixture(depth)
        trace=[]
        while True:
            poss,univ=menus(rows)
            losses=sorted(e for e in univ if not e[2])
            frame=dict(universal_losses=losses,possible_count=len(poss),universal_count=len(univ))
            if depth==2:
                frame["possible_responses"]=compare(rows,0)
                frame["universal_responses"]=compare(rows,1)
            trace.append(frame)
            if len(losses)!=1:
                break
            rows=advance(rows,losses[0])
        data.append(dict(depth=depth,trace=trace))
    out=dict(initial_tree_count=direct_start(fixture(2)),runs=data)
    (folder/"unbounded.json").write_text(json.dumps(out,sort_keys=True,separators=(",",":"))+"\n")
    print("Unbounded initial tree categories",out["initial_tree_count"])
    for i,frame in enumerate(data[0]["trace"]):
        for key in ("possible_responses","universal_responses"):
            records=frame[key]
            print(i,key,len(records),dict(Counter(len(q) for e,q in records)),
                  [(e,q) for e,q in records if len(q)==1])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
