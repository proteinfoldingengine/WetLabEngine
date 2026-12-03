"""Count all shortest guarded coarse completions of the matched parent join and lift a witness."""
from functools import lru_cache
import json
from witness import case_at,run,TARGET
from inherited_binding import load_clearance
from verifier import covering_number,verify_nested

def study():
    records=[]
    for shift,join in ((2,22),(4,30)):
        c=case_at(0,tuple(range(5)),shift)
        c["identity"][3]["target"]=TARGET
        r,e=run(c)
        assert not e
        records.append((r,join))
    initial=tuple(frozenset(row) for row in records[0][0]["path"][22])
    target=tuple(map(frozenset,TARGET))
    edits=[(i,x) for i,(p,t) in enumerate(zip(initial,target)) for x in sorted(p^t)]
    end=(1<<len(edits))-1
    @lru_cache(None)
    def rows(mask):
        out=list(initial)
        for j,(i,x) in enumerate(edits):
            if mask>>j&1:
                out[i]=out[i]^{x}
        return tuple(out)
    @lru_cache(None)
    def completions(mask):
        at=rows(mask)
        if min(map(len,at))<2 or not 2<=covering_number(at)<=3:
            return 0
        if mask==end:
            return 1
        return sum(completions(mask|1<<j) for j in range(len(edits)) if not mask>>j&1)
    count=completions(0)
    assert count>0 and len(edits)==10
    mask=0
    path=[initial]
    signs=[]
    while mask!=end:
        j=next(j for j in range(len(edits)) if not mask>>j&1 and completions(mask|1<<j))
        mask|=1<<j
        path.append(rows(mask))
        i,x=edits[j]
        signs.append([i,x,"+" if x in path[-1][i] else "-"])
    assert path[-1]==target and [s for s in signs if s[0]==5]==[[5,3,"+"],[5,4,"-"]]
    clear,_=load_clearance()
    witnesses=[]
    for (record,join),recipient in zip(records,(18,17)):
        nodes=record["nodes"]
        entry=record["nested_path"][record["facts"]["parent_boundaries"][join]]
        assert tuple(frozenset(entry[v]) for v in nodes[0])==initial
        state=[sum(1<<v for v,S in enumerate(entry) if x in S) for x in range(5)]
        masks=[state.copy()]
        focal=[]
        for before,after,step in zip(path,path[1:],signs):
            i,x,sign=step
            child=nodes[0][i]
            if sign=="-":
                active={j for j in range(5) if any(state[j] & 1<<v for v in nodes[child])}
                if x in active:
                    y=min(before[i]-active)
                    tips=[v for v in nodes[child] if state[x] & 1<<v]
                    clear(state,nodes,child,x,y,masks)
                    if i==5:
                        assert before[i]-active=={3}
                        focal.append([x,y,tips])
                state[x]&=~(1<<child)
            else:
                state[x]|=1<<child
            masks.append(state.copy())
        nested=[[[j for j,M in enumerate(raw) if M & 1<<v] for v in range(len(nodes))] for raw in masks]
        assert not verify_nested(nested,nodes,record["targets"],5)
        assert tuple(frozenset(nested[-1][v]) for v in nodes[0])==target
        assert focal==[[4,3,[recipient]]]
        witnesses.append(dict(focal_clearance=focal,primitive_edits=len(masks)-1))
    return dict(shortest_parent_edits=len(edits),admissible_shortest_orders=count,one_parent_word=signs,
                native_clearance_lifts=witnesses,stock_remaining_parent_edits=16)
if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
