"""Capacity route theorem: construct Euler paths and compare independent BFS and stock."""
from pathlib import Path
from itertools import permutations
import json, subprocess,sys
d=Path(sys.argv[1]).resolve()
expected={'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
          'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
          'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}
for n,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(d/n)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import element
from verifier import item,verify_record

from itertools import product
from collections import defaultdict, Counter, deque
from model import Path
from mechanisms import result
from verifier import _basic_verify_record

def graph(a,b,cap):
    edges=[(v,u,j) for j,(u,v) in enumerate(zip(a,b)) if u!=v]
    edges_at=defaultdict(set)
    for u,v,_ in edges:
        edges_at[u].add(v); edges_at[v].add(u)
    seen=set(); comps=[]
    for i in sorted(edges_at):
        if i in seen:continue
        work=[i];seen.add(i)
        for u in work:
            for v in sorted(edges_at[u]-seen):
                seen.add(v);work.append(v)
        C=set(work);comps.append((C,[e for e in edges if e[0] in C]))
    return edges,comps

def trail(edges,start):
    by=defaultdict(list)
    for e in edges:by[e[0]].append(e)
    stack=[(start,None)];reverse=[]
    while stack:
        u,e=stack[-1]
        if by[u]:
            q=by[u].pop();stack.append((q[1],q))
        else:
            stack.pop()
            if e is not None:reverse.append(e)
    path=reverse[::-1]
    assert len(path)==len(edges)
    assert not path or path[0][0]==start
    assert all(a[1]==b[0] for a,b in zip(path,path[1:]))
    return path

def construct(a,b,cap):
    edges,components=graph(a,b,cap)
    initial=[c-a.count(i) for i,c in enumerate(cap)]
    final=[c-b.count(i) for i,c in enumerate(cap)]
    x=list(a);seq=[];hub=len(cap)
    def move(j,old,dest):
        assert x[j]==old and old!=dest and x.count(dest)<cap[dest]
        x[j]=dest;seq.append((j,old,dest))
    def opencomp(C):
        return any(initial[i] for i in C)
    closed=0
    for C,E in sorted(components,key=lambda v:not opencomp(v[0])):
        if opencomp(C):
            virtual=[(hub,i,None) for i in C for _ in range(initial[i])]
            virtual += [(i,hub,None) for i in C for _ in range(final[i])]
            for u,v,j in trail(E+virtual,hub):
                if j is not None:move(j,v,u)
        else:
            assert not any(final[i] for i in C)
            outside=next(i for i,c in enumerate(cap) if x.count(i)<c)
            assert outside not in C
            (dest,old,j),*rest=E
            move(j,old,outside)
            for v,u,l in trail(rest,old):move(l,u,v)
            move(j,outside,dest);closed+=1
    assert tuple(x)==b and len(seq)==len(edges)+closed
    return len(seq)

def bfs(a,cap):
    Q=deque([a]);ds={a:0}
    while Q:
        x=Q.popleft()
        vacancy=[i for i,c in enumerate(cap) if x.count(i)<c]
        for j,u in enumerate(x):
            for v in vacancy:
                if u==v:continue
                y=x[:j]+(v,)+x[j+1:]
                if y not in ds:ds[y]=ds[x]+1;Q.append(y)
    return ds

blocks=[]
for cap,n in (((1,2,2),4),((1,2,2),3),((2,2,2),4),((1,1,2,2),4),
              ((2,2,2,2),4),((1,1,1,1,1),3)):
    states=[s for s in product(range(len(cap)),repeat=n)
            if all(s.count(i)<=c for i,c in enumerate(cap))]
    for a in states:
        ds=bfs(a,cap)
        for b in states:
            assert ds[b]==construct(a,b,cap)
    blocks.append(dict(capacities=cap,symbols=n,ordered_pairs=len(states)**2,
                       vacancies=sum(cap)-n))
assert sum(v['ordered_pairs'] for v in blocks)==59760

T=[[0],[1,2],[3]]; S=[[[1],[0,2],[3]],[[1],[0],[2,3]]]
hist=[Counter(),Counter()];visits=set()
for phi in permutations(range(4)):
    rec=lambda rows:[sorted(phi[x] for x in v) for v in rows]
    for a,start in enumerate(S):
        c=item('M2','element',4,[0,0,0],None,rec(start),dict(target=rec(T)),
               capacities=[1,2,2],representation='blocks')
        r=element(c);assert not (errors:=verify_record(c,r)),errors
        hist[a][len(r['events'])]+=1
        if a==0:
            repeated=[j for j in range(4) if sum(e['label']==phi[j] for e in r['events'])==2]
            assert len(repeated)==1
            visits.add(repeated[0])
assert hist==[{3:24},{3:16,4:8}] and visits=={0,1}

# A valid optimum arm-A route starting by buffering 0, not the stock priority.
c=item('M2','element',4,[0,0,0],None,S[0],dict(target=T),
       capacities=[1,2,2],representation='blocks')
route=Path(S[0]); events=[]
for j,u,v in [(0,1,2),(1,0,1),(0,2,0)]:
    begin=len(route.vertices)-1
    route.toggle(v,j,True);route.toggle(u,j,False)
    events.append(dict(kind='element_transfer',start=begin,end=begin+2,label=j,source=u,target=v))
alt=result(c,route.vertices,events=events)
assert not _basic_verify_record(c,alt)
negative=verify_record(c,alt)
assert 'nonprescribed element placement' in negative

print(json.dumps(dict(blocks=blocks,stock_hist=hist,stock_repeated_named_roles=sorted(visits),
                      capacity_valid_negative_for_exact_stock=negative),sort_keys=True))
