"""Confirm the review's boundary examples using just overlaps and sector signs."""
from fractions import Fraction as Q
from itertools import permutations
u=(Q(2,3),Q(2,3),Q(1,3))
v=(Q(14,15),Q(2,15),Q(1,3))
w=(Q(3,5),Q(4,5),Q(0))
def compatible(t,balanced):
    x,y,z=t
    assert x*x+y*y+z*z==1
    # Unordered x,y overlaps. At unequal magnitudes a swap reverses the normal.
    pair={(x,y,z),(y,x,-z)}
    if balanced:
        pair |= {(a,b,-c) for a,b,c in pair}
    return {r for r in pair if r[2]==z}
assert u[2]**2 == v[2]**2 == Q(1,9)
assert compatible(u,True)=={u}
assert compatible(v,True)=={v,(v[1],v[0],v[2])}
assert compatible(w,False)=={w,(w[1],w[0],w[2])}
for a,b,c in permutations([-Q(2,7),-Q(3,7),-Q(6,7)]):
    assert compatible((a,b,c),False)=={(a,b,c)}
    assert len(compatible((a,b,c),True))==2
print("equal common score 1/9, balanced candidate counts 1 and 2")
print("unequal sector magnitudes, equatorial test has 2 candidates")
print("six hub coordinate orders, unequal 1 and balanced 2")
