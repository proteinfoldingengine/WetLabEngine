"""Python 3.10+, assertions enabled. Exact rational effects and finite graph controls."""
from fractions import Fraction as F
from itertools import product, combinations
assert __debug__
h=F(1,2)
I=((1,0),(0,1))
z=((1,0),(0,0))
one=((0,0),(0,1))
plus=((h,h),(h,h))
mixed=((h,0),(0,h))
def tr(a,b):
    return sum(a[i][j]*b[j][i] for i,j in product(range(2),repeat=2))
assert tr(z,plus)==tr(mixed,plus)==h
assert tr(one,z)==0 and tr(one,plus)==h and tr(one,mixed)==h
assert tr(I,z)==tr(I,plus)==1
assert h*h==F(1,4)
# A tree with common minimal view 0. Each bit denotes an optional vertex.
# A coordinate for each graph edge plus a private coordinate per input
# realizes every graph by commuting states.
def run(views):
    pairs=list(combinations(views,2))
    counts=[0,0,0]
    for m in range(1<<len(pairs)):
        edges=[e for j,e in enumerate(pairs) if m>>j&1]
        supports={x:{('private',x)}|{e for e in edges if x in e} for x in views}
        unique=True
        for a in views[1:]:
            forbidden=[x for x in views if a&x!=a]
            blocked=any(supports[a]&supports[x] for x in forbidden)
            # Projection onto the support of a, with the remainder sent to 0.
            p={x:F(len(supports[a]&supports[x]),len(supports[x])) for x in views}
            assert p[a]==1 and (all(p[x]==0 for x in forbidden))==(not blocked)
            if not blocked:
                unique=False
                assert all(q*p[a]+(1-q)*p[0]==q for q in p.values())
        covered=all(any(a&x==x and (a^x).bit_count()==1 and supports[a]&supports[x] for x in views) for a in views[1:])
        assert not covered or unique
        counts[0]+=1
        counts[1]+=unique
        counts[2]+=covered
    print(views,counts)
for v in ([0,1,3,7],[0,1,2,3],[0,1,3,5,7]):run(v)
