"""Bounded retrospective diagnostics for X26–X30, not a rerun of original campaigns or Theorem A."""
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
import math,json
@lru_cache(None)
def masks(k,n):return tuple(sum(1<<i for i in c) for c in combinations(range(k),n))
def bits(a):return tuple(1<<i for i in range(a.bit_length()) if a>>i&1)
def mk(a):return sum(1<<(int(i)-1) for i in a)
def hits(R,h):return all(r&h for r in R)
def cover(R,k,n):return [h for h in masks(k,n) if hits(R,h)]
def tau(R,k):return next(n for n in range(1,k+1) if cover(R,k,n))
def guard(R,k):return all(any(not h&r for r in R) for h in masks(k,2))
def exact(R,k,H):assert hits(R,H) and all(not hits(R,h) for h in masks(k,3))
def compblocks(R,k):return [((1<<k)-1)^r for r in R]
def relabel(R,k,shift):return [sum(1<<((i+shift)%k) for i in range(k) if a>>i&1) for a in R]
def move(R,i,C,fs,k,S):
    for seq in (bits(C&~R[i]),bits(R[i]&~C)):
        for b in seq:
            R[i]^=b;assert R[i].bit_count()>=fs[i] and guard(R,k)
            S[0]+=1
            if S[1] is not None:S[1]=max(S[1],tau(R,k))
    assert R[i]==C
def phase(A,C,fs,k,order,measure=True):
    R=A[:];S=[0,4 if measure else None]
    for i in order:move(R,i,C[i],fs,k,S)
    assert R==C
    return S
def access(Q,fs,J,grade,k,shift):
    A=relabel(Q,k,shift); R=A[:]
    H=cover(A,k,4)[0];prep=[0,4]
    for i,a in enumerate(A):
        h=(a&H)&-(a&H)
        for b in bits(a):
            if h.bit_count()<fs[i]:h|=b
        move(R,i,h,fs,k,prep);assert hits(R,H)
    A=R;eligible=[i for i,f in enumerate(fs) if f==grade]
    x=max(range(k),key=lambda x:sum(bool(A[i]&(1<<x)) for i in eligible))
    out=[i for i in eligible if A[i]&(1<<x)]
    assert len(out)>=len(J)-1
    targets=out[:len(J)-1];targets.append(next(i for i in eligible if i not in targets))
    I={i for i,a in enumerate(A) if not a&(1<<x)}
    assert len(I&set(targets))<=1
    dest=[None]*len(Q)
    for j,i in zip(J,targets):dest[i]=j
    for j in sorted(set(range(len(Q)))-set(J),key=lambda j:Q[j].bit_count()):
        i=next(i for i in range(len(Q)) if dest[i] is None and fs[i]<=Q[j].bit_count());dest[i]=j
    # literal full token swaps, decreasing original floor order
    tokens=list(range(len(Q)));R=Q[:];S=[0,4]
    for p in sorted(tokens,key=lambda p:(-fs[p],p)):
        q=tokens.index(dest[p])
        if p==q:continue
        a,b=R[p],R[q];u=a|b
        assert a.bit_count()>=fs[q] and b.bit_count()>=fs[p]
        for i,c in ((p,u),(q,u),(p,b),(q,a)):move(R,i,c,fs,k,S);assert S[1]<=4
        tokens[p],tokens[q]=tokens[q],tokens[p]
    assert tokens==dest
    C=R;assert tau(C,k)==tau(A,k)==4
    j=set(targets);L=phase(A,C,fs,k,sorted(j-I)+sorted(j&I)+sorted(set(range(len(A)))-j))
    return [prep[0],S[0],*L,len(I&j)]
P=127; lines=list(map(mk,['123','145','167','246','257','347','356'])); high=compblocks(lines,7);H=mk('1234')
triples=masks(7,3); groups=[{t for t in triples if t&r==t} for r in high]
assert all(len(g)==4 for g in groups) and len(set.union(*groups))==28 and not set(lines)&set.union(*groups)
assert tau(high,7)==3
o={'scope':'bounded coordinator replay, preliminary LOWER paths only except exact compaction and full swaps; inherited A/M/O1 algorithms and historical campaigns not recertified'}
x26=[]
for t in range(8):
    removed=set().union(*groups[:t]) if t else set()
    Q=lines[:t]+[P^b for b in triples if b not in removed];exact(Q,7,H)
    assert len(Q)==35-3*t and set(high)<=set(Q)
    # f>=9 for high access, pad last cases
    Q+= [high[0]]*max(0,9-(len(Q)-t));fs=[3]*t+[4]*(len(Q)-t)
    x26.append({'t':t,'base_tokens':35-3*t,'trial':access(Q,fs,[Q.index(a) for a in high],4,7,t+1)})
o['X26']=x26
# Exhaust compatible distinct low complement blocks (no repeat is possible within capacity excess<=2).
# Complete all remaining uncovered triples with HIGH triples. Extra high witness may duplicate any triple.
idx={t:i for i,t in enumerate(triples)}
B=list(masks(7,4)); bm=[sum(1<<idx[t] for t in triples if t&b==t) for b in B]
allT=(1<<35)-1
def low_families(n,delta):
    def rec(start,chosen,seen,repeats):
        if len(chosen)==n:yield chosen,seen,repeats;return
        for j in range(start,len(B)-(n-len(chosen))+1):
            rep=(seen&bm[j]).bit_count()
            if repeats+rep<=delta:yield from rec(j+1,chosen+[j],seen|bm[j],repeats+rep)
    yield from rec(0,[],0,0)
def check_small(n,f):
    delta=4*n+f-35;fam=ends=0;lo_min=999;hi_min=999;example=None
    for J,seen,rep in low_families(n,delta):
        fam+=1
        L=[B[i] for i in J];missing=[triples[i] for i in range(35) if not seen>>i&1]
        extra=f-len(missing);assert extra==delta-rep
        # all possible extra high triples, with repetition
        from itertools import combinations_with_replacement
        for T in combinations_with_replacement(triples,extra):
            F=missing+list(T);C=L+F;R=compblocks(C,7)
            if not cover(R,7,4):continue
            ends+=1
            lo=min(sum((p&b)==p for b in L) for p in masks(7,2));hi=min(sum((p&b)==p for b in F) for p in masks(7,2))
            lo_min=min(lo_min,lo);hi_min=min(hi_min,hi)
            if example is None:example=R
    return {'low_families':fam,'exact_compact_endpoints_unordered':ends,'min_low':lo_min if ends else None,'min_high':hi_min if ends else None},example
x27={}
for n,f in [(7,7),(7,8),(8,3),(8,4),(8,5)]:
    res,e=check_small(n,f);x27[f'{n}/{f}']=res
    if n==7:
        assert res['min_low']>=1
        if f==7:assert res['min_high']==1 and res['min_low']==2
        Q=lines+high+[high[0]]*(f-7);fs=[3]*n+[4]*f
        x27[f'{n}/{f}']['lower']=phase(e,Q,fs,7,list(range(7,len(Q)))+list(range(7)))
    else:assert res['exact_compact_endpoints_unordered']==0
G=list(map(mk,['123','145','246','257','367']))
C=cover(G,7,3);assert len(C)==15
groups2=[(['126','127','167'],'345'),(['234','247','347'],'156'),(['235','256','356'],'147')]
used=set();Q=G[:]
for ss,z in groups2:
    r=mk(z);Q.append(r)
    for s in ss: assert mk(s) in C and not r&mk(s);used.add(mk(s))
assert len(used)==9
Q += [P^c for c in C if c not in used];assert len(Q)==14;exact(Q,7,H)
x27['eight_low_access']=access(Q,[3]*8+[4]*6,range(5),3,7,2);o['X27']=x27
# GF(9): a+bt, t^2=2; 9 denotes auxiliary infinity.
def add(a,b):return (a%3+b%3)%3+3*((a//3+b//3)%3)
def neg(a):return (-a%3)%3+3*((-(a//3))%3)
def mul(a,b):return (a%3*(b%3)+2*(a//3)*(b//3))%3+3*((a%3*(b//3)+(a//3)*(b%3))%3)
def inv(a):return next(b for b in range(1,9) if mul(a,b)==1)
def matmap(mat,z):
    a,b,c,d=mat
    if z==9:return mul(a,inv(c)) if c else 9
    u,v=add(mul(a,z),b),add(mul(c,z),d)
    return mul(u,inv(v)) if v else 9
maps=set();orbit=set()
for mat in product(range(9),repeat=4):
    a,b,c,d=mat
    if add(mul(a,d),neg(mul(b,c)))==0:continue
    mp=tuple(matmap(mat,z) for z in range(10));assert len(set(mp))==10
    maps.add(mp);orbit.add(tuple(sorted(mp[z] for z in (9,0,1,2))))
assert len(maps)==720 and len(orbit)==30
assert Counter(t for block in orbit for t in combinations(block,3))==Counter(combinations(range(10),3))
assert next(b for b in orbit if {0,1,3}<=set(b))==(0,1,3,4)
L=[sum(1<<i for i in b) for b in sorted(orbit) if 9 not in b]
F=[sum(1<<i for i in b if i!=9) for b in sorted(orbit) if 9 in b]
def audit_blocks(L,F,k,H,excess):
    C=L+F;R=compblocks(C,k);assert all(not (H&b==H) for b in C)
    cnt=Counter(t for b in C for t in combinations(bits(b),3))
    assert len(cnt)==math.comb(k,3) and sum(v-1 for v in cnt.values())==excess
    lo=Counter(p for b in L for p in combinations(bits(b),2))
    hi=Counter(p for b in F for p in combinations(bits(b),2));N=list(combinations(tuple(1<<i for i in range(k)),2))
    return [len(L),len(F),len(cnt),min(lo[p] for p in N),min(hi[p] for p in N)]
q28=audit_blocks(L,F,9,1|2|8|32,0);assert q28==[18,12,84,3,1]
A=compblocks(L+F,9);C=relabel(A,9,1)
o['X28']={'maps':len(maps),'orbit':len(orbit),'counts':q28,'lower':phase(A,C,[5]*18+[6]*12,9,list(range(30)))}
def binary(m,t):
    k=(1<<m)-1;B={tuple(sorted((a,b,c,a^b^c))) for a,b,c in combinations(range(k+1),3)}
    L=[sum(1<<(i-1) for i in block) for block in sorted(B) if 0 not in block]
    F=[sum(1<<(i-1) for i in block if i) for block in sorted(B) if 0 in block]
    for b in L[:t]:F.extend(sum(x) for x in combinations(bits(b),3))
    return L[t:],F
out29=[];out30=[]
for m,t in [(3,0),(4,0),(5,0),(5,1),(6,1),(6,4)]:
    k=(1<<m)-1;H=mk('1243');L,F=binary(m,t)
    assert 12*t<k-3
    a=audit_blocks(L,F,k,H,0);assert a[:2]==[k*(k-1)*(k-3)//24-t,k*(k-1)//6+4*t] and a[3]>=math.ceil((k-3-12*t)/2) and a[4]>=1
    out29.append([m,t,a])
    if 12*t<k-9:
        C=F+[F[0]];b=audit_blocks(L,C,k,H,1);assert b[3]>=math.ceil((k-6-(12*t+3))/2)
        out30.append([m,t,b])
o['X29']=out29
# X30 general lemma: actual shared last-witness patch; separate missing-avoider rejecting control.
A=list(map(mk,['1','2','3','4','1']));C=list(map(mk,['1','3','4','1','2']));fs=[1]*5;T=mk('123')
assert tau(A,4)==tau(C,4)==4 and guard(A[:3],4) and not guard(C[3:],4)
assert not (C[2]&T) and [i for i in range(3) if not A[i]&mk('12')]==[2]
S=phase(A,C,fs,4,[3,4,2,0,1])
A0=list(map(mk,['1','2','3','4']));C0=list(map(mk,['3','4','2','1']));assert tau(A0,4)==tau(C0,4)==4
R=A0[:];move(R,3,C0[3],[1]*4,4,[0,4]);R[2]|=mk('2');assert tau(R,4)==2
# Noncompact one-excess endpoint via addition to duplicate high root; compact then restore.
L,F=binary(4,0);k=15;H=mk('1243');P=(1<<k)-1;D=compblocks(L+F+[F[0]],k);non=D[:];non[-1]|=bits(F[0])[0]
exact(non,k,H);fs=[k-4]*len(L)+[k-3]*(len(F)+1);R=non[:];st=[0,None];move(R,len(R)-1,D[-1],fs,k,st);assert R==D;move(R,len(R)-1,non[-1],fs,k,st);assert R==non
# Sample complete handover at distinct destination repeated triple on 15 labels, floor/guard checked
A=D;C=relabel(D,k,1);T1=F[0];T2=relabel([T1],k,1)[0];assert T1!=T2
s=next(i for i,a in enumerate(C) if not a&T2)
inds=list(range(len(L),len(C)));order=inds+([s] if s<len(L) else [])+[i for i in range(len(L)) if i!=s]
lo=phase(A,C,fs,k,order,False)
o['X30']={'constructors':out30,'shared_patch_lower':S,'missing_avoider_reject_tau':tau(list(map(mk,['1','2','23','1'])),4),'noncompact_compact_restore_moves':st[0],'distinct_defect_lower_moves':lo[0]}
print(json.dumps(o,sort_keys=True,indent=2))
