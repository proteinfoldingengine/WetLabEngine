"""Verify a fresh planar realization after deleting one pair witness. Unit speed."""
from itertools import combinations,permutations
P=[[19,5,-9],[22,-22,-10],[41,12,41],[15,-4,8],[26,16,-30],
   [-4,-13,-13],[-2,16,3],[3,-1,1],[4,7,-14],[-17,-38,21],
   [-3,-17,3],[-6,-12,-33],[-22,-19,38],[-17,43,-2]]
# First five points A-E, then AB AC AD AE BC BD BE CD CE. DE omitted.
pairs=list(combinations(range(5),2))[:-1]
expected={(5+k,j) for k,pair in enumerate(pairs) for j in pair}
seen=set()
for i,j in permutations(range(14),2):
    dt,dx,dy=[b-a for a,b in zip(P[i],P[j])]
    assert dt**2!=dx**2+dy**2
    if dt>0 and dx**2+dy**2<dt**2:seen.add((i,j))
assert seen==expected
print('14 events: 18 relations, 73 incomparable pairs, no ties')
