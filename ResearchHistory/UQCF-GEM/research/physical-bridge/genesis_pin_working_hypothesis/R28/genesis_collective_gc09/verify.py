"""GC09 exact finite controls. Python 3.10+ standard library, run without -O."""
from fractions import Fraction as Q
from itertools import combinations, product

def bounds(a,b,c):
    d = 1-a*a-b*b-c*c
    return d-2*a*b*c, d+2*a*b*c

for v,kind in [([Q(1,3)]*3,3),([Q(1,2)]*3,2),
               ([Q(1,5),Q(1,3),Q(2,5)],3),
               ([Q(1,2),Q(3,5),Q(7,10)],2),
               ([Q(9,10),Q(4,5),Q(1,10)],0)]:
    lo,hi = bounds(*v)
    assert kind == (0 if hi<0 else 3 if lo>0 else 2)
    print(*v,lo,hi,kind)

# Diamond with two distinct lifts (a+b)/3 +/- sqrt(2/3) e3.
r = Q(1,2)
assert bounds(r,r,r)[0]==0
h = (2+2*r)/9
assert (1+r)/3==r and h+Q(2,3)==1 and abs(h-Q(2,3))<1
assert bounds(r,r,Q(51,100))[0]<0<bounds(r,r,Q(51,100))[1]

def connected(S,E):
    seen={min(S)}
    for _ in S:
        for i,j in E:
            if i in S and j in S and (i in seen or j in seen):
                seen.update((i,j))
    return seen==S

def branch_models(n):
    # All partitions of any subset into four nonempty sets, up to permutation.
    for p in product(range(5),repeat=n):
        if not all(k in p for k in range(4)): continue
        if not p.index(0)<p.index(1)<p.index(2)<p.index(3): continue
        B=[{i for i in range(n) if p[i]==k} for k in range(4)]
        yield B,[{tuple(sorted((i,j))) for i in I for j in J}
                 for I,J in combinations(B,2)]

def subdivision(V,E):
    # Suppress degree two vertices. A parallel edge would form a repeated route.
    adj={i:set() for i in V}
    for i,j in E:
        adj[i].add(j)
        adj[j].add(i)
    for i in sorted(V):
        if len(adj[i])!=2: continue
        j,k=adj.pop(i)
        if j in adj[k]: return False
        adj[j].remove(i)
        adj[k].remove(i)
        adj[j].add(k)
        adj[k].add(j)
    return len(adj)==4 and all(len(s)==3 for s in adj.values())

for n in range(4,7):
    V=set(range(n))
    models=list(branch_models(n))
    for m in [n+1,n+2]:
        count=hits=0
        for es in combinations(combinations(range(n),2),m):
            E=set(es)
            if not all(connected(V-{i},E) for i in V): continue
            count+=1
            minor=any(all(A&E for A in links) and all(connected(S,E) for S in B)
                      for B,links in models)
            assert minor==(m==n+2 and subdivision(V,E))
            hits+=minor
        print(n,m,count,hits)

# Latitude check. Bloch dots z and z, mutual dot 1-h.
# determinant h*(2*(1-z^2)-h) is positive in this rational box.
for z in [Q(-9,10),Q(9,10)]:
    for h in [Q(1,100),Q(1,10)]:
        assert h*(2*(1-z*z)-h)>0
for n in range(4,101):
    assert {n}|{2*k-2+n-k for k in range(4,n+1)}==set(range(n,2*n-1))-{n+1}
print("PASS")
