"""Finite coordinator diagnostics of X36–X40. No rerun of A/J/K/L or historical campaigns."""
from itertools import combinations, permutations
from fractions import Fraction
from math import comb
from functools import lru_cache
import json
def mask(a): return sum(1<<i for i in a)
def bits(a): return [1<<i for i in range(a.bit_length()) if a>>i&1]
@lru_cache(None)
def sets(k,n): return tuple(mask(a) for a in combinations(range(k),n))
def hits(R,h):return all(r&h for r in R)
def cover(R,k,n):return next((h for h in sets(k,n) if hits(R,h)),None)
def check(R,fs,k,H):
    assert all(r.bit_count()>=f for r,f in zip(R,fs)) and hits(R,H)
    # Actual label incidence bitsets: no two labels hit every original root.
    L=[0]*k
    for i,r in enumerate(R):
        for b in bits(r): L[b.bit_length()-1]|=1<<i
    full=(1<<len(R))-1
    assert all(a|b!=full for a,b in combinations(L,2))
def roots(G,Q):
    return [sum(G[j] for j in q) if all(not (G[j]&G[l]) for j,l in combinations(q,2)) else union(G[j] for j in q) for q in Q]
def union(seq):
    x=0
    for s in seq:x|=s
    return x
def cells(m,t,edges,extra=()):
    A=[0]*m; C=[0]*m; ids={};k=0
    for i,j in sorted(edges):
        v=[]
        for _ in range(t+int((i,j) in extra)):
            b=1<<k;k+=1;A[i]|=b;C[j]|=b;v.append(b)
        ids[i,j]=v
    return A,C,ids,k
def representative(G,H):return union(g&-g for j,g in enumerate(G) if j in H)
def directed_cycle(G,C):
    m=len(G); E={(i,j):bits(G[i]&C[j]) for i in range(m) for j in range(m) if i!=j and G[i]&C[j]}
    def dfs(path):
        for j in range(m):
            if (path[-1],j) not in E:continue
            if j==path[0] and len(path)>1:return path
            if j not in path:
                p=dfs(path+[j])
                if p:return p
        return None
    for i in range(m):
        p=dfs([i])
        if p:return p,[E[a,b][0] for a,b in zip(p,p[1:]+p[:1])]
    return None
def next_partition(G,p,x):
    C=G[:]
    for j,a in enumerate(p):C[a]^=x[j];C[p[(j+1)%len(p)]]|=x[j]
    return C
def moves(R,C,fs,k,H,order=None,all_add=False):
    R=R[:];n=0; order=list(range(len(R))) if order is None else order
    phases=[[(i,b) for i in order for b in bits(C[i]&~R[i])]+[(i,b) for i in order for b in bits(R[i]&~C[i])]] if all_add else [[(i,b) for b in bits(C[i]&~R[i])+bits(R[i]&~C[i])] for i in order]
    for stage in phases:
        for i,b in stage:
            R[i]^=b;n+=1;check(R,fs,k,H)
    assert R==C
    return n
def lift(G,Q,p,x,fs,k,H,allow_fail=False):
    G=G[:];R=roots(G,Q);count=0;min_slack=min(r.bit_count()-f for r,f in zip(R,fs));l=len(p)
    stages=[(p[1],x[0],True)]
    for j in range(l-1,0,-1):
        stages.extend([(p[(j+1)%l],x[j],True),(p[(j+1)%l],x[(j+1)%l],False)])
    stages.append((p[1],x[1],False))
    for j,b,add in stages:
        old=G[:];G[j]^=b;N=roots(G,Q)
        upper=representative(old if add else G,H)
        for i in range(len(R)):
            for z in bits(R[i]^N[i]):
                R[i]^=z;count+=1
                slack=R[i].bit_count()-fs[i];min_slack=min(min_slack,slack)
                if slack<0 and allow_fail:return None,min_slack,count
                check(R,fs,k,upper)
        assert R==N
    return G,min_slack,count
def events(A,C,k):
    out=[]
    for h in sets(k,2):
        U=frozenset(i for i,r in enumerate(A) if not r&h);V=frozenset(i for i,r in enumerate(C) if not r&h)
        assert U and V
        if not U&V:out.append((U,V))
    return out
def score(E,p):
    D=set(p);pos={j:i for i,j in enumerate(p)};value=Fraction()
    for U,V in E:
        a=U-D;b=V-D
        if V&D:
            if a or min(pos[j] for j in V&D)<max(pos[j] for j in U):continue
            value+=1
        elif not a:value+=1
        else:value+=Fraction(1,comb(len(a)+len(b),len(a)))
    return value
def choose(E,n):
    p=[];initial=score(E,p);assert initial<1
    while len(p)<n:
        s=score(E,p);i=next(i for i in range(n) if i not in p and score(E,p+[i])<=s);p.append(i)
    assert score(E,p)==0
    return p,initial
def exact(G,Q,k,H):
    R=roots(G,Q);assert hits(R,representative(G,H)) and cover(R,k,3) is None
def unfinished(A,C,R):return sum(a!=r and c!=r for a,c,r in zip(A,C,R))
def repair(G,C,Q,fs,k,H,mode):
    A=roots(G,Q);dest=roots(C,Q);exact(G,Q,k,H);exact(C,Q,k,H);steps=0;cycles=[];after=None
    while G!=C:
        p,x=directed_cycle(G,C);N=next_partition(G,p,x)
        if mode=='lift':
            GG,slack,n=lift(G,Q,p,x,fs,k,H);assert GG==N;cycles.append([len(p),n,slack])
        else:
            R,S=roots(G,Q),roots(N,Q)
            if mode=='tri':
                assert len(p)<=3
                # every addition prefix contains old four cover, every deletion prefix new
                cur=R[:];n=0;pre=representative(G,H);post=representative(N,H)
                for add,upper in ((True,pre),(False,post)):
                    for i in range(len(R)):
                        for b in bits((S[i]&~R[i]) if add else (R[i]&~S[i])):
                            cur[i]^=b;n+=1;check(cur,fs,k,upper)
                    if add:assert cover(cur,k,3) is not None;expanded=unfinished(A,dest,cur)
                assert cur==S;cycles.append([len(p),n,expanded])
            else:
                E=events(R,S,k);order,phi=choose(E,len(R));upper=representative([g&h for g,h in zip(G,N)],H)
                n=moves(R,S,fs,k,upper,order);cycles.append([len(p),n,len(E),str(phi)])
        steps+=n;G=N
        if after is None:after=unfinished(A,dest,roots(G,Q))
    assert roots(G,Q)==dest and steps==sum((a^b).bit_count() for a,b in zip(A,dest))
    return dict(roots=len(Q),steps=steps,cycles=cycles,unfinished_after_first=after)
o={'scope':'finite coordinator checks of selected actual paths/controls; no inherited A/J/K/L or original campaign rerun'}
# X36: unequal floors, full cross-intersection; every whole-root order defeated at second boundary.
G,C,ids,k=cells(4,2,[(i,j) for i in range(4) for j in range(4)],[(0,1)])
Q=[(i,) for i in range(4)];fs=[8,8,7,6];A=G[:];D=C[:]
assert all(cover([D[i] if i in p[:2] else A[i] for i in range(4)],k,2) is not None for p in permutations(range(4)))
# first forced length-4 cycle, then destination-directed surplus transfer and cycles.
p=list(range(4));x=[ids[i,(i+1)%4][0] for i in p];G,_,n=lift(G,Q,p,x,fs,k,p);assert unfinished(A,D,G)==4
total=n;exchanges=1
while G!=C:
    direct=next(((i,j,bits(G[i]&C[j])[0]) for i in range(4) for j in range(4) if i!=j and G[i]&C[j] and G[i].bit_count()>fs[i]),None)
    if direct:
        i,j,b=direct;G[j]|=b;check(G,fs,k,representative(G,range(4)));G[i]^=b;check(G,fs,k,representative(G,range(4)));total+=2
    else:
        p,x=directed_cycle(G,C);G,_,n=lift(G,Q,p,x,fs,k,range(4));total+=n
    exchanges+=1
assert total==sum((a^b).bit_count() for a,b in zip(A,D))
o['X36']=dict(whole_orders_rejected=24,first_cycle_edits=8,unfinished_after_first=4,total_edits=total,exchanges=exchanges)
# X37: actual shared-role floor loss, saturation control all rotations; separate 8-root whole-order comparison.
G,C,ids,k=cells(6,1,[(i,j) for i in range(6) for j in range(6)])
Q=list(combinations(range(6),3));A=roots(G,Q);D=roots(C,Q);H=range(4);p=list(range(4));x=[ids[i,(i+1)%4][0] for i in p]
N,s,n=lift(G,Q,p,x,[17]*20,k,H);assert s==0
for i in range(4):
    _,s,_=lift(G,Q,p[i:]+p[:i],x[i:]+x[:i],[18]*20,k,H,True);assert s==-1
res=repair(G,C,Q,[17]*10+[16]*10,k,H,'lift');res.update(rotations_rejected=4,first_cycle_edits=n)
G,C,_,k=cells(4,1,[(i,j) for i in range(4) for j in range(4)])
Q=[(i,) for i in range(4)]+list(combinations(range(4),3));A=roots(G,Q);D=roots(C,Q);bad=0
for j in combinations(range(4),2):
    for r in range(16):
        R=[D[i] if i in j or i>=4 and r>>(i-4)&1 else A[i] for i in range(8)]
        assert cover(R,k,2) is not None;bad+=1
res['all_order_boundary_classes_rejected']=bad;res['eight_root_repair']=repair(G,C,Q,[4]*4+[11]*4,k,H,'lift');o['X37']=res
# X38: triangle ownership only, add all before delete all; full original union violates lower bound.
o['X38']=[]
for t in (1,2):
    edges=[(i,i) for i in range(6)]+[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)]
    G,C,_,k=cells(6,t,edges);Q=list(combinations(range(6),3));A=roots(G,Q);D=roots(C,Q)
    assert cover([a|b for a,b in zip(A,D)],k,2)
    res=repair(G,C,Q,[6*t]*20,k,range(4),'tri')
    assert res['cycles'][0][2]==18
    res['t']=t;o['X38'].append(res)
# X39/X40: actual conditional means and direct stable diagonal upper cover at saturated floors.
for kind in ('X39','X40'):
    o[kind]=[]
    for m,t in ((5,2),(6,2),(8,1)):
        G,C,_,k=cells(m,t,[(i,i) for i in range(m)]+[(i,(i+1)%m) for i in range(m)])
        if kind=='X39':
            Q=[tuple(i for i in range(m) if i not in s) for s in combinations(range(m),3)]
        else:
            d=1 if m==5 else m-3;Q=[(0,)]+[tuple(i for i in range(1,m) if i not in s) for s in combinations(range(1,m),2) for _ in range(d)]
        A=roots(G,Q);D=roots(C,Q);rho=min(sum(not set(s)&set(q) for q in Q) for s in combinations(range(m),2))
        assert comb(2*rho,rho)>m*(m-3)//2 and cover([a|b for a,b in zip(A,D)],k,2)
        r=repair(G,C,Q,[a.bit_count() for a in A],k,range(4),'conditional')
        assert all(c[0]==m and c[2]<=m*(m-3)//2 for c in r['cycles'])
        if t>1:assert r['unfinished_after_first']==len(Q)
        r.update(m=m,t=t,rho=rho,bound=str(Fraction(m*(m-3)//2,comb(2*rho,rho))));o[kind].append(r)
# Batch 26 reviewer extra rejecting control: exact endpoints, but an inside-T addition loses the last pair witness.
A=[1,2,4,8,1];C=[1,4,8,2,2]
assert cover(A,4,3) is None and cover(C,4,3) is None
R=[1,2,4,2,2];assert cover(R,4,2) is None
R[2]|=2;assert cover(R,4,2)==3
o['batch26_review_extra_rejecting_control']={'endpoints_tau':4,'patched_tau':2,'cover':[1,2]}
print(json.dumps(o,sort_keys=True,indent=2))
