"""Compare native capacity-sensitive scheduling and the saturated exchange."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"clearance_return_memory"))
from matched_calls import run
from universe import case, m3
from mechanisms import degree_two


def block_case(start,target):
    return case("M2","degree2",4,[1]*len(start),None,[[x] for x in start],
                {"target":[[x] for x in target]})


def observed(trial):
    decision=[]
    def profile(frame,event,arg):
        if event!="return" or frame.f_code.co_name!="<lambda>" or frame.f_code.co_filename!=degree_two.__code__.co_filename:
            return
        a=frame.f_locals
        if "route" in a and "x" in a:
            # lambda x:sum(x in row for row in route.last), called by the actual selector
            state=tuple(tuple(sorted(s)) for s in a["route"].last)
            decision.append((state,a["x"],arg))
    previous=sys.getprofile()
    try:
        sys.setprofile(profile)
        out,err=run(trial)
    finally:
        sys.setprofile(previous)
    assert not err
    clean,err=run(trial)
    assert not err and clean==out
    return out,decision


def legal_shortest(state,target):
    edits=[(i,x,x in b) for i,(a,b) in enumerate(zip(state,target)) for x in sorted(set(a)^set(b))]
    words=[]
    for word in permutations(edits):
        s=[set(row) for row in state]
        for i,x,add in word:
            if add:s[i].add(x)
            else:s[i].remove(x)
            if not all(s) or any(sum(a in row for row in s)>2 for a in set.union(*s)):
                break
        else:
            words.append(word)
    return words


def run_mark(mark,rows=(0,1,2),names=(0,1,2,3)):
    begin=[0,1,2]
    goal=[mark,2,1]
    physical=lambda labels:[names[labels[i]] for i in rows]
    trial=block_case(physical(begin),physical(goal))
    out,reads=observed(trial)
    ev=out["events"]
    def decode(encoded):
        result=[[] for _ in rows]
        for i,s in enumerate(encoded):
            result[rows[i]]=sorted(names.index(z) for z in s)
        return result
    path=[decode(s) for s in out["path"]]
    return path,[(rows[e["row"]],names.index(e["source"]),names.index(e["target"])) for e in ev],[
        (decode(s),names.index(x),n) for s,x,n in reads]


def controls():
    examples=[]
    for mark in (1,2):
        path,events,reads=run_mark(mark)
        after=path[2]
        assert after==[[mark],[1],[2]]
        gate=[(x,n) for s,x,n in reads if s==after]
        assert dict(gate)=={1:1+int(mark==1),2:1+int(mark==2)}
        words=legal_shortest(after,path[-1])
        assert len(words)==1
        actual=[]
        for s,t in zip(path[2:],path[3:]):
            i,=[i for i in range(3) if s[i]!=t[i]]
            z,=set(s[i])^set(t[i])
            actual.append((i,z,z in t[i]))
        assert tuple(actual)==words[0] and events[1][1]==mark
        examples.append(dict(mark=mark,transfers=events,actual_capacity_reads=gate,
                             path=path,unique_four_edit_suffix=words[0]))
    # Start at the actual post-acquisition boundary, keep the same local task, recode all labels and sites.
    total=0
    for mark,rows,names in product((1,2),permutations(range(3)),permutations(range(4))):
        a,b=[mark,1,2],[mark,2,1]
        tr=block_case([names[a[i]] for i in rows],[names[b[i]] for i in rows])
        out,err=run(tr)
        assert not err
        first=out["events"][0]
        assert names.index(first["source"])==mark and rows[first["row"]]==mark
        total+=1
    # The originally published two active rows can be set as an M3 saturated instance at rank two.
    two=case("M3","saturated",2,[1,1],2,[[1],[0]],{"target":[[0],[1]]},hubs=0)
    out,err=run(two)
    assert not err
    assert [[sum(z in s for s in t) for z in range(2)] for t in out["path"]]==[[1,1],[2,1],[2,2],[2,1],[1,1]]
    # Registered M3 rank-three control with a disjoint spectator.
    registered=next(q for q in m3(None) if q["identity"][2]==[[1],[0],[2]] and
                    q["identity"][3].get("target")==[[0],[1],[2]])
    r,err=run(registered)
    assert not err and [t[:2] for t in r["path"]]==out["path"]
    return dict(executed=examples,post_acquisition_recodings=total,
                saturated_rank_two=out["path"],registered_rank_three=r["path"])


if __name__=="__main__":
    print(json.dumps(controls(),indent=2,sort_keys=True))
