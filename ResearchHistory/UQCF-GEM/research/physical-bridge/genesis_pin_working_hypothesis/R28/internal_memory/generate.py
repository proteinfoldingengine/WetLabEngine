"""Direct evaluation on all 64 sites in each representation."""
from itertools import product

def alias(c,j):
    if c<2:
        return (0,0,c) if j<8 else (2,3,c)
    return (1 if j<8 else 3,c-1,c)

occupied=[(0,0,0),(0,0,1),(1,1,2),(1,2,3)]
worlds=[list(product(range(4),repeat=3)),[alias(c,j) for c in range(4) for j in range(16)]]
assert [alias(c,0) for c in range(4)]==occupied
for world in worlds:
    for axis in zip(*world):
        assert [axis.count(i) for i in range(4)]==[16]*4

def bits(m,t):
    return [(x>>i)&1 for x,i in zip(m,t)]

def sig(m,w):
    response=set()
    for t in w:
        a,b,c=bits(m,t)
        response.add(4*a+2*b+c)
    return sum(1<<x for x in response)

print("internal-memory-v1|A|B|C|common|independent|alias")
for m in product(range(16),repeat=3):
    r=[bits(m,t) for t in occupied]
    same="".join(str(t[0]) for t in r) if all(a==b==c for a,b,c in r) else "-"
    print("%x|%x|%x|%s|%02x|%02x"%(*m,same,*(sig(m,w) for w in worlds)))
