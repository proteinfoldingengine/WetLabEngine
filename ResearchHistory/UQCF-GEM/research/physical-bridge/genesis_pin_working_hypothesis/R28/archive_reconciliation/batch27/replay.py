"""Bounded retrospective diagnostics of X31–X35, not original campaigns or inherited A/M execution."""
from itertools import combinations,product,permutations
from collections import Counter
from fractions import Fraction as F
from math import comb,ceil
import json
def masks(k,n):return [sum(1<<i for i in c) for c in combinations(range(k),n)]
def bits(a):return [1<<i for i in range(a.bit_length()) if a>>i&1]
def hits(R,h):return all(r&h for r in R)
def exact(R,k,H):assert hits(R,H) and all(not hits(R,h) for h in masks(k,3))
def guard(R,k):return all(not hits(R,p) for p in masks(k,2))
def tau3(R,k):return guard(R,k) and any(hits(R,h) for h in masks(k,3))
def phase(A,C,fs,k,order,H=None):
    R=A[:];steps=0
    for i in order:
        for b in bits(C[i]&~R[i])+bits(R[i]&~C[i]):
            R[i]^=b;steps+=1
            assert R[i].bit_count()>=fs[i] and guard(R,k)
            if H is not None:assert hits(R,H)
    return R,steps
def binary(m,t,d):
    k=(1<<m)-1;P=(1<<k)-1
    B={tuple(sorted((a,b,c,a^b^c))) for a,b,c in combinations(range(k+1),3)}
    L=[sum(1<<(i-1) for i in block) for block in sorted(B) if 0 not in block]
    H=[sum(1<<(i-1) for i in block if i) for block in sorted(B) if 0 in block]
    for b in L[:t]:H.extend(sum(x) for x in combinations(bits(b),3))
    L=L[t:];H+=H[:d] if d<=len(H) else [H[0]]*d
    R=[P^b for b in L+H];four=sum(1<<(i-1) for i in (1,2,3,4))
    count=Counter(sum(x) for b in L+H for x in combinations(bits(b),3))
    assert len(count)==comb(k,3) and sum(count.values())-len(count)==d and all(r&four for r in R)
    low=Counter(sum(x) for b in L for x in combinations(bits(b),2))
    high=Counter(sum(x) for b in H for x in combinations(bits(b),2))
    return k,L,H,R,low,high
def bc(n,j):return comb(n,j) if 0<=j<=n else 0
def placement(W,ell,p):
    def score(D):
        s=len(D);return sum((F(bc(ell-s-len(w-D),p-s-len(w-D)),bc(ell-s,p-s)) for w in W),F())
    D=set();initial=score(D);assert initial<1
    for _ in range(p):
        cur=score(D);j=next(j for j in range(ell) if j not in D and score(D|{j})<=cur);D.add(j)
    assert score(D)==0 and all(w-D for w in W)
    return sorted(D),initial
def witnesses(R,k):
    return [{i for i,r in enumerate(R) if not r&K} for K in masks(k,2)]
def events(A,C,k):
    U=witnesses(A,k);V=witnesses(C,k);assert all(U) and all(V)
    return [(u,v) for u,v in zip(U,V) if not u&v]
def conditional(E,prefix):
    D=set(prefix);pos={j:i for i,j in enumerate(prefix)};z=F()
    for u,v in E:
        up=u&D;vp=v&D
        if vp:
            if u-D or (up and min(pos[i] for i in vp)<max(pos[i] for i in up)):continue
            z+=1
        elif not u-D:z+=1
        else:z+=F(1,comb(len(u-D)+len(v-D),len(u-D)))
    return z
def greedy(E,indices,prefix=()):
    order=list(prefix);remaining=set(indices)-set(order);assert conditional(E,order)<1
    while remaining:
        cur=conditional(E,order);j=next(j for j in sorted(remaining) if conditional(E,order+[j])<=cur)
        order.append(j);remaining.remove(j)
    assert conditional(E,order)==0
    return order
def match_triples(k):
    T=masks(k,3);right={}
    def aug(i,seen):
        for j,b in enumerate(T):
            if T[i]&b or j in seen:continue
            seen.add(j)
            if j not in right or aug(right[j],seen):right[j]=i;return True
        return False
    for i in range(len(T)):assert aug(i,set())
    pi=[None]*len(T)
    for j,i in right.items():pi[i]=T[j]
    assert len(set(pi))==len(T) and all(not a&b for a,b in zip(T,pi))
    return T,pi
out={"scope":"bounded coordinator checks; lower paths only except explicit common four-cover cases; A/M and original campaigns not rerun"}
# General multi-patch witness handover with actual original slots.
A=[1]*3+[2]*3+[4]*3+[8,8];C=[2,4,1,2,4,1,1,2,4,1,8];fs=[1]*len(A);J=[0,1]
exact(A,4,15);exact(C,4,15);assert min(map(len,witnesses(A[:9],4)))==3 and guard([C[i] for i in [9,10]+J],4)
R,n=phase(A,C,fs,4,[9,10]+J+list(range(2,9)),15);assert R==C
x31={"literal_patch":n,"constructors":[]}
for m,t,d in [(5,0,2),(5,1,1),(6,0,5),(6,2,3)]:
    k,L,H,R,lo,hi=binary(m,t,d);assert 12*t+8*d<k-3
    lm=min(lo[p] for p in masks(k,2));assert lm>=d+1
    if d>=2:assert (H[-d]|H[-d+1]).bit_count()>=5 and all(b.bit_count()<=4 for b in L+H)
    x31["constructors"].append([m,t,d,len(L),len(H),lm])
out["X31"]=x31
# Exact conditional placement, with rho=p and a bad subset, then legal full lower path.
A=[1,1,2,2,4,4,8,8];C=[2,4,1,1,2,4,1,8];exact(A,4,15);exact(C,4,15)
W=witnesses(A[:6],4);J,v=placement(W,6,2);assert all(w-{0,1} for w in W)==False
dest=[None]*6
for j,x in zip(J,[C[0],C[1]]):dest[j]=x
for j,x in zip([j for j in range(6) if j not in J],C[2:6]):dest[j]=x
Cprime=dest+C[6:];assert guard([Cprime[i] for i in J+[6,7]],4);exact(Cprime,4,15)
R,n=phase(A,Cprime,[1]*8,4,[6,7]+J+[j for j in range(6) if j not in J],15);assert R==Cprime
x32={"selected":J,"phi":str(v),"lower_moves":n,"rho_equals_p":True,"bad_subset":[0,1],"constructors":[]}
for m in (5,6,7):
    k=(1<<m)-1;d=(k-7)//6
    # Larger m checked closed-form inequalities only; construct first two.
    ell=k*(k-1)*(k-3)//24;rho=ceil((k-3-6*d)/2)
    assert rho>=1 and comb(k,2)*d**rho<ell**rho and 8*d>=k-3
    if m<7:
        _,L,H,R,lo,hi=binary(m,0,d);assert len(L)==ell and min(lo[p] for p in masks(k,2))>=rho
    x32["constructors"].append([m,d,rho,ell,m<7])
out["X32"]=x32
# X33: actual grade half-counts and compatible disjoint placement; exact source/destination.
k,L,H,A,lo,hi=binary(4,0,15);N=len(L);C=A[:N][::-1]+A[N:][::-1];fs=[k-4]*N+[k-3]*len(H)
grades=[list(range(N)),list(range(N,len(A)))];bounds=[len(g)*(k-fs[g[0]])//(len(g)//2+1) for g in grades];assert sum(bounds)<k
def good(R):return next(x for x in bits((1<<k)-1) if all(sum(not R[i]&x for i in g)<=len(g)//2 for g in grades))
x,y=good(A),good(C);I={i for i,r in enumerate(A) if not r&x};J=set();D=[None]*len(C)
for g in grades:
    old=[i for i in g if i in I];new=[i for i in g if not C[i]&y]
    placement_slots=[i for i in g if i not in I][:len(new)];assert len(placement_slots)==len(new)
    J.update(placement_slots)
    for i,j in zip(placement_slots,new):D[i]=C[j]
    for i,j in zip([i for i in g if D[i] is None],[i for i in g if i not in new]):D[i]=C[j]
assert I.isdisjoint(J) and guard([A[i] for i in I],k) and guard([D[i] for i in J],k)
R,n=phase(A,D,fs,k,sorted(J)+sorted(set(range(len(A)))-J));assert R==D
out["X33"]={"bounds":bounds,"carrier":[k,N,len(H)],"guard_sizes":[len(I),len(J)],"lower_moves":n,"all_counts_bound_excluded_before":6*15>k-3}
# X34: construct disjoint triple match, critical prefix, exact conditional continuation.
x34=[]
for k in (8,9):
    T,pi=match_triples(k);P=(1<<k)-1;N=len(T);t=7;s=56;A=[t]+[P^q for q in T]+[P^t]*(N+1);C=[s]+[P^q for q in pi]+[P^s]*(N+1);fs=[3]+[k-3]*(2*N+1)
    exact(A,k,15);exact(C,k,56|1)
    assert all(a|c==P for a,c in zip(A[1:],C[1:]))
    assert hits([a|c for a,c in zip(A,C)],1)
    E=events(A,C,k);initial=conditional(E,[]);assert initial<1
    K=1|8;u=2;b=1+pi.index(K|u);U=[i+1 for i,q in enumerate(T) if q&K==K];assert b not in U
    prefix=[b]+U;R,n=phase(A,C,fs,k,prefix);assert tau3(R,k) and hits([R[i] for i in range(len(R)) if i not in prefix],K)
    assert hits([R[i] for i in prefix],1|4)
    prescore=conditional(E,prefix);assert prescore<1
    order=greedy(E,range(len(A)),prefix);R,n=phase(A,C,fs,k,order);assert R==C
    bad=A[:]
    for i in U:bad[i]=C[i]
    assert hits(bad,K) # no replacement witness installed
    x34.append([k,len(A),str(initial),str(prescore),n,len(prefix),True])
out["X34"]=x34
# Exact order criterion vs all actual primitive prefixes, singleton permutation negative controls.
cases=valid=0
A=[1,2,4,8,1]
for C in sorted(set(permutations(A))):
    E=events(A,C,4)
    for order in permutations(range(len(A))):
        pred=conditional(E,order)==0;R=A[:];safe=True
        for i in order:
            for b in bits(C[i]&~R[i])+bits(R[i]&~C[i]):
                R[i]^=b
                if not guard(R,4):safe=False
        assert pred==safe
        cases+=1;valid+=safe
out["X34"]={"constructors":x34,"order_controls":[cases,valid]}
def check(m):
    P=tuple(range(2*m)); X=sum(1<<(2*j) for j in range(m));Y=X<<1
    bg=[sum(1<<(2*j+bit) for j,bit in enumerate(bits)) for bits in product((0,1),repeat=m)]
    n=len(bg); H=15
    def state(assign):
        return bg+[side ^ (1<<(2*j+o)) for j in assign for o,side in enumerate((X,Y))]
    A=state(range(m)); C=state([j^1 for j in range(m)])
    pairs=[(1<<i)|(1<<j) for i,j in combinations(P,2)]
    triples=[sum(1<<i for i in t) for t in combinations(P,3)]
    def covered(S,K):return all(s&K for s in S)
    def lower(S):return all(not covered(S,K) for K in pairs)
    def exact4(S):return covered(S,H) and all(not covered(S,K) for K in triples)
    assert exact4(A) and exact4(C)
    events=[]
    for K in pairs:
        u={i for i,s in enumerate(A) if not s&K};v={i for i,s in enumerate(C) if not s&K}
        assert u and v
        if not u&v:events.append((K,u,v))
    remaining=set(range(len(events))); comp=[]
    while remaining:
        i=remaining.pop(); ids={i}; roots=events[i][1]|events[i][2]
        while True:
            hits={j for j in remaining if roots&(events[j][1]|events[j][2])}
            if not hits:break
            for j in hits: roots|=events[j][1]|events[j][2]
            ids|=hits;remaining-=hits
        comp.append(sum((Fraction(1,comb(len(events[j][1]|events[j][2]),len(events[j][1]))) for j in ids),Fraction()))
    assert len(events)==m and len(comp)==m//2 and set(comp)=={Fraction(1,3)}
    T=A.copy();moves=0;critical=[]
    for j in range(0,m,2):
        l=j+1
        for step,i in enumerate([n+2*j,n+2*l,n+2*j+1,n+2*l+1]):
            old=T[i]; target=C[i]
            added=target&~old;removed=old&~target
            assert added.bit_count()==removed.bit_count()==1
            for s in [old|added,target]:
                assert (T[i]^s).bit_count()==1 and s.bit_count()>=m-1
                T[i]=s;moves+=1
                assert lower(T) and covered(T,H)
            if step==2:
                assert any(covered(T,K) for K in triples)
                critical.append(True)
    assert T==C and moves==4*m
    bad=A.copy(); bad[n]|=C[n]; bad[n]=C[n];bad[n+1]|=C[n+1]
    assert covered(bad,3), 'bad prefix should have a two-cover'
    return dict(m=m,roots=len(A),global_weight=str(Fraction(len(events),6)),components=len(comp),component_weight=str(comp[0]),native_moves=moves,critical_level3=len(critical),negative_two_cover=True)

from fractions import Fraction
out["X35"]=[check(m) for m in (6,8,10,12)]
print(json.dumps(out,sort_keys=True,indent=2))
