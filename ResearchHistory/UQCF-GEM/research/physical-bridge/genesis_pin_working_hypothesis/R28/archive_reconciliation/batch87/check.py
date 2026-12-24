"""Python 3.10+, assertions on. Entries are integer half-units."""
from itertools import product,combinations_with_replacement
assert __debug__
def run(V):
    edges=[(x,y) for x in V for y in V if y&x==y and (x^y).bit_count()==1]
    rows=[list(combinations_with_replacement([y for y in V if y&x==y],2)) for x in V]
    fixed=[]
    total=0
    for r in product(*rows):
        total+=1
        P=dict(zip(V,r))
        if any(sorted(P[a]+P[b])!=sorted((a,a,b,b)) for a,b in r): continue
        for a,b in r: assert P[a]==(a,a) and P[b]==(b,b)
        fixed.append((any(r0!=(0,0) for r0 in r),{e for e in edges if set(P[e[0]])&set(P[e[1]])}))
    unique=0
    for mask in product((0,1),repeat=len(edges)):
        E={e for e,m in zip(edges,mask) if m}
        cover={x for x,y in E}==set(V)-{0}
        assert cover== (not any(other and E<=supported for other,supported in fixed))
        unique+=cover
    print(V,total,len(fixed),2**len(edges),unique)
run([0,1,3,7])
run([0,1,2,3])
run([0,1,3,5,7])
