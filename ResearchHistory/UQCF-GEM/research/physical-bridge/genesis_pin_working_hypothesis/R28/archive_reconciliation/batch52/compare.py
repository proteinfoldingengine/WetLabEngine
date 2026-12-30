"""Prospective Batch 52 control on the fixed face model. Exact Python arithmetic."""
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, zeros
import json

def solve(L):
    assert L%2 and L>=5
    N=L*L
    m=L//2
    V=list(product(range(L),repeat=2))
    steps=((1,0),(-1,0),(0,1),(0,-1))
    def add(v,h):return ((v[0]+h[0])%L,(v[1]+h[1])%L)
    def key(v):return tuple(sorted(min(x,L-x) for x in v))
    reps=sorted(set(map(key,V)))
    M=zeros(len(reps)); b=zeros(len(reps),1)
    for i,r in enumerate(reps):
        M[i,i]=4
        for h in steps:M[i,reps.index(key(add(r,h)))]-=1
        b[i]=N*int(r==(0,0))-1
    for i,r in enumerate(reps):
        M[0,i]=sum(key(v)==r for v in V)
    b[0]=0
    ans=M.inv()*b
    G={v:Q(ans[reps.index(key(v))])/N for v in V}
    s={v:Q(int(v==(0,0)))-Q(1,N) for v in V}
    def lap(f,v):return 4*f[v]-sum(f[add(v,h)] for h in steps)
    def A(f,v):return 4*f[v]-lap(f,v)
    assert sum(G.values())==0
    assert all(lap(G,v)==s[v] for v in V)
    return G,s,V,steps,add,key,lap,A

def check(L):
    N=L*L
    m=L//2
    G,s,V,steps,add,key,lap,A=solve(L)
    def field(e,t):return {v:e*G[v]+t*s[v] for v in V}
    def remote(f):
        E={}; C=Q(0)
        for x in V:
            if key(x)!=(m,m):continue
            v=[f[x]-f[add(x,h)] for h in steps]
            for h,w in zip(steps,v):E[frozenset((x,add(x,h)))]=w*w
            C+=sum((a*b)**2 for a,b in product(v[:2],v[2:]))
        assert len(E)==12
        return sum(E.values()),C
    def metric(f):
        work={v:2*(f[(0,0)]-f[v]) for v in V}
        assert all(work[v]>0 and work[v]==work[(-v[0]%L,-v[1]%L)] for v in V[1:])
        assert all(work[add(x,y)]<=work[x]+work[y] for x,y in product(V,repeat=2))
        minimum=min(work[x] for x in V[1:])
        neighbors={x for x in V[1:] if work[x]==minimum}
        assert neighbors=={add((0,0),h) for h in steps}
        return work
    w0=metric(G)
    assert w0[0,1]==Q(N-1,2*N)
    assert remote(G)==(Q(2,N**2),Q(1,4*N**4))
    for t in [Q(1,7),Q(1),Q(7,3)]:
        T=field(1,t)
        assert remote(T)==remote(G)
        w=metric(T)
        assert all(w[x]==w0[x]+2*t for x in V[1:])
        assert any(lap(T,v)!=s[v] for v in V)
        assert w[0,1]*w0[1,1]!=w[1,1]*w0[0,1]
    for beta in (Q(1,4),Q(1,2)):
        T={v:s[v]+beta*A(s,v) for v in V}
        assert remote(T)==(0,0)
        w=metric(T)
        assert w[0,1]==2-2*beta and w[1,1]==2
    t=Q(1,2048)
    T={v:G[v]+t*(s[v]+A(s,v)) for v in V}
    assert remote(T)==remote(G)
    w=metric(T)
    for v in V:assert w[v]==w0[v]+2*t*(sum(key(v))>1)
    assert any(lap(T,v)!=s[v] for v in V)
    return dict(remote=list(map(str,remote(G))),nearest_work=str(w0[0,1]),mixed_t1_nearest_work=str(w0[0,1]+2))
if __name__=="__main__":print(json.dumps({L:check(L) for L in (5,7,9,11,13,15)},indent=2))
