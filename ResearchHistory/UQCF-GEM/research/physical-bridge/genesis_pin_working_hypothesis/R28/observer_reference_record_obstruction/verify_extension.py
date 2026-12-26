from itertools import product
from collections import deque
from sympy import Matrix, I, Rational as R, simplify, kronecker_product

def fid(a,b): return simplify((a.H*b)[0]*(b.H*a)[0])
def proj(a): return a*a.H
B=[Matrix([1,0]),Matrix([0,1]),Matrix([R(3,5),R(4,5)]),Matrix([R(3,5),I*R(4,5)])]
labels=list(product(range(4),repeat=2)); X=[kronecker_product(B[i],B[j]) for i,j in labels]; N=len(X)
F={(a,b):fid(X[a],X[b]) for a,b in product(range(N),repeat=2)}
for (a,b),f in F.items(): assert f==simplify((proj(X[a])*proj(X[b])).trace())
adj={a:[b for b in range(N) if a!=b and F[a,b]>0] for a in range(N)}
def path(a,b):
    p={a:[a]}; q=deque([a])
    while q:
        i=q.popleft()
        for j in adj[i]:
            if j not in p: p[j]=p[i]+[j]; q.append(j)
    return p[b]
edge_checks=pair_checks=increases=path_checks=0
for name,S,T in [('split',[B[i] for i,j in labels],[B[j] for i,j in labels]),('transfer',[B[0]]*N,X),('idle',X,[B[0]]*N)]:
    s={(a,b):fid(S[a],S[b]) for a,b in F}; r={(a,b):fid(T[a],T[b]) for a,b in F}
    for a,b in F:
        assert F[a,b]==s[a,b]*r[a,b]; pair_checks+=1
        if b in adj[a]:
            f=F[a,b]; ds=1-r[a,b]; assert r[a,b]>0 and s[a,b]-f==f*ds/(1-ds)
            assert (s[a,b]>f)==(ds>0); edge_checks+=1; increases+=int(bool(ds>0))
        if a!=b and r[a,b]<1:
            p=path(a,b); L=len(p)-1; edges=list(zip(p,p[1:])); z=(1-r[a,b])/L**2; m=min(F[e] for e in edges)
            assert any(1-r[e]>=z and s[e]-F[e]>=m*z/(1-z) for e in edges); path_checks+=1
    if name=='split':
        assert any(F[e]!=s[e] for e in F if e[1] in adj[e[0]])
        e=next(e for e in F if e[1] in adj[e[0]] and r[e]<1)
        assert F[e]!=(s[e]+R(1,100))*r[e]
print(f'product_states={N}\nmodels=3\npair_checks={pair_checks}\nnonzero_distinct_edge_checks={edge_checks}\nstrict_source_fidelity_increases={increases}\npath_bound_checks={path_checks}\nrejects=2\nfailed_assertions=0')
