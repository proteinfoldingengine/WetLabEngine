"""Bounded coordinator replay of X58-X61; not original execution or universal proof."""
from itertools import combinations, permutations
import json

def mask(v): return sum(1<<x for x in set(v))
def sets(n,k): return [mask(q) for q in combinations(range(n),k)]
def hits(rows,k): return all(x&k for x in rows)
def union_pairs(old,new,pairs): return [k for k in pairs if hits([a|b for a,b in zip(old,new)],k)]
def cycle(m,seq):
    pi=list(range(m))
    for a,b in zip(seq,seq[1:]+seq[:1]): pi[a]=b
    return pi

def run(old,new,p,batches,covers,floors):
    assert sorted(i for B in batches for i in B)==list(range(len(old)))
    cur=old[:]; pairs=sets(p,2); misses=[sum(not(x&k) for x in cur) for k in pairs]
    assert min(misses)>0
    n=0
    for B,(left,right) in zip(batches,covers):
        assert hits(cur,left) and hits([new[i] if i in B else v for i,v in enumerate(cur)],right)
        for add,K in [(True,left),(False,right)]:
            assert hits(cur,K)
            for i in B:
                diff=(new[i]&~old[i]) if add else (old[i]&~new[i])
                while diff:
                    bit=diff&-diff;diff^=bit
                    x=cur[i];y=x^bit
                    assert bool(x&bit)!=add and y&K and y.bit_count()>=floors[i] and not y&~(old[i]|new[i])
                    for j,k in enumerate(pairs):
                        misses[j]+=int(not(y&k))-int(not(x&k))
                    assert min(misses)>0
                    cur[i]=y;n+=1
    assert cur==new and n==sum((a^b).bit_count() for a,b in zip(old,new))
    return n

def private(m): return {0:[(8,10),(9,12)],1:[(4,6),(11,14)],2:[(5,7),(13,16)],3:[(15,18),(17,m-1)]}
def colored(m,pi,t=1,copy=False,graph=None,inactive=False):
    g=private(m) if graph is None else graph
    Q=[(a,*e) for a in range(4) for e in g[a]]
    # All nonempty unions of color graphs really have cover number > |J|.
    for k in range(1,5):
        for J in combinations(range(4),k):
            edges=[mask(e) for a in J for e in g[a]]
            assert not any(hits(edges,mask(c)) for c in combinations(range(4,m),k))
    roots=[q for i,q in enumerate(Q) for _ in range(1+(i%2 if copy else 0))]
    inv=[pi.index(j) for j in range(m)]
    pad={j:[] for j in range(m)};p=t*m
    if copy:
        for j in range(m):
            for _ in range(j%3): pad[j].append(p);p+=1
    def support(h):
        return [mask(x for j in q for x in pad[j]+[k*m+(inv[j] if k<h else j) for k in range(t)]) for q in roots]
    E=[set(s) for s in combinations(range(4),2) if set(s)|{pi[j] for j in s}==set(range(4))]
    oldall=support(0);newall=support(t);total=0;identities=[];exceptions=[]
    for h in range(t):
        old,new=support(h),support(h+1)
        K0=mask(h*m+a for a in range(4));K1=mask(h*m+inv[a] for a in range(4))
        ex=union_pairs(old,new,sets(p,2))
        assert sorted(ex)==sorted(mask(h*m+a for a in s) for s in E)
        if set(pi[:4])==set(range(4)) or inactive:
            seeds=[]
            if E:
                T=next(set(s) for k in range(1,5) for s in combinations(range(4),k) if all(set(s)&e for e in E))
                seeds=[next(i for i,q in enumerate(roots) if q[0]==a) for a in sorted(T)]
            B=[[i] for i in seeds+[i for i in range(len(roots)) if i not in seeds]]
            if inactive:
                k=(h+1)%t; K=mask(k*m+(inv[a] if k<h else a) for a in range(4))
            else:K=K0;assert K0==K1
            C=[(K,K)]*len(B)
        elif not E:
            B=[list(range(len(roots)))];C=[(K0,K1)]
        else:
            common=set.intersection(*E);assert len(E)<=2 and common
            s=min(common);Ks=mask([h*m+a for a in range(4) if a!=s]+[h*m+inv[s]])
            B=[[i for i,q in enumerate(roots) if q[0]==s],[i for i,q in enumerate(roots) if q[0]!=s]]
            C=[(K0,Ks),(Ks,K1)]
        total+=run(old,new,p,B,C,[r.bit_count() if not copy or i%2 else max(1,r.bit_count()-1) for i,r in enumerate(old)])
        assert not any(hits(old,k) or hits(new,k) for k in sets(p,3))
        identities.append(len(set(k for pair in C for k in pair)));exceptions.append(len(ex))
    assert total==sum((a^b).bit_count() for a,b in zip(oldall,newall))
    if t==1 and not copy:
        assert [k for k in sets(p,4) if hits(oldall,k)]==[15]
        assert [k for k in sets(p,4) if hits(newall,k)]==[mask(inv[:4])]
    return dict(m=m,t=t,roots=len(roots),primitives=total,exceptional_pairs=exceptions,cover_identities_per_column=identities)

def x61(m,copy):
    K0={0,1,2,3};M={0,2,5,7};L={0,1,4,5};K2={m-1,0,1,2}
    J=[set(s) for s in combinations(range(m),4) if set(s) not in (K0,M)]
    J=[j for i,j in enumerate(J) for _ in range(1+(i%2 if copy else 0))]
    old=[mask(set(range(m))-j) for j in J]
    new=[mask(set(range(m))-{(s-1)%m for s in j}) for j in J]
    B1=[i for i,j in enumerate(J) if j in (L,{1,2,3,4},{1,3,4,6})]
    B2=[i for i,j in enumerate(J) if j in (K2,{1,2,5,6})]
    B3=[i for i in range(len(J)) if i not in B1+B2]
    assert all(a!=b for a,b in zip(old,new))
    assert [k for k in sets(m,4) if hits(old,k)]==[mask(K0),mask(M)]
    assert set(k for k in sets(m,4) if hits(new,k))=={mask(K2),mask((s-1)%m for s in M)}
    assert not any(hits(old,k) or hits(new,k) for k in sets(m,3))
    assert union_pairs(old,new,sets(m,2))==[mask([0,2])]
    n=run(old,new,m,[B1,B2,B3],[(mask(K0),mask(L)),(mask(L),mask(K2)),(mask(K2),mask(K2))],[m-4-(i%2 if copy else 0) for i in range(len(J))])
    return dict(m=m,roots=len(J),copies=copy,primitives=n,exceptional_pairs=1,batches=[len(B1),len(B2),len(B3)])

out={}
out['X58_all_24_anchor_permutations']=[colored(20,list(a)+list(range(4,20))) for a in permutations(range(4))]
pi=cycle(20,[0,1]);pi[2],pi[3]=3,2
out['X58_four_obligations']=colored(20,pi,2,True)
assert any(x['primitives']==16 and x['exceptional_pairs']==[4] for x in out['X58_all_24_anchor_permutations'])
for seq,exp in [([0,4],None),([0,1,2,3,4,5],20)]:
    a=colored(20,cycle(20,seq));out['X59_'+str(seq)]=a
    if exp:assert a['primitives']==exp
    out['X59_inactive_'+str(seq)]=colored(20,cycle(20,seq),2,True,inactive=True)
pi=cycle(20,[0,1]);pi2=cycle(20,[2,3,4,5]);pi[2:6]=pi2[2:6]
a=colored(20,pi);assert a['primitives']==18;out['X59_two_exceptions']=a
for m in (24,25,28):
    seq=[0,2,19]+[i for i in range(4,m) if i not in (19,20,21,22)]+[21,1,3,20,22]
    pi=cycle(m,seq);assert not set(range(4))&set(pi[:4])&{pi.index(a) for a in range(4)}
    g=private(m);Q=[(a,*e) for a in range(4) for e in g[a]];inv=[pi.index(j) for j in range(m)]
    K0=15;K1=mask(inv[:4]);D=mask([0,1])
    old=[mask(q) for q in Q]; new=[mask(inv[j] for j in q) for q in Q]
    assert union_pairs(old,new,sets(m,2))==[D]
    assert not any(hits([a|b for a,b in zip(old,new)],k) for k in sets(m,1))
    bad=[new[i] if q[0] in (2,3) else old[i] for i,q in enumerate(Q)]
    assert hits(bad,D) # earlier strict boundary fails, not native disconnection
    # Every union-covered root sees D whenever both endpoint covers hit.
    for q in Q:
        union=mask(q)|mask(inv[j] for j in q)
        assert (union&(K0 if q[0] in (0,1) else K1))&~D==0
    a=colored(m,pi);assert a['cover_identities_per_column']==[3];out['X60_m'+str(m)]=a
out['X60_copies_padding']=colored(24,cycle(24,[0,2,19]+[i for i in range(4,24) if i not in (19,20,21,22)]+[21,1,3,20,22]),2,True)
out['X61']=[x61(m,copy) for m,copy in [(9,False),(10,True),(12,False)]]
out['failures']=0
print(json.dumps(out,sort_keys=True,indent=2))
