"""Exact sign certificate for the sharp 7 by 7 result. Standard Python 3.10+."""
from fractions import Fraction as Q
from math import comb
from itertools import product
import json

def plus(x,y):
    return x[0]+y[0],x[1]+y[1]
def mul(x,y):
    z=[a*b for a,b in product(x,y)]
    return min(z),max(z)
def poly(x):
    return x**3+x**2-2*x-1
def pt(t):
    return (Q(t),Q(t))
boxes=[(Q(124,100),Q(125,100)),(Q(-45,100),Q(-44,100)),(Q(-181,100),Q(-180,100))]
for lo,hi in boxes:
    assert lo<hi and poly(lo)*poly(hi)<0
# c_j = 2 cos(2 pi j/7) in decreasing order. At the corner the index is 3j.
c=[pt(2),boxes[2],boxes[0],boxes[1]]
def weight(i,j):
    assert 0<=i<=j<=3
    if not j:return pt(1)
    if not i:return mul(pt(2),c[j])
    return mul(pt(1 if i==j else 2),mul(c[i],c[j]))
order=[[(3,3)],[(0,3)],[(2,2)],[(2,3)],[(1,3)],[(0,1)],[(1,1),(0,2)],[(1,2)],[(0,0)]]
assert sorted(sum(order,[]))==[(i,j) for i in range(4) for j in range(i,4)]
out=[]
total=pt(0)
start=[(-1)**i*comb(8,i) for i in range(9)]
for i,block in enumerate(order):
    w=pt(0)
    for x in block:w=plus(w,weight(*x))
    total=plus(total,w)
    assert mul(pt((-1)**i),w)[0]>0
    if i<8:
        assert mul(pt((-1)**i),total)[0]>0
        assert sum(start[:i+1])==(-1)**i*comb(7,i)
    out.append(dict(orbits=block,weight_interval=list(map(str,w)),prefix_interval=list(map(str,total))))
assert total[0]<0<total[1]
# Exact cancellation of the total by counting all frequency residues at the corner.
freq=set()
for a,b in sum(order,[]):
    for x,y in [(a,b),(b,a)]:
        for s,t in product([-1,1],repeat=2):
            freq.add((s*x%7,t*y%7))
assert len(freq)==49
assert [sum(3*(x+y)%7==i for x,y in freq) for i in range(7)]==[7]*7
moments=[sum(Q(i,8)**k*v for i,v in enumerate(start)) for k in range(9)]
assert moments[:8]==[0]*8 and moments[8]==Q(40320,8**8)
print(json.dumps(dict(corner_weights_scaled_by=49,ordered_blocks=out,exact_total=0,
                      initial_moments=list(map(str,moments))),indent=2))
