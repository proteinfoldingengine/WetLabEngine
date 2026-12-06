"""Exact finite search on one receiver root and three tips."""
from collections import deque
import json

start=(7,5,6,4)
def neighbors(state,b,down):
    for i in range(4):
        for z in range(3):
            bit=1<<z
            if down and not state[i]&bit:
                continue
            other=list(state)
            other[i]^=bit
            r,x,y,w=other
            # Reference label 3 excluded from this receiver's palette. Parent rank two
            # then requires b in R. All tips share a label at receiver rank one.
            if r & (1<<b) and x&y&w and not (x|y|w)&~r:
                yield tuple(other)

def bfs(origin,b,down):
    queue=deque([origin])
    depth={origin:0}
    ways={origin:1}
    for_depth=[]
    while queue:
        st=queue.popleft()
        ns=list(neighbors(st,b,down))
        if not ns:
            for_depth.append(st)
        for other in ns:
            if other not in depth:
                queue.append(other)
                depth[other]=depth[st]+1
                ways[other]=0
            if depth[other]==depth[st]+1:
                ways[other]+=ways[st]
    return depth,ways,for_depth

def run(b):
    goal=(1<<b,)*4
    down,_,term=bfs(start,b,True)
    assert term==[(4|(1<<b),4,4,4)]
    dist,ways,_=bfs(goal,b,False)
    d=dist[start]
    assert d==sum((u^v).bit_count() for u,v in zip(start,goal))
    first=[]
    for st in neighbors(start,b,False):
        if dist[st]==d-1:
            i=next(i for i,(u,v) in enumerate(zip(start,st)) if u!=v)
            delta=st[i]^start[i]
            first.append(dict(row=i,label=delta.bit_length()-1,gain=bool(st[i]&delta)))
    return dict(down_states=len(down),deletion_terminal=term[0],shortest=d,
                shortest_routes=ways[start],shortest_first=first)

print(json.dumps({b:run(b) for b in range(3)},indent=2,sort_keys=True))
