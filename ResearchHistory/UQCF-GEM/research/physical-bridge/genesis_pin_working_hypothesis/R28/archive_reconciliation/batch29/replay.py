"""Finite coordinator checks of X41–X45; no inherited certification or historical campaign rerun."""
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
# Use actual old/new pair witness obligations; every root order is for one actual tuple.
def profile_counts(Q,m):
    W={tuple(p):sum(not set(p)&set(q) for q in Q) for p in combinations(range(m),2)}
    return W
def cover_roles(Q,m):
    Q=[mask(q) for q in Q]; assert cover(Q,m,3) is None
    return {I for I in sets(m,4) if hits(Q,I)}
def family(p,n,broad=True):
    m=p+n
    return [tuple(range(p))]+[tuple(i for i in range(p,m) if i not in x) for x in combinations(range(p,m),2)]+([tuple(i for i in range(m) if i!=s) for s in range(p)] if broad else [])
def build(m,edges):
    G=[0]*m;C=[0]*m
    for k,(i,j) in enumerate(edges):
        G[i]|=1<<k;C[j]|=1<<k
    assert list(map(int.bit_count,G))==list(map(int.bit_count,C))
    return G,C,k+1
def fast_check(R,fs,k,H):
    # Intersect actual nonmembership bitmasks; all pairs must miss an original root.
    assert hits(R,H) and all(r.bit_count()>=f for r,f in zip(R,fs))
    seen=[0]*k
    for i,r in enumerate(R):
        for b in bits(r): seen[b.bit_length()-1]|=1<<i
    full=(1<<len(R))-1
    assert all(a|b!=full for a,b in combinations(seen,2))
def safer_order(E,n):
    # Conditional count with bit masks. At each step choose a nonincreasing exact score.
    obligations=[(mask(u),mask(v)) for u,v in E]; remaining=(1<<n)-1
    active=obligations; result=[]; initial=sum((Fraction(1,comb(u.bit_count()+v.bit_count(),u.bit_count())) for u,v in active),Fraction())
    assert initial<1
    def mean(O):
        return sum((Fraction(1,comb(u.bit_count()+v.bit_count(),u.bit_count())) for u,v in O),Fraction())
    while remaining:
        old=mean(active)
        for b in bits(remaining):
            nxt=[(u&~b,v) for u,v in active if not v&b]
            if any(not u for u,v in nxt):continue
            if mean(nxt)<=old:break
        else:raise AssertionError("no eligible choice")
        result.append(b.bit_length()-1);remaining^=b;active=nxt
    assert not active
    return result,initial
def run(G,C,Q,k,transport):
    m=len(G); A=roots(G,Q);D=roots(C,Q);fs=list(map(int.bit_count,A));H4=cover_roles(Q,m)
    assert cover([a|d for a,d in zip(A,D)],k,2) is not None
    assert len(set(tuple(i for i,q in enumerate(Q) if j in q) for j in range(m)))==m
    results=[]; total=0
    while G!=C:
        p,x=directed_cycle(G,C);N=next_partition(G,p,x);R=roots(G,Q);S=roots(N,Q)
        E=events(R,S,k); order,phi=safer_order(E,len(R)); selected=dict(zip(p,x)); pi={a:p[(j+1)%len(p)] for j,a in enumerate(p)}
        if transport:
            pool=[selected.get(j,G[j]&-G[j]) for j in range(m)]
            compatible=[I for I in sorted(H4) if union(1<<pi.get(b.bit_length()-1,b.bit_length()-1) for b in bits(I)) in H4]
            if transport=="active":
                I=next(I for I in compatible if all(b.bit_length()-1 in p for b in bits(I)))
            else:I=compatible[0]
            upper=union(pool[b.bit_length()-1] for b in bits(I))
            assert hits(R,upper) and hits(S,upper)
            moved=(upper&union(x)).bit_count()
        else:
            I=min(H4);upper=union((G[b.bit_length()-1]&N[b.bit_length()-1])&-(G[b.bit_length()-1]&N[b.bit_length()-1]) for b in bits(I))
            assert upper.bit_count()==4;moved=0
        count=0
        # Track actual label-to-root incidence incrementally for speed.
        L=[0]*k
        for i,r in enumerate(R):
            for b in bits(r):L[b.bit_length()-1]|=1<<i
        full=(1<<len(R))-1
        for i in order:
            for b in bits(S[i]&~R[i])+bits(R[i]&~S[i]):
                R[i]^=b;L[b.bit_length()-1]^=1<<i;count+=1
                assert R[i].bit_count()>=fs[i] and R[i]&upper
                assert all(a|b!=full for a,b in combinations(L,2))
        assert R==S
        total+=count;results.append(dict(cycle=len(p),edits=count,noncommon=len(E),mean=str(phi),cover_labels_moving=moved,unfinished=unfinished(A,D,R)))
        G=N
    assert R==D and total==sum((a^d).bit_count() for a,d in zip(A,D))
    return dict(roles=m,root_count=len(Q),label_count=k,cover_count=len(H4),cover_density=str(Fraction(len(H4),comb(m,4))),edits=total,cycles=results,minimum_floor=min(fs),maximum_floor=max(fs))
def ring(m,t,diagonal=True):
    return build(m,[(j,j) for j in range(m) for _ in range(t) if diagonal]+[(j,(j+1)%m) for j in range(m) for _ in range(t)])
out={"scope":"selected finite coordinator checks only; A/J/K/L, inherited theorems and original campaigns not recertified"}
# X41: one copy of each rest co-pair, below X40 scalar sufficient test.
G,C,k=ring(6,2);Q=family(1,5,False);W=profile_counts(Q,6)
alpha=min(v for p,v in W.items() if 0 in p);beta=min(v for p,v in W.items() if 0 not in p)
assert (alpha,beta)==(4,2) and comb(alpha+beta,alpha)>2*(6-3) and comb(2*beta,beta)<=6*(6-3)//2
out["X41"]=run(G,C,Q,k,False)|{"alpha":alpha,"beta":beta}
# X42: distinguishable multi-role masks, no singleton representation.
p,n=2,10;m=p+n;Q=family(p,n);G,C,k=ring(m,2);W=profile_counts(Q,m)
alpha=min(v for ij,v in W.items() if min(ij)<p);rho=min(W.values())
assert (alpha,rho)==(n-1,2) and comb(alpha+rho,alpha)>2*p*(m-3)
out["X42"]=run(G,C,Q,k,False)|{"alpha":alpha,"rho":rho}
# X43: all-singleton palette and separate repeated scarce-S example.
p,n=3,15;m=p+n;Q=family(p,n)
G,C,k=ring(m,1,False);v=run(G,C,Q,k,True);assert v["cycles"][0]["cover_labels_moving"]==4
edges=[(s,p) for s in range(p)]+[(j,j) for j in range(p,m)]+[(j,j+1) for j in range(p,m-1) for _ in range(p)]+[(m-1,s) for s in range(p)]
G,C,k=build(m,edges);w=run(G,C,Q,k,True);assert len(w["cycles"])==p
out["X43"]={"all_singletons":v,"scarce_repeated":w}
# X44: strict-majority family beyond typed one-plus-three covers.
h=3;m=3*h;G,C,k=ring(m,1,False);Q=[tuple(j for j in range(m) if j not in J) for J in combinations(range(m),3)]+[tuple(range(h)),tuple(range(h,2*h))]
H=cover_roles(Q,m);assert len(H)==comb(m,4)-2*comb(2*h,4)+comb(h,4) and 2*len(H)>comb(m,4)
out["X44"]=run(G,C,Q,k,True)
# X45: low-density orbit transport; all selected four-cover labels change owner.
q,ell=2,6;m=q*ell;blocks=[list(range(b*ell,(b+1)*ell)) for b in range(q)]
H={mask(block[(i+j)%ell] for j in range(4)) for block in blocks for i in range(ell)}
Q=[tuple(j for j in range(m) if not (J>>j&1)) for J in sets(m,4) if J not in H]
assert cover_roles(Q,m)==H and len(H)==m
W=profile_counts(Q,m);assert min(W.values())==comb(m-2,2)-3
G,C,k=build(m,[(block[i],block[(i+1)%ell]) for block in blocks for i in range(ell)])
out["X45"]=run(G,C,Q,k,"active")|{"rho":min(W.values())}
assert all(x["cover_labels_moving"]==4 for x in out["X45"]["cycles"])
# X45 exact criterion is not automatic: exhaust the 4-set orbit for a permutation
# that maps the two cyclic blocks to interleaved alternating roles; no H cover maps into H.
pi=[0,6,1,7,2,8,3,9,4,10,5,11]
image={union(1<<pi[b.bit_length()-1] for b in bits(I)) for I in H}
assert H.isdisjoint(image)
out["X45"]["incompatible_permutation_control"]={"compatible_covers":0,"permutation":pi}
# Batch28 Grok new rejecting control: complete six-cycle union violates lower bound.
G,C,ids,k=cells(6,1,[(i,j) for i in range(6) for j in range(6)])
Q=list(combinations(range(6),3));p=list(range(6));x=[ids[i,(i+1)%6][0] for i in p];N=next_partition(G,p,x)
R=roots(G,Q);S=roots(N,Q);U=[a|b for a,b in zip(R,S)]
assert hits(U,x[0]|x[2]) and cover(U,k,1) is None and sum((b&~a).bit_count() for a,b in zip(R,S))==36
assert all(r.bit_count()>=f for r,f in zip(U,[17]*10+[16]*10))
out["batch28_review_control"]={"additions":36,"union_tau":2,"labels_one_based":[x[0].bit_length(),x[2].bit_length()],"floors_preserved":True}
print(json.dumps(out,sort_keys=True,indent=2))
