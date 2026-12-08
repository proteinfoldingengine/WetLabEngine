"""Fixed-tree controls selected prospectively from the primary scan output."""
from itertools import permutations
from pathlib import Path
import sys
import json
from collections import Counter
from test_entry import left,A,B,P,R,producer,bits,encode,menu,update,window,dispatch

def run(record,palette):
    idx,t,cols,q=encode(left,dict(record["tree"]),record["reverse_children"])
    try:
        frames=producer.normalize(cols,t,5,q,order=list(palette))
    except producer.ConstructionFailure as err:
        frames=err.path
    state=left
    edits=[]
    ready=[]
    before=True
    stop={}
    for previous,current in zip(frames,frames[1:]):
        change=[(idx[i],1<<k if v>>i&1 else -(1<<k)) for k,(u,v) in enumerate(zip(previous,current))
                for i in range(len(idx)) if (u^v)>>i&1]
        if not change:continue
        if before and dispatch(state)[:2]==(P,R):
            ready.append(len(edits))
        if len(change)!=1:
            stop={"non_atomic":change};break
        e=change[0]
        if e not in menu(state,31):
            stop={"rejected":e}
            if e[0]!=len(state):
                nxt=update(state,e)
                stop["lost_inclusions"]=[(i,j) for i,a in enumerate(state) for j,b in enumerate(state)
                    if a&b==a and nxt[i]&nxt[j]!=nxt[i]]
            break
        nxt=update(state,e)
        if 31 in nxt or not window(nxt):
            stop={"exit":e};break
        edits.append(e)
        state=nxt
        before=before and e!=P
    if before and dispatch(state)[:2]==(P,R) and len(edits) not in ready:
        ready.append(len(edits))
    pairs=[i for i in range(len(edits)-1) if edits[i:i+2]==[P,R]]
    return {"legal":edits,"ready_at":ready,"pair_at":pairs,"stop":stop}

samples=json.loads((Path(__file__).parent/"result.json").read_text())["source_detour"]["samples"]
out={}
for name,record in sorted(samples.items()):
    counts=Counter()
    original=tuple(reversed(range(5))) if record["reverse_palette"] else tuple(range(5))
    for order in permutations(range(5)):
        t=run(record,order)
        counts["ready"]+=bool(t["ready_at"])
        counts["pair"]+=bool(t["pair_at"])
        counts["ready_then_pair"]+=any(r<=p for r in t["ready_at"] for p in t["pair_at"])
        if order==original: out[name]={"witness":t}
    out[name]["counts"]=counts
print(json.dumps(out,indent=2,sort_keys=True))
