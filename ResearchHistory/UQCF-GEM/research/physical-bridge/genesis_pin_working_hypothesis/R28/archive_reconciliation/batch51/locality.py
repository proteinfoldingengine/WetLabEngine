"""Exact support and composition controls. Python 3.10+ and SymPy."""
from collections import Counter
from itertools import product
from math import comb, isqrt
import json
from sympy import Matrix, eye

def orbit(n,i,j):
    return {(s*x%n,t*y%n) for x,y in [(i,j),(j,i)] for s,t in product((-1,1),repeat=2)}
def conv(n,a,b):
    c=Counter()
    for (x,y),u in a.items():
        for (i,j),v in b.items():
            c[(x+i)%n,(y+j)%n]+=u*v
    return c
def powers(n,h,k):
    t=Counter({(0,0):1})
    yield t
    for _ in range(k):
        t=conv(n,t,h)
        yield t
def radius(n,k):
    return max(min(a,n-a)+min(b,n-b) for (a,b),v in k.items() if v)
def check(n):
    m=n//2
    reps=[(i,j) for i in range(m+1) for j in range(i,m+1)]
    adj=Counter(orbit(n,0,1))
    d=len(reps)
    ps=list(powers(n,adj, d-1 if n in [5,7,9] else 2*m))
    mat=Matrix([[p[r] for p in ps] for r in reps])
    assert ps[2][0,2]==1 and ps[2][1,1]==2
    assert mat[:,:3].row_join(eye(d)[:,reps.index((0,2))]).rank()==4
    assert [radius(n,p) for p in ps[:n]]==list(range(n))
    assert ps[2*m][m,m]==comb(2*m,m)
    dims=[sum(x+y<=r for x,y in reps) for r in range(n)]
    result=dict(radius_dimensions=dims, first_adjacency_corner=[2*m,ps[2*m][m,m]])
    if len(ps)==d:
        inv=mat.inv()
        degrees=[max(i for i in range(d) if inv[i,j]) for j in range(d)]
        assert mat*inv==eye(d)
        result['degree_by_orbit']={str(k):v for k,v in zip(reps,degrees)}
        if n==7:
            assert degrees==[0,1]+[9]*8
            result['straight_two_polynomial_constant_first']=[str(t) for t in inv[:,reps.index((0,2))]]
    if n==7:
        first={}
        for a,b in reps[1:]:
            t=list(powers(n,Counter(orbit(n,a,b)),6))
            first[str((a,b))]=next(i for i,h in enumerate(t) if h[3,3])
        assert max(first.values())==6
        result['first_corner_for_nonnegative_orbit_sums']=first
    k=next((k for k in range(2,isqrt(n)+1) if n%k==0),None)
    if k:
        h=Counter(product(range(0,n,k),repeat=2))
        assert len(h)>1 and radius(n,h)==n-k
        assert conv(n,h,h)==Counter({v:len(h) for v in h})
        assert all(orbit(n,*v)<=h.keys() for v in h)
        result['averaging_subgroup']=[k,len(h),n-k]
    else:
        negative=[(a,b) for a,b in reps if (a+b)%2]
        assert len(negative)==(m+1)**2//4
        result['power_upper_bound']=min(d-1,2*len(negative))
    return result

print(json.dumps({str(n):check(n) for n in range(5,22,2)},indent=2))
