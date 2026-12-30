"""Invariant-state search and symmetry-breaking control. Standard Python 3.10+."""
import json
from itertools import combinations, product
from heapq import heappush, heappop

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

P = tuple(range(3))
FULL = frozenset(P)


def model(d):
    # Coordinates only name vertices for the search. A terminal leaf's last
    # index names its initial label. The root is always FULL.
    nodes = [()]
    children = {}
    initial = {(): FULL}
    levels = {(): 2}
    forks = []
    for t in nodes:
        if not t or len(t) <= d:
            children[t] = [t+(i,) for i in P]
            if t:
                levels[t] = 1
            for c in children[t]:
                initial[c] = FULL - {c[0]}
        elif len(t) == d+1:
            forks.append(t)
            levels[t] = 2
            children[t] = [t+(j,) for j in P if j != t[0]]
            for c in children[t]:
                initial[c] = frozenset({c[-1]})
        else:
            continue
        nodes.extend(children[t])
    opposite = initial.copy()
    for t in forks:
        a,b = children[t]
        opposite[a],opposite[b] = opposite[b],opposite[a]

    def loss(state):
        if state[()] != FULL or any(not state[t] or not state[t] <= state[t[:-1]]
                                    for t in nodes[1:]):
            return None
        total = 0
        for t,cs in children.items():
            hit = next(n for n in range(1,4) if any(
                all(state[c].intersection(h) for c in cs) for h in combinations(P,n)))
            total += abs(hit-levels[t])
        return total

    def encode(state):
        return frozenset((t,x) for t in nodes[1:] for x in state[t])
    def decode(bits):
        data = {t:set() for t in nodes}
        data[()] = set(P)
        for t,x in bits:
            data[t].add(x)
        return data

    def transport(t,x,prefix,swap):
        def perm(i):
            a,b = swap
            return b if i==a else a if i==b else i
        v = list(t)
        if not prefix:
            # Simultaneous global label and top-branch permutation.
            v[0] = perm(v[0])
            if len(t)==d+2:
                v[-1] = perm(v[-1])
            x = perm(x)
        elif len(t)>len(prefix) and t[:len(prefix)]==prefix:
            v[len(prefix)] = perm(v[len(prefix)])
        return tuple(v),x

    generators = [(t,swap) for t in children if t==() or levels[t]==1
                  for swap in ((0,1),(1,2))]
    sites = {(t,x) for t in nodes[1:] for x in P}
    start,goal = encode(initial),encode(opposite)
    # A snapshot-preserving tree isomorphism interchanges every sibling pair.
    leaf_swap = {v:v for v in nodes}
    for v in forks:
        a,b = children[v]
        leaf_swap[a],leaf_swap[b] = b,a
    assert { (leaf_swap[v],x) for v,x in start } == goal
    agree = lambda state: sum(initial[l] == state[l] for v in forks for l in children[v])
    assert agree(initial)==2*len(forks) and agree(opposite)==0
    for g in generators:
        assert {transport(*p,*g) for p in sites} == sites
        for state in (start,goal):
            assert {transport(*p,*g) for p in state} == state

    orbits = []
    while sites:
        wave = [min(sites)]
        sites.remove(wave[0])
        for p in wave:
            for g in generators:
                z = transport(*p,*g)
                if z in sites:
                    sites.remove(z)
                    wave.append(z)
        orbits.append(frozenset(wave))

    admitted = {}
    for take in product((False,True),repeat=len(orbits)):
        bits = frozenset().union(*(o for o,on in zip(orbits,take) if on))
        value = loss(decode(bits))
        if value is not None:
            admitted[bits] = value
    assert admitted[start] == admitted[goal] == 0
    assert {s for s,v in admitted.items() if v==0} == {start,goal}

    def barrier(limit,mode):
        # Minimize largest simultaneous change, with independent eligibility
        # checks on states and edges. No prescribed intermediate route.
        states = [s for s,v in admitted.items() if limit is None or v<=limit]
        dist = {start:0}
        queue = [(0,states.index(start))]
        while queue:
            b,i = heappop(queue)
            s = states[i]
            if dist[s] != b:
                continue
            if s==goal:
                return b
            for j,t in enumerate(states):
                diff = s^t
                if not diff:
                    continue
                if mode=="one_sign" and not (s<t or t<s):
                    continue
                if mode=="one_orbit" and diff not in orbits:
                    continue
                if mode=="one_depth" and len({len(v) for v,x in diff})!=1:
                    continue
                cost = max(b,len(diff))
                if cost<dist.get(t,float('inf')):
                    dist[t] = cost
                    heappush(queue,(cost,j))
        return None

    n = len(forks)
    tests = {}
    for bound in (0,1,n-1,n,None):
        thresholds = {mode:barrier(bound,mode)
                      for mode in ('any','one_sign','one_orbit','one_depth')}
        tight = bound is not None and bound<n
        assert thresholds['any']==thresholds['one_depth']==(4*n if tight else 2*n)
        assert thresholds['one_sign']==thresholds['one_orbit']==(None if tight else 2*n)
        tests[str(bound) if bound is not None else 'unbounded'] = dict(
            states=sum(bound is None or x<=bound for x in admitted.values()),
            minimum_peak=thresholds)

    # Reject removing all old labels first, and reject the all-additions
    # intermediate under the unit bound. Accept the latter at bound n.
    assert loss(decode(start&goal)) is None
    assert admitted[start|goal]==n>1
    assert len(goal-start)==len(start-goal)==2*n
    # Break symmetry by choosing an order of forks and leaves explicitly.
    path = [start]
    for v in forks:
        a,b = children[v]
        for leaf in (a,b):
            path.append(path[-1]|{(leaf,next(iter(opposite[leaf])))})
        for leaf in (a,b):
            path.append(path[-1]-{(leaf,next(iter(initial[leaf])))})
    assert path[-1]==goal and path[1] not in admitted
    assert all(len(s^t)==1 for s,t in zip(path,path[1:]))
    assert max(loss(decode(s)) for s in path)==1
    assert len(path)-1==4*n
    return dict(depth=d,forks=n,aligned_agreements=[agree(initial),agree(opposite)],
                orbit_sizes=sorted(map(len,orbits)),
                candidate_unions=2**len(orbits),bounds=tests,
                ordered_single_edit_steps=len(path)-1)


if __name__=='__main__':
    print(json.dumps([model(d) for d in range(4)],indent=2))
