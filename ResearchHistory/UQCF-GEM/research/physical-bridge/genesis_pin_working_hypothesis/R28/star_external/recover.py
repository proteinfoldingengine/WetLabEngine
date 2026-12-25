"""Coordinator follow-up. Run in a fresh process beside verify.py."""
from verify import N, V, pairs, two, dist, require
from collections import Counter

def recover(graph):
    selected = {x for x in graph if len(graph[x])==6 and
                len(set.union(*(graph[y] for y in graph[x]))-{x}-graph[x])==21}
    result = set()
    for x in selected:
        layer2 = set.union(*(graph[y] for y in graph[x]))-{x}-graph[x]
        candidates = (set.union(*(graph[y] for y in layer2)) & selected)-layer2-graph[x]-{x}
        paths = {z:sum(len(graph[y]&graph[z]) for y in graph[x]) for z in candidates}
        require(sorted(paths.values())==[2,2,2,6])
        result.add(frozenset((x,max(paths,key=paths.get))))
    return selected,result

original = {x:dist(x) for pair in pairs for x in pair}
for u,v in pairs:
    N[u].remove(v)
    N[v].remove(u)
selected, recovered = recover(N)
require(recovered==pairs and len(selected)==192)
changes = Counter()
for pair in recovered:
    for x in pair:
        d = dist(x)
        require(len(d)==len(V))
        for z in selected-pair:
            changes[d[z]-original[x][z]]+=1
require(changes=={0:36480})
print("recovered pairs",len(recovered),"external endpoint distance changes",changes)
