"""Independent retrospective census for the original v16.32 bounded domain.

Python 3.10+ standard library. The historical campaigns and code are not run.
Build unlabelled rooted shapes via Pruefer decoding. Enumerate actual prefix
subviews between indexed endpoints. Use every reachable square to construct
the graph, then measure each normalized component on actual projected states.
No event occurrence or deletion mask enters a signature. Event labels index
the value coordinates identically for all states in a fixed interval.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb
import json

if not __debug__:raise RuntimeError("Assertions required")

def shapes(n):
    if n==1:
        yield (-1,)
        return
    seen=set()
    for word in product(range(n),repeat=n-2):
        adj=[set() for _ in range(n)]
        live=set(range(n))
        for i,v in enumerate(word):
            leaf=min(live-set(word[i:]))
            adj[leaf].add(v);adj[v].add(leaf)
            live.remove(leaf)
        a,b=live
        adj[a].add(b);adj[b].add(a)
        p=[-1]*n
        def visit(v,u):
            p[v]=u
            return tuple(sorted(visit(w,v) for w in adj[v] if w!=u))
        code=visit(0,-1)
        if code not in seen:
            seen.add(code)
            yield tuple(p)

def legal_views(p):
    return tuple(frozenset((0,*r)) for k in range(len(p))
                 for r in combinations(range(1,len(p)),k)
                 if all(p[v]==0 or p[v] in r for v in r))

def intervals(p):
    root=frozenset(range(len(p)))
    legal=legal_views(p)
    pool={a:[b for b in legal if b<=a] for a in legal}
    for k in range(1,min(4,len(legal))+1):
        for Y in combinations(legal,k):
            if frozenset().union(*Y)!=root: continue
            for Z in product(*(pool[a] for a in Y)):
                if sum(len(a-b) for a,b in zip(Y,Z))>5: continue
                if frozenset().union(*Z)==root:
                    yield Y,Z

@lru_cache(None)
def profile(p,V):
    child=[frozenset(w for w,v in enumerate(p) if v==u) for u in range(len(p))]
    # Empty subfamily covers leaves. The union is unchanged throughout.
    unions=[frozenset().union(*A) for k in range(len(V)+1)
            for A in combinations(V,k)]
    counts=[k for k in range(len(V)+1) for _ in combinations(V,k)]
    return tuple(next(k for k,A in zip(counts,unions) if kids<=A) for kids in child)

def decompose(p,Y,Z):
    full=frozenset(range(len(p)))
    legal=legal_views(p)
    assert len(Y)==len(Z) and 1<=len(Y)<=4 and len(set(Y))==len(Y)
    assert all(a in legal and b in legal and b<=a for a,b in zip(Y,Z))
    assert frozenset().union(*Y)==frozenset().union(*Z)==full
    E=frozenset((i,v) for i,(a,b) in enumerate(zip(Y,Z)) for v in a-b)
    assert len(E)<=5
    T={}; legal_states={}
    for V in product(*[[c for c in legal if b<=c<=a] for a,b in zip(Y,Z)]):
        S=frozenset((i,v) for i,(a,c) in enumerate(zip(Y,V)) for v in a-c)
        assert S not in T
        T[S]=profile(p,V); legal_states[S]=V
    # Independent coverage test for actual ideals, using only child-before-parent.
    preds={e:frozenset(f for f in E if f[0]==e[0] and p[f[1]]==e[1]) for e in E}
    assert set(T)=={frozenset(A) for k in range(len(E)+1) for A in combinations(E,k)
                    if all(preds[e].issubset(A) for e in A)}
    base=T[frozenset()]
    parents=defaultdict(set)
    for e in E: parents[p[e[1]]].add(e)
    edges={e:set() for e in E}
    for S,t in T.items():
        enabled=[e for e in E-S if S|{e} in T]
        for e,f in combinations(enabled,2):
            A,B,C=T[S|{e}],T[S|{f}],T[S|{e,f}]
            for v in range(len(p)):
                if C[v]-A[v]-B[v]+t[v]:
                    assert p[e[1]]==p[f[1]]==v
                    edges[e].add(f);edges[f].add(e)
    # Record the local truth tables at all actually attainable projections.
    tables=defaultdict(dict)
    for v,F in parents.items():
        for S,t in T.items():
            key=S&F
            assert tables[v].setdefault(key,t[v])==t[v]
        assert len(tables[v])==2**len(F)
    components=[];todo=set(E)
    while todo:
        seed=min(todo); stack=[seed]; C=set()
        while stack:
            e=stack.pop()
            if e not in C:
                C.add(e)
                stack.extend(edges[e]-C)
        v=p[seed[1]]
        assert C<=parents[v]
        todo-=C
        components.append((v,frozenset(C)))
    by_tau=defaultdict(Counter)
    states=[]
    for S,t in T.items():
        # All other local components are absent when evaluating g_C. F(v,empty)
        # is the fixed baseline, and every local projection is realized above.
        g=tuple(tables[v][S&C]-base[v] for v,C in components)
        reconstructed=list(base)
        for (v,C),val in zip(components,g): reconstructed[v]+=val
        assert tuple(reconstructed)==t
        h=max(1,*t)
        by_tau[t][(h,g)]+=1
        states.append((legal_states[S],t,h,g))
    return components,by_tau,states

def summary(groups):
    sizes=[sum(gs.values()) for gs in groups.values()]
    sizes2=[s for gs in groups.values() for s in gs.values()]
    states=sum(sizes)
    assert states==sum(sizes2)
    return dict(intervals=1,states=states,
                tau_classes=len(sizes),component_classes=len(sizes2),
                tau_excess=states-len(sizes),component_excess=states-len(sizes2),
                recovered_classes=len(sizes2)-len(sizes),
                intervals_with_split=int(len(sizes)<len(sizes2)),
                split_tau_classes=sum(len(gs)>1 for gs in groups.values()),
                states_in_split_classes=sum(sum(gs.values()) for gs in groups.values() if len(gs)>1),
                intervals_with_tau_collision=int(len(sizes)<states),
                intervals_with_component_collision=int(len(sizes2)<states),
                intervals_restored_to_injective=int(len(sizes)<states==len(sizes2)),
                tau_colliding_pairs=sum(comb(s,2) for s in sizes),
                component_colliding_pairs=sum(comb(s,2) for s in sizes2))

def control(n,Y,Z):
    p=(-1,)+(0,)*(n-1)
    Y=tuple(map(frozenset,Y)); Z=tuple(map(frozenset,Z))
    cs,gs,states=decompose(p,Y,Z)
    return dict(parents=p,initial=list(map(sorted,Y)),final=list(map(sorted,Z)),
                components=[dict(parent=v,events=sorted(C)) for v,C in cs],
                states=[dict(views=list(map(sorted,V)),tau=t,h=h,g=g) for V,t,h,g in states],
                counts=summary(gs))

def run():
    stats=Counter()
    breakdown=defaultdict(Counter)
    old=Counter(); new=Counter(); splits=[]
    for n in range(1,5):
        trees=list(shapes(n))
        assert len(trees)==(1,1,2,4)[n-1]
        for p in trees:
            for Y,Z in intervals(p):
                cs,gs,states=decompose(p,Y,Z)
                row=summary(gs)
                if row['intervals_with_split']:
                    splits.append(dict(parents=p,initial=list(map(sorted,Y)),final=list(map(sorted,Z)),
                        components=[dict(parent=v,events=sorted(C)) for v,C in cs],
                        states=[dict(views=list(map(sorted,V)),tau=t,h=h,g=g) for V,t,h,g in states],
                        counts=row))
                stats.update(row)
                breakdown[n,len(Y),sum(len(C) for v,C in cs)].update(row)
                old.update(sum(vals.values()) for vals in gs.values())
                new.update(k for vals in gs.values() for k in vals.values())
    assert [stats[k] for k in ('intervals','states','tau_excess')]==[4397,36178,28937]
    assert sum((x-1)*n for x,n in old.items())==stats['tau_excess']
    assert sum((x-1)*n for x,n in new.items())==stats['component_excess']
    assert stats['component_excess']<stats['tau_excess']
    witness=control(3,[[0,1],[0,1,2]],[[0],[0,1,2]])
    assert witness['counts']['component_excess']==1 and all(r['g']==(0,) for r in witness['states'])
    split=control(4,[[0,1,2,3],[0,1],[0,2]],[[0,3],[0,1],[0,2]])
    assert split['counts']['tau_excess']==1 and split['counts']['component_excess']==0
    assert sorted(r['g'] for r in split['states'] if r['tau'][0]==2)==[(0,1),(1,0)]
    cubic=control(4,[[0,1,2,3],[0,1],[0,2],[0,3]],[[0],[0,1],[0,2],[0,3]])
    assert len(cubic['components'])==1 and cubic['counts']['recovered_classes']==0
    return dict(scope="Within-interval comparisons, 1-4 vertices, 1-4 distinct initial prefix views, 0-5 removals, final views may repeat. Intervals counted once.",
                convention="Excess is the sum of class size minus one. Pair counts instead use unordered pairs. Components have fixed labels and are evaluated with zero baseline. Order relations are fixed per interval.",
                totals=dict(stats),class_sizes=dict(tau=dict(sorted(old.items())),components=dict(sorted(new.items()))),
                by_size=[dict(vertices=n,views=k,removals=m,**r) for (n,k,m),r in sorted(breakdown.items())],
                split_intervals=splits,
                controls=dict(archived_collision=witness,separated=split,all_background_cubic=cubic))

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
