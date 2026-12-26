"""Independent matrix computation on the thirds grid. Python 3, assertions on."""
from itertools import combinations_with_replacement, product
assert __debug__
def test(V):
    edges={(x,y) for x in V for y in V if y&x==y and (x^y).bit_count()==1}
    masks=[{e for e,z in zip(edges,t) if z} for t in product([0,1],repeat=len(edges))]
    support=set()
    count=0
    choices=[]
    for x in V:
        allowed=[j for j,y in enumerate(V) if x&y==y]
        choices.append([tuple(a.count(j) for j in range(len(V))) for a in combinations_with_replacement(allowed,3)])
    for rows in product(*choices):
        if not all(sum(a*b for a,b in zip(r,c))==3*r[j] for r in rows for j,c in enumerate(zip(*rows))):continue
        count+=1
        if all(r[0]==3 for r in rows):continue
        support.add(frozenset((x,y) for x,y in edges if any(a*b for a,b in zip(rows[V.index(x)],rows[V.index(y)]))))
    for E in masks:
        assert any(E<=s for s in support)==bool(set(V[1:])-{x for x,y in E})
    print(V,count,len(masks))
for V in [[0,1,3,7],[0,1,2,3],[0,1,3,5,7]]:test(V)
