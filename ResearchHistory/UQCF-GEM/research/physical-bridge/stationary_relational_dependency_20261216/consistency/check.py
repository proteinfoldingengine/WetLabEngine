"""Exact finite controls. Python 3.10+, standard library."""
from itertools import combinations, product, permutations
from pathlib import Path
import subprocess, sys
if not __debug__:
    raise RuntimeError("Enable assertions")
p = Path(__file__).resolve().parents[1]/'criterion'
assert subprocess.check_output([sys.executable,'-B',str(p/'check.py')]) == (p/'results.txt').read_bytes()
print("Previous criterion replay matched")

def components(n, edges):
    parent=list(range(n))
    def root(a):
        while a != parent[a]:
            a=parent[a]
        return a
    for a,b in edges:
        parent[root(a)] = root(b)
    return len({root(i) for i in range(n)})

def audit(n):
    pairs=list(combinations(range(n),2))
    shapes=total=ok=0
    for mask in range(1<<len(pairs)):
        edges=[p for i,p in enumerate(pairs) if mask>>i & 1]
        if components(n, edges)!=1:
            continue
        shapes += 1
        possible={tuple((bits>>i ^ bits>>j)&1 for i,j in edges)
                  for bits in range(1<<n)}
        assert len(possible)==2**(n-1)
        for signs in product(range(2),repeat=len(edges)):
            total+=1
            lifted=[(2*i+b,2*j+(b^s)) for (i,j),s in zip(edges,signs) for b in (0,1)]
            c=components(2*n,lifted)
            assert c == 1+int(signs in possible)
            ok+=c==2
    assert ok==shapes*2**(n-1)
    print(n,shapes,total,ok,total-ok)

print("contexts connected_graphs matchings aligned obstructed")
for n in range(2,6):
    audit(n)
# Test separate, mutually exclusive exact classifications of B.
for k in range(2,9):
    profiles=list(product(range(2),repeat=k))
    assert sum(len(set(seq))==1 for seq in profiles)==2
    for seq in profiles:
        a,c=(0,)*k,(1,)*k
        assert all(x!=z for x,z in zip(a,c))
        assert len({a,seq,c})==2+int(len(set(seq))>1)
print("Shared endpoints: k=2..8, exactly 2 unanimous profiles per k")
counts={0:0,1:0,3:0}
for f,g,h in product(permutations(range(3)),repeat=3):
    fixed=sum(h[g[f[x]]]==x for x in range(3))
    assignments=sum(y==f[x] and z==g[y] and x==h[z]
                    for x,y,z in product(range(3),repeat=3))
    assert fixed==assignments
    counts[fixed]+=1
assert counts=={0:72,1:108,3:36}
print("Three alternatives per triangle, consistent single choices:",counts)
print("PASS")
