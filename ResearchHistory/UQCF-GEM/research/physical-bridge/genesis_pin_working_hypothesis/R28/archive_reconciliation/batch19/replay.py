"""Bounded coordinator replay of X54-X57; not original campaign or proof of arbitrary cycles."""
from itertools import combinations
from math import comb
import json
def mask(xs): return sum(1<<x for x in set(xs))
def cover(rows,k): return all(r&k for r in rows)
def footprints(n,k):return [mask(c) for c in combinations(range(n),k)]
def types(graph):return sorted((a,*sorted(e)) for a,edges in graph.items() for e in edges)
def full(g):return {a:g for a in range(4)}
def guard(m,Q):
    roles=[mask(q) for q in Q]; A=15
    for k in range(1,5):
        assert [p for p in footprints(m,k) if cover(roles,p)]==([A] if k==4 else [])
    for k in range(1,5):
        for J in combinations(range(4),k):
            edges={mask(q[1:]) for q in Q if q[0] in J}
            assert not any(cover(edges,mask(c)) for c in combinations(range(4,m),k))
def replay(m,graph,t,variant,mixed=False):
    Q=types(graph); guard(m,Q)
    u=(1,4,6);v=(2,5,7);b=(0,5,7);c=(3,4,6)
    assert u in Q and v in Q
    U=[q for q in Q if q[0]==3 and m-1 not in q[1:]]
    if variant==5:
        assert b in Q and c in Q
        U1=[q for q in Q if q[0] in [1,3] and not set(q[1:])&{4,6}]
        stages=[[v],U1,[b],[q for q in U if q not in U1]]
        stages.append([q for q in Q if not any(q in s for s in stages)])
        coverroles=[[0,1,2,3]]*2+[[0,2,4,6]]*2+[[m-1,0,1,2]]
    else:
        stages=[[v],U,[q for q in Q if q!=v and q not in U]]
        coverroles=[[0,1,2,3]]*2+[[m-1,0,1,2]]
    assert sorted(q for s in stages for q in s)==Q
    n={q:1+(i%2 if mixed else 0) for i,q in enumerate(Q)}
    padding={j:[] for j in range(m)};p=t*m
    if mixed:
        for j in range(m):
            for _ in range(j%3):
                padding[j].append(p);p+=1
    def supports(h):
        return {q:mask(x for j in q for x in padding[j]+[k*m+((j-1)%m if k<h else j) for k in range(t)]) for q in Q}
    A=supports(0);C=supports(t)
    roots=[(q,i) for q in Q for i in range(n[q])]
    cur={r:A[r[0]] for r in roots}
    pair=footprints(p,2); union=[A[q]|C[q] for q in Q]
    assert cover(union,mask([0,2])) and not any(cover(union,k) for k in footprints(p,1))
    toggles=0; boundary_fails=0; exceptional=[]
    for h in range(t):
        old=supports(h);new=supports(h+1)
        assert all(cur[r]==old[r[0]] for r in roots)
        assert not any(cover(old.values(),k) for k in footprints(p,3))
        assert not any(cover(new.values(),k) for k in footprints(p,3))
        assert [k for k in pair if cover([old[q]|new[q] for q in Q],k)]==[mask([h*m,h*m+2])]
        exceptional.append([h*m,h*m+2])
        misses=[sum(not(s&k) for s in cur.values()) for k in pair]
        for stage,role in zip(stages,coverroles):
            K=mask(h*m+j for j in role)
            assert cover(cur.values(),K)
            for q in stage:
                assert old[q]&K and new[q]&K
                for i in range(n[q]):
                    r=q,i;x=cur[r]
                    for bit in [1<<j for j in range(p) if (new[q]&~old[q])>>j&1]+[1<<j for j in range(p) if (old[q]&~new[q])>>j&1]:
                        y=x^bit
                        assert y.bit_count()>=old[q].bit_count() and y&K
                        for k,B in enumerate(pair):
                            misses[k]+=int(not(y&B))-int(not(x&B))
                        assert min(misses)>0
                        cur[r]=y;x=y;toggles+=1
            if variant==5 and stage==[b]:
                assert not cover(cur.values(),mask(h*m+j for j in [0,1,2,3]))
                assert not cover(cur.values(),mask(h*m+j for j in [m-1,0,1,2]))
                boundary_fails+=1
        assert all(cur[r]==new[r[0]] for r in roots)
        if h==0 and t>1:
            assert all(cur[r]!=A[r[0]] and cur[r]!=C[r[0]] for r in roots)
    assert toggles==sum(n[q]*(A[q]^C[q]).bit_count() for q in Q)
    H=sum(1 for q in Q for j in q if (j+1)%m in q)
    if not mixed:assert toggles==t*(6*len(Q)-2*H)
    if t==1 and not mixed:
        assert [k for k in footprints(p,4) if cover(A.values(),k)]==[15]
        assert [k for k in footprints(p,4) if cover(C.values(),k)]==[mask([m-1,0,1,2])]
    return dict(m=m,t=t,types=len(Q),roots=len(roots),labels=p,primitives=toggles,exceptional_pairs=exceptional,both_end_cover_failures=boundary_fails,cover_identities=len(set(tuple(x) for x in coverroles)),shared_edge_count=len(set.intersection(*(set(g) for g in graph.values()))))
out={}
for name,m,g,st,expected in [
    ('X54',10,full(list(combinations(range(4,10),2))),5,300),
    ('X55',14,full([(4,6),(5,7),(8,10),(9,12),(11,13)]),5,116),
    ('X56',16,{0:[(5,7),(8,10)],1:[(4,6),(9,12)],2:[(5,7),(11,14)],3:[(4,6),(13,15)]},5,46),
    ('X57',20,{0:[(8,10),(9,12)],1:[(4,6),(11,14)],2:[(5,7),(13,16)],3:[(15,18),(17,19)]},3,48)]:
    a=replay(m,g,1,st);assert a['primitives']==expected
    b=replay(m,g,2,st,True)
    out[name]=[a,b]
    if name=='X56':
        # X57 order on the same carrier, reversing the old boundary.
        alt=replay(m,g,1,3);assert alt['primitives']==expected
        out['X56_with_X57_order']=alt
    if name=='X57':
        assert all(not set(g[a])&set(g[b]) for a,b in combinations(g,2))
        # Explicit greedy union matching + anchor selection, as in X57.
        picked=[];used=set()
        for e in sorted(set.union(*(set(z) for z in g.values()))):
            if not used.intersection(e):picked.append(e);used.update(e)
        assert len(picked)>=3
        colors=[next(a for a in g if e in g[a]) for e in picked[:3]]
        p1,p2=next((i,j) for i,j in combinations(range(3),2) if colors[i]!=colors[j])
        assert not set(picked[p1])&set(picked[p2])
out['failures']=0
print(json.dumps(out,indent=2,sort_keys=True))
