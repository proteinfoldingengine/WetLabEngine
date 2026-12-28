from itertools import combinations
from collections import defaultdict
from math import comb

M, N = 3, 6

def bars():
    for cuts in combinations(range(N+M*M-1), M*M-1):
        e=(-1,)+cuts+(N+M*M-1,)
        yield tuple(b-a-1 for a,b in zip(e,e[1:]))

def recursive(n,k):
    if k==1:
        yield (n,)
    else:
        for a in range(n+1):
            for tail in recursive(n-a,k-1):
                yield (a,)+tail

def row(x):
    p=tuple(sum(x[i*M+j] for j in range(M)) for i in range(M))
    q=tuple(sum(x[i*M+j] for i in range(M)) for j in range(M))
    u=sum(x[i*M+j] for i in range(M) for j in range(i+1,M))
    d=sum(x[i*M+j] for i in range(M) for j in range(i))
    tv=sum(abs(a-b) for a,b in zip(p,q))//2
    drift=sum(i*(q[i]-p[i]) for i in range(M))
    return x,p,q,u,d,tv,drift

def canonical(xs):
    return sorted(row(x) for x in xs)

# Independently reconstruct all matrices and require exact row identity.
a=canonical(bars()); b=canonical(recursive(N,M*M))
assert a==b and len(a)==comb(N+M*M-1,M*M-1)==3003
assert len(set(r[0] for r in a))==len(a)
mx=defaultdict(int); eq=0; eq_monotone=0; strict_monotone=0; tight_eq=0; tight_neq=0
for x,p,q,u,d,tv,drift in a:
    assert sum(x)==N and min(x)>=0
    assert u-(M-1)*d<=drift<=(M-1)*u-d
    assert abs(drift)<=(M-1)*tv
    assert u<=(M-1)*(d+tv)
    if p==q:
        eq+=1
        assert drift==0 and u<=(M-1)*d
        assert u<=N-max(p)
        mx[p]=max(mx[p],u)
        if d==0:
            eq_monotone+=1
            assert u==0
        if u>0 and u==(M-1)*d: tight_eq+=1
    elif d==0 and u>0:
        strict_monotone+=1
        if u==(M-1)*tv: tight_neq+=1
assert all(v==N-max(p) for p,v in mx.items())
# Construct the quantile rotation on integer mass coordinates for every marginal.
for p, optimum in mx.items():
    f=[i for i,n in enumerate(p) for _ in range(n)]
    shift=max(p)
    x=[0]*(M*M)
    for k,i in enumerate(f):
        x[i*M+f[(k+shift)%N]]+=1
    _,pp,qq,u,d,tv,drift=row(tuple(x))
    assert pp==qq==p and u==optimum
# Explicit controls, scaled by N.
identity=(2,0,0,0,2,0,0,0,2)
cycle=(0,2,0,0,0,2,2,0,0)
reverse=(0,0,2,2,0,0,0,2,0)
unequal=(2,1,0,0,1,1,0,0,1)
assert row(identity)[3:]==(0,0,0,0)
assert row(cycle)[3:]==(4,2,0,0)
assert row(reverse)[3:]==(2,4,0,0)
assert row(unequal)[3:]==(2,0,1,2)
# Negative controls are whole-certificate comparisons, not count-only.
def accepts(candidate): return candidate==b
bad=[a[:-1], a+[a[-1]], a[:-1]+[a[0]], [a[0][:-1]+(a[0][-1]+1,)]+a[1:]]
assert all(not accepts(z) for z in bad)
print('matrices',len(a),'equal_margins',eq,'marginal_vectors',len(mx))
print('equal_margin_monotone',eq_monotone,'all_diagonal',True)
print('equal_margin_nonzero_tight',tight_eq,'unequal_margin_monotone_nonzero',strict_monotone,'tight_TV',tight_neq)
print('all marginal ascent maxima and quantile rotations exact')
for name,x in [('identity',identity),('cycle',cycle),('reverse',reverse),('unequal',unequal)]:
    print(name,'p q u d tv drift',*row(x)[1:])
print('damage rejects',len(bad))
