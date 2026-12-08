"""Single-invocation test of the archived tree normalizer on the #250 inputs."""
import ast
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import sys

prior,history,module = map(Path,sys.argv[1:])
def verify(path,expected):
    assert sha256(path.read_bytes()).hexdigest()==expected
verify(prior/"check.py","1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8")
verify(history/"study.py","ededfe394f4a25e16e33525d35404adcc40c8e2f8c0c6ec00413d42ae4823a88")
verify(history/"unbounded.py","25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac")
for name,digest in (("producer","c134d1de7b9e16495a07ab2dc1e7a1ed3b4e7bc4661776ca20961e606732d4a8"),("feasibility","18c4757d7c01e610966f6f38babf1c555efd3d8b0579e655092d1eb9ad5fe015"),("cover","f670588f01946b0d7ed8b00ada88a3f490c929128187b8ecd6f6ae712d3f8d81")):
    verify(module/(name+".py"),digest)
sys.path[:0]=[str(module),str(prior)]
import producer
from check import menu, bits, update

def definitions(name):
    return {n.name:n for n in ast.parse((history/name).read_text()).body if isinstance(n,ast.FunctionDef)}
s=definitions("study.py")
u=definitions("unbounded.py")
native={"Counter":Counter}
exec(compile(ast.Module(body=[s["completions"],s["advance"],u["menus"]],type_ignores=[]),"archive","exec"),native)
loop,=[n for n in ast.walk(u["main"]) if isinstance(n,ast.While)]
worker=compile(ast.Module(body=[loop],type_ignores=[]),"archive","exec")
left=(8,7,3,1,4,5,14,15,23,23,11)
right=(10,7,3,1,4,5,14,15,21,23,11)
P,R,A,B=(2,-2),(1,-2),(6,-2),(10,4)
def packed(state):
    return {i:frozenset(bits(v)) for i,v in enumerate((*state,31))}
@cache
def dispatch(state):
    edits=[]
    def advance(rows,e):
        i,b,g=e
        edits.append((i,b if g else -b))
        return native["advance"](rows,e)
    ns={"rows":packed(state),"depth":3,"menus":native["menus"],"advance":advance,"trace":[]}
    exec(worker,ns)
    return tuple(edits)
def window(state):
    return state[0]&8 and not state[0]&2 and (0,-8) not in menu(state,31)
prepared=update(update(left,A),B)
assert dispatch(left)==() and dispatch(right)==() and dispatch(prepared)==(P,R)

def encode(state,parents,descending):
    idx=[]
    def shape(v):
        idx.append(v)
        return tuple(shape(i) for i in sorted((i for i,p in parents.items() if p==v),reverse=descending))
    t=shape(len(state))
    rows=(*state,31)
    cols=[sum(1<<j for j,v in enumerate(idx) if rows[v]&bit) for bit in bits(31)]
    ranks=[producer.coordinate(cols,c) for c in producer.layout(t) if c]
    assert all(sum((1<<k) for k,col in enumerate(cols) if col>>j&1)==rows[v] for j,v in enumerate(idx))
    return idx,t,cols,ranks
def score(start,idx,path,restrict):
    edits=[]
    state=start
    before=True
    ready=set()
    reason="end"
    first_raw=None
    for previous,after in zip(path,path[1:]):
        changes=[(k,a^b) for k,(a,b) in enumerate(zip(previous,after)) if a!=b]
        if not changes:continue
        if len(changes)!=1 or changes[0][1].bit_count()!=1:
            reason="non_atomic";break
        k,flip=changes[0]
        vertex=idx[flip.bit_length()-1]
        e=vertex,(1<<k) if after[k]&flip else -(1<<k)
        if first_raw is None:first_raw=e
        if e not in menu(state,31):
            reason="signed_illegal";break
        if before and dispatch(state)[:2]==(P,R):
            ready.add(len(edits))
        state=update(state,e)
        if 31 in state:
            reason="boundary";break
        if restrict and not window(state):
            reason="window_closed";break
        edits.append(e)
        before=before and e!=P
    if before and 31 not in state and (not restrict or window(state)) and dispatch(state)[:2]==(P,R):
        ready.add(len(edits))
    pairs=[i for i in range(len(edits)-1) if tuple(edits[i:i+2])==(P,R)]
    flags=(tuple(edits[:2]) in ((A,B),(B,A)),bool(ready),bool(ready.intersection(pairs)),any(i<=j for i in ready for j in pairs),bool(pairs))
    return reason,first_raw,flags,edits
def run(start,restrict):
    trees=native["completions"](packed(start))
    totals=Counter()
    first=Counter()
    stop=Counter()
    samples={}
    different=0
    for tree in trees:
        outcomes=set()
        for desc in (False,True):
            idx,t,cols,q=encode(start,tree,desc)
            for rev in (False,True):
                try:
                    path=producer.normalize(cols,t,5,q,order=list(reversed(range(5))) if rev else None)
                    status="completed"
                except producer.ConstructionFailure as err:
                    path=err.path
                    status="partial_"+type(err.original).__name__
                assert path and path[0]==cols
                reason,e,flags,edits=score(start,idx,path,restrict)
                totals[status]+=1
                stop[reason]+=1
                first[str(e)]+=1
                outcomes.add(e)
                for yes,name in zip(flags,("preparation_prefix","worker_ready","same_ready_pair","ready_before_pair","any_pair")):
                    if yes:
                        totals[name]+=1
                        samples.setdefault(name,dict(tree=sorted(tree.items()),reverse_children=desc,
                                                     reverse_palette=rev,edits=edits,stop=reason,status=status))
        different+=len(outcomes)>1
    return dict(trees=len(trees),runs=4*len(trees),totals=totals,first_edits=first,
                prefix_ends=stop,trees_with_presentation_sensitive_first_edit=different,samples=samples)
if __name__=="__main__":
    print(json.dumps({"control_dispatch":dispatch(prepared),"source_detour":run(left,True),
                  "site8_detour":run(right,False)},indent=2,sort_keys=True))
