"""Exact state graph for the two tips after the first clearance."""
from collections import deque
from itertools import product
import json

START=(6,4,2)  # H=bc, U=c, V=b
END=(3,2,1)    # H=ab, U=b, V=a


def allowed(state, exact):
    head,u,v=state
    return bool(u and v and not ((u|v)&~head) and (not exact or not u&v))


def paths(exact):
    graph={}
    for state in product(range(1,8),repeat=3):
        if not allowed(state,exact):
            continue
        neighbors=[]
        for site in range(3):
            for bit in (1,2,4):
                v=list(state)
                v[site]^=bit
                if allowed(v,exact):
                    neighbors.append((tuple(v),site))
        graph[state]=neighbors
    distances={END:0}
    queue=deque([END])
    while queue:
        node=queue.popleft()
        for nbr,_ in graph[node]:
            if nbr not in distances:
                distances[nbr]=distances[node]+1
                queue.append(nbr)
    event_words=[]
    def descend(node,word):
        if node==END:
            event_words.append(word)
            return
        for nbr,site in graph[node]:
            if distances.get(nbr)==distances[node]-1:
                descend(nbr,word+[site])
    descend(START,[])
    # Find a shortest counterexample constrained to act first at U, regardless of length.
    queue=deque([(START,False,[])])
    seen={(START,False)}
    while queue:
        node,seen_u,path=queue.popleft()
        if node==END and seen_u:
            break
        for nbr,site in graph[node]:
            if not seen_u and site==2:
                continue
            flag=seen_u or site==1
            if (nbr,flag) not in seen:
                seen.add((nbr,flag))
                queue.append((nbr,flag,path+[nbr]))
    else:
        path=None
    return {"shortest":distances[START],"shortest_paths":len(event_words),
            "shortest_first_tips":sorted({next(s for s in w if s) for w in event_words}),
            "shortest_with_U_first":None if path is None else len(path),
            "witness_U_first":path}


if __name__=="__main__":
    exact=paths(True)
    assert (exact["shortest"],exact["shortest_paths"],exact["shortest_first_tips"])==(6,1,[2])
    print(json.dumps({"exact":exact,"one_unit_excursion":paths(False)},indent=2,sort_keys=True))
