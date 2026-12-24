"""Exact finite controls. Python 3, standard library only."""
from itertools import product,combinations
from fractions import Fraction as F
def dist2(x,y):
    return sum((a-b)**2 for a,b in zip(x,y))/4
rays=[(j,0,k) for j,k in [(1,0),(0,1),(-1,0),(0,-1)]]
rotate=lambda r:(r[2],r[1],-r[0])
dephase=lambda r:(0,0,r[2])
for a,b in combinations(rays,2):
    assert dist2(a,b)==dist2(rotate(a),rotate(b))
    assert rotate(a)!=a and rotate(rotate(a))!=rotate(a)
p,q=(F(3,5),0,F(4,5)),(F(3,5),0,F(-4,5))
assert dist2(p,q)==dist2(dephase(p),dephase(q)) and dephase(p)!=p
def tv(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))/2
states=[tuple(F(x,4) for x in r) for r in product(range(5),repeat=3) if sum(r)==4]
def collapse(r):
    return r[0]+r[2],r[1],0
assert all(collapse(collapse(x))==collapse(x) for x in states)
def test(t):
    a,b,c=t
    return ((b[0]-a[0])*(c[1]-a[1])!=(c[0]-a[0])*(b[1]-a[1])
            and all(tv(x,y)==tv(collapse(x),collapse(y)) for x,y in combinations(t,2)))
triples=list(combinations(states,3))
assert test([(F(1,2),0,F(1,2)),(0,1,0),(F(1,4),F(3,4),0)])
print(len(triples),sum(map(test,triples)))
