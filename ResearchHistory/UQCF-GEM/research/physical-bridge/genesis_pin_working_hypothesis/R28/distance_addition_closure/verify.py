"""Deterministic exhaustive controls on three fixed small graphs."""
from collections import deque
from itertools import combinations

def check(condition, message):
    if not condition:
        raise ValueError(message)

def edge(a, b):
    return tuple(sorted((a, b)))

def adjacency(n, edges):
    graph = [set() for _ in range(n)]
    for x, y in edges:
        graph[x].add(y)
        graph[y].add(x)
    return graph

def distances(n, edges):
    graph = adjacency(n, edges)
    result = {}
    for root in range(n):
        d = {root: 0}
        queue = deque([root])
        while queue:
            x = queue.popleft()
            for y in graph[x]:
                if y not in d:
                    d[y] = d[x] + 1
                    queue.append(y)
        result.update({(root, y): d.get(y, float('inf')) for y in range(root+1,n)})
    return result

def square_excess(n, base_radius_two, extended):
    graph = adjacency(n, extended)
    return {edge(x,z) for x in range(n) for y in graph[x] for z in graph[y]
            if x != z and edge(x,z) not in base_radius_two}

def close(n, H, radius_two, start):
    F = set(start)
    while True:
        next_f = F | square_excess(n, radius_two, H | F)
        if next_f == F:
            return F
        F = next_f

def subsets(edges):
    items = sorted(edges)
    for k in range(len(items)+1):
        for s in combinations(items,k):
            yield set(s)

cases = [
    ('path-4', 4, {(0,1),(1,2),(2,3)}),
    ('path-5', 5, {(0,1),(1,2),(2,3),(3,4)}),
    ('two-components', 5, {(0,1),(1,2),(3,4)}),
]
for label, n, H in cases:
    before = distances(n,H)
    near = {e for e in before if before[e]<=2}
    valid = []
    all_sets = list(subsets(set(before)-H))
    for F in all_sets:
        after = distances(n,H|F)
        preserved = all(after[e]==before[e] for e in before if e not in F)
        fixed = square_excess(n,near,H|F)<=F
        check(preserved==fixed, 'local/global criterion failed')
        if preserved:
            valid.append(F)
    for seed in all_sets:
        result = close(n,H,near,seed)
        check(result == set.intersection(*(f for f in valid if seed<=f)), 'least closure failed')
    far = set(before)-near
    check(far in valid and set() in valid, 'far or empty completion failed')
    mapped = lambda E: {edge(n-1-x,n-1-y) for x,y in E}
    seed = min((e for e in before if e not in H))
    check(mapped(close(n,H,near,{seed}))==close(n,mapped(H),mapped(near),mapped({seed})),
          'relabelling failed')
    print(label, 'tested',len(all_sets),'valid',len(valid),
          'seed',seed,'closed',sorted(close(n,H,near,{seed})))

H = cases[0][2]
d = distances(4,H)
near = {e for e in d if d[e]<=2}
reject = {(0,2)}
check(distances(4,H|reject)[0,3] < d[0,3], 'singleton is expected to fail')
check(close(4,H,near,reject)=={(0,2),(0,3)}, 'nonmatching witness failed')
print('path-4 singleton fails; two-edge nonmatching completion passes; empty/stationary passes')
