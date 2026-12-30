"""Bounded coordinator diagnostics; not historical execution or universal proof."""
from itertools import combinations, permutations
from collections import defaultdict
import json
def dag(nodes,edges):
    adj={v:set() for v in nodes}; indeg={v:0 for v in nodes}
    for a,b in set(edges):
        adj[a].add(b); indeg[b]+=1
    ready=sorted(v for v in nodes if not indeg[v]); out=[]
    while ready:
        v=ready.pop(0);out.append(v)
        for w in sorted(adj[v]):
            indeg[w]-=1
            if not indeg[w]:ready.append(w);ready.sort()
    return out if len(out)==len(nodes) else None
def event_graph(n,T,slack):
    nodes=[(i,a) for i in range(n) for a in 'AD']
    edges=[((i,'A'),(i,'D')) for i in range(n) if i not in slack]+[((i,'D'),(j,'A')) for i,j in T]
    return dag(nodes,edges)
def check(states,floors,palette):
    pairs=list(map(set,combinations(palette,2))); covers=list(map(set,combinations(palette,4)))
    for rows in states:
        assert all(len(r)>=f for r,f in zip(rows,floors))
        assert all(any(not r&k for r in rows) for k in pairs)
        assert any(all(r&k for r in rows) for k in covers)
    for rows in (states[0],states[-1]):
        assert all(any(not r&k for r in rows) for k in map(set,combinations(palette,3)))
def simulate(E,C,order):
    cur=[set(r) for r in E];states=[[set(r) for r in cur]]
    for i,a in order:
        x,= (C[i]-E[i]) if a=='A' else (E[i]-C[i])
        if a=='A': assert x not in cur[i];cur[i].add(x)
        else: assert x in cur[i];cur[i].remove(x)
        states.append([set(r) for r in cur])
    assert cur==C and len(order)==sum(len(a^b) for a,b in zip(E,C))
    return states
def certificate(E,C,order,floors,palette):
    # Reconstruct X63 floor matches, pair intervals and cover modes in chronological order.
    states=simulate(E,C,order);check(states,floors,palette)
    at={v:j+1 for j,v in enumerate(order)};n=len(order)
    for i in range(len(E)):
        if at[i,'D']<at[i,'A']: assert len(E[i])-floors[i]>=1
        else: assert at[i,'A']<at[i,'D']
    transient=0;pair_switches=0
    for K in map(set,combinations(palette,2)):
        ints=[]
        for i in range(len(E)):
            have=[j for j,s in enumerate(states) if not s[i]&K]
            if not have:continue
            a,b=have[0],have[-1];assert have==list(range(a,b+1))
            if a>0 and b<n:transient+=1
            ints.append((a,b,i))
        # Greedily extend coverage with overlapping intervals; may select transient root.
        now=0;old=None
        while True:
            a,b,i=max((v for v in ints if v[0]<=now),key=lambda v:v[1])
            if old is not None: assert a<=now and b>now;pair_switches+=1
            if b==n:break
            old=i;now=b
    # Construct a cover sequence with switch at a two-cover state.
    H=[next(k for k in map(set,combinations(palette,4)) if all(r&k for r in s)) for s in states]
    changes=[(0,H[0])]
    for j,(i,a) in enumerate(order,1):
        if H[j]!=H[j-1]:
            switch=j if a=='A' else j-1
            assert all(r&H[j-1] and r&H[j] for r in states[switch])
            changes.append((switch,H[j]))
    modes=defaultdict(int)
    for z,(alpha,h) in enumerate(changes):
        beta=changes[z+1][0] if z+1<len(changes) else n
        for i in range(len(E)):
            assert all(states[j][i]&h for j in range(alpha,beta+1))
            if E[i]&C[i]&h:mode='common'
            elif (E[i]-C[i])&h and at[i,'D']>beta:mode='old'
            elif (C[i]-E[i])&h and at[i,'A']<=alpha:mode='new'
            else:
                assert (E[i]-C[i])&h and (C[i]-E[i])&h
                assert alpha<at[i,'A']<at[i,'D']<=beta;mode='relay'
            modes[mode]+=1
    return dict(transient_intervals=transient,pair_switches=pair_switches,cover_switches=len(changes)-1,modes=dict(modes))
# All labelled loopless directed graphs on four vertices, all slack sets, including empty/full.
n=4;arcs=list(permutations(range(n),2));checked=feasible=0
for bits in range(1<<len(arcs)):
    T=[e for j,e in enumerate(arcs) if bits>>j&1]
    for b in range(1<<n):
        slack={i for i in range(n) if b>>i&1};sat=set(range(n))-slack
        q=dag(sat,[(i,j) for i,j in T if i in sat and j in sat])
        v=event_graph(n,T,slack)
        assert (q is None)==(v is None)
        checked+=1;feasible+=v is not None
# Real exact-four endpoints with a fixed common anchor cover; rotate mobile labels.
P=list(range(8));E=[{i,4+i} for i in range(4)]; C=[{i,4+(i+1)%4} for i in range(4)]
pairs=[set(k) for k in combinations(P,2)]
hard=[k for k in pairs if all((a|b)&k for a,b in zip(E,C))]
assert hard==[{4,6},{5,7}]
T=[(0,1),(1,0)]
for K,(v,u) in zip(hard,T):
    assert not C[v]&K and not E[u]&K and E[v]&K and C[u]&K
assert event_graph(4,T,set()) is None
real=[]
for b in range(16):
    slack={i for i in range(4) if b>>i&1};order=event_graph(4,T,slack)
    assert (order is not None)==bool(slack&{0,1})
    if order:
        floors=[1 if i in slack else 2 for i in range(4)]
        real.append(dict(slack=sorted(slack),certificate=certificate(E,C,order,floors,P)))
# Alternative witness choice resolves the saturated declared two-cycle: not disconnection.
alt=[(0,1),(3,2)]
for K,(v,u) in zip(hard,alt):assert not C[v]&K and not E[u]&K
order=event_graph(4,alt,set());assert order
alternative=certificate(E,C,order,[2]*4,P)
# Moving cover: no common incidence in any row. Old or new cover may be active around a switch.
E2=[{i} for i in range(4)];C2=[{i+4} for i in range(4)]
order=[(i,'A') for i in range(4)]+[(i,'D') for i in range(4)]
moving=certificate(E2,C2,order,[1]*4,P)
# X63 actual transient pair witness: choose pair {4,5}, root 0 has both endpoint labels.
s=simulate(E,C,[(0,'D'),(1,'A'),(1,'D'),(0,'A'),(2,'A'),(2,'D'),(3,'A'),(3,'D')])
# This specific path may fail the band, so search for a legal order with a genuine transient interval.
valid=None
for order in permutations([(i,a) for i in range(4) for a in 'AD']):
    if order.index((0,'D'))>order.index((0,'A')):continue
    states=simulate(E,C,order)
    if any(any(len(r)<1 for r in st) or any(all(r&k for r in st) for k in pairs) for st in states):continue
    valid=certificate(E,C,order,[1]*4,P)
    assert valid['transient_intervals']>0;break
assert valid is not None
print(json.dumps(dict(graph_cases=checked,graph_feasible=feasible,graph_rejected=checked-feasible,real_fixed_cover_profiles=16,real_feasible=len(real),real=real,alternative_saturated=alternative,moving_cover=moving,transient=valid,failures=0),indent=2,sort_keys=True))
