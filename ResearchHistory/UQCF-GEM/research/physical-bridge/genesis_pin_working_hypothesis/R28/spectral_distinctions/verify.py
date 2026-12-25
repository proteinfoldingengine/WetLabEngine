from itertools import permutations,combinations
from fractions import Fraction as F
def check(w):
    n=len(w)
    p=sum(w)
    events=[set(i for i in range(n) if mask>>i&1) for mask in range(1,2**n-1)]
    def mass(E):return F(sum(w[i] for i in E),p)
    hits=[(A,B) for A,B in combinations(events,2) if mass(A&B)==mass(A)*mass(B)]
    return len(hits)
for w,count in [((6,3,2,1),8),((7,3,2,1),0)]:
    assert sum(a*d==b*c for a,b,c,d in permutations(w))==count
    assert check(w)==count//2
    assert check((w[1],w[0],*w[2:]))==count//2
assert F(9,12)*F(8,12)==F(6,12)
for n,p in enumerate([5,7,11,17,23,29,37],2):
    assert check(list(range(1,n))+[p-n*(n-1)//2])==0
assert check([2,3,4])==0
print("PASS placements 8/24 and 0/24, binary events, permutation, rank 3 and prime totals for ranks 2-8")