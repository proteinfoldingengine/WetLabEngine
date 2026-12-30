"""Bounded coordinator diagnostics, not original campaign or general-order algorithm."""
from itertools import combinations, permutations
from math import comb
from fractions import Fraction
import random, json

def mask(xs): return sum(1<<x for x in set(xs))
def sets(m,k): return [mask(c) for c in combinations(range(m),k)]
def shift(j,m,s=-1): return mask((x+s)%m for x in range(m) if j>>x&1)
def window(t,m): return mask((t+i)%m for i in range(4))
def covers(rows,cs): return [c for c in cs if all(c&r for r in rows)]
def order_safe(A,C,order,pairs):
    pos={t:i for i,t in enumerate(order)}
    for B in pairs:
        O=[t for t in A if not A[t]&B]; T=[t for t in A if not C[t]&B]
        assert O and T
        if not set(O)&set(T) and min(pos[t] for t in T)>=max(pos[t] for t in O): return False
    return True
def make_order(A,C,m,chain=(),edges=()):
    rng=random.Random(1800+m)
    pairs=sets(m,2)
    for attempt in range(1,101):
        order=list(A);rng.shuffle(order)
        if chain:
            loc=sorted(order.index(t) for t in chain)
            for i,t in zip(loc,chain): order[i]=t
        if any(order.index(a)>=order.index(b) for a,b in edges): continue
        if order_safe(A,C,order,pairs):return order,attempt
    raise AssertionError("bounded search failed")
def replay(m,A,C,order,K,n,exact=False):
    pairs=sets(m,3 if exact else 2)
    # For exact-four control, check all triples rather than only pairs.
    roots=[(t,i) for t in A for i in range(n[t])]
    cur={r:A[r[0]] for r in roots}
    misses={B:sum(not (s&B) for s in cur.values()) for B in pairs}
    assert min(misses.values())>0
    toggles=0
    for t in order:
        valid=[k for k in K if all(k&s for s in cur.values()) and k&A[t] and k&C[t]]
        assert valid
        k=valid[0]
        for i in range(n[t]):
            r=(t,i);floor=max(1,min(A[t].bit_count(),C[t].bit_count())-(i%2))
            x=cur[r]
            for bit in [1<<s for s in range(m) if (C[t]&~A[t])>>s&1]+[1<<s for s in range(m) if (A[t]&~C[t])>>s&1]:
                y=x^bit;assert y.bit_count()>=floor and y&k
                for B in pairs:misses[B]+=int(not(y&B))-int(not(x&B))
                assert min(misses.values())>0
                cur[r]=y;x=y;toggles+=1
    assert all(cur[r]==C[r[0]] for r in roots)
    assert toggles==sum(n[t]*(A[t]^C[t]).bit_count() for t in A)
    return toggles,len(roots)
def model(m,H):
    P=(1<<m)-1; all4=sets(m,4); A={j:P^j for j in all4 if j not in H};C={j:P^shift(j,m) for j in A}
    assert set(covers(A.values(),all4))==H
    assert set(covers(C.values(),all4))=={shift(j,m) for j in H}
    assert not covers(A.values(),sets(m,3)) and not covers(C.values(),sets(m,3))
    B=sets(m,2); union=[A[t]|C[t] for t in A]
    non=[b for b in B if all(b&r for r in union)]
    assert set(non)=={b for b in B if not any((b|shift(b,m,1))&~j==0 for j in A)}
    assert not covers(union,sets(m,1)) and non and all(A[t]!=C[t] for t in A)
    return A,C,non
out={'X50':[],'X51':[],'X52':[],'X53':[]}
for m in [8,10,12]:
    H={window(i,m) for i in range(0,m,2)};A,C,non=model(m,H);order,a=make_order(A,C,m)
    t=next(t for t in range(0,m,2) if order.index(window(t-1,m))<order.index(window(t+1,m)))
    K=[window(t,m),window(t-1,m)]
    n={j:1+(j%3) for j in A}
    z,r=replay(m,A,C,order,K,n)
    out['X50'].append(dict(m=m,roots=r,toggles=z,relay=t,attempts=a,moving_pairs=len(non)))
for h in [2,3]:
    m=4*(h+1);P=(1<<m)-1; K=[mask(range(4*i,4*i+4)) for i in range(h+1)]
    A={j:P^j for j in sets(m,4) if j not in K};C=A.copy()
    d=[]
    for i in range(1,h+1):
        a,b=-2*i,-2*i-1;A[a]=P^K[i];C[a]=P;A[b]=P;C[b]=P^K[i-1];d += [a,b]
    order=[j for j in A if j>=0]+d
    cur=A.copy(); unique=[covers(cur.values(),K)]
    for t in d:
        cur[t]=C[t]
        if t%2: unique.append(covers(cur.values(),K))
    assert unique==[[k] for k in K]
    n={t:1+(abs(t)%3) for t in A}
    z,r=replay(m,A,C,order,K,n,True)
    back,_=replay(m,C,A,list(reversed(order)),list(reversed(K)),n,True)
    assert z==back
    alt=order[:-len(d)]+d[::2]+d[1::2]
    z2,_=replay(m,A,C,alt,[K[0],K[-1]],n,True);assert z==z2
    out['X51'].append(dict(h=h,roots=r,toggles_per_leg=z,unique_cover_count=h+1,alternative_two_cover=True))
for m in [8,10,12]:
    k0=window(0,m);k2=shift(k0,m);L=mask([0,1,4,5]);chain=[L,shift(k0,m,1),k2,shift(L,m,1)]
    for H in [{k0},{window(i,m) for i in range(0,m,2)},{k0,window(2,m)}]:
        A,C,non=model(m,H);assert all(t in A for t in chain)
        if len(H)==1:
            v,u=mask([1,3,4,6]),mask([0,2,4,6]);assert non==[mask([0,2])]
            order,a=make_order(A,C,m,chain,[(v,u)])
            pos=order.index(chain[1]); boundary=[C[t] if t in order[:pos+1] else A[t] for t in A]
            assert not covers(boundary,[k0,k2])
        else:order,a=make_order(A,C,m,chain)
        rho=comb(m-2,2)-len(H);assert 24*comb(m,2)<comb(2*rho,rho)
        n={j:1+j%3 for j in A};z,r=replay(m,A,C,order,[k0,L,k2],n)
        out['X52' if len(H)==1 else 'X53'].append(dict(m=m,omitted=len(H),moving_pairs=len(non),roots=r,toggles=z,rho=rho,attempts=a))
# Unequal conditional extension weights: all permutations with a<b<c<d.
valid=[p for p in permutations(range(6)) if [p.index(i) for i in range(4)]==sorted(p.index(i) for i in range(4))]
assert len(valid)==30
weights={i:sum(p[0]==i for p in valid) for i in [0,4,5]}
assert weights=={0:20,4:5,5:5}
# one noncommon bad event O={4}, T={5} as an illustration of a weighted mean.
means={i:Fraction(sum(p.index(4)<p.index(5) for p in valid if p[0]==i),weights[i]) for i in weights}
mean=sum(Fraction(weights[i],len(valid))*means[i] for i in weights)
assert mean==Fraction(1,2)
out['weighted_example']={'valid_orders':len(valid),'counts':weights,'weighted_mean':str(mean)}
out['failures']=0
print(json.dumps(out,indent=2,sort_keys=True))
