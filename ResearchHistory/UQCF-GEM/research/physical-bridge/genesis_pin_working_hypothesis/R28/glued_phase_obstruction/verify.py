"""Exact rational seam and premise controls; prior interval theorems are premises."""
from fractions import Fraction as F

L,A,B,R=F(1,16),F(7,16),F(17,32),F(1)
rows=[(L,A,F(0),F(0)),(A,B,F(0),F(-1,2)),(B,R,F(-1,2),F(-1,2))]
def valid(rows):
    if not rows or rows[0][0]!=L or rows[-1][1]!=R:return False
    for i,(lo,hi,q0,q1) in enumerate(rows):
        if lo>=hi:return False
        if i and (rows[i-1][1]!=lo or rows[i-1][3]!=q0):return False
    return True
def move(v):return -F(16,3)*(v-A)
def cut(v):
    assert L<=v<=R
    return F(0) if v<=A else move(v) if v<=B else F(-1,2)
def cay(q):return ((1-q*q)/(1+q*q),2*q/(1+q*q))
def inv(w):
    x,y=w
    assert x*x+y*y==1 and x!=-1
    return y/(1+x)
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def div(a,b):
    s=b[0]**2+b[1]**2
    assert s
    return tuple(x/s for x in mul(a,conj(b)))
assert valid(rows) and move(A)==0 and move(B)==-F(1,2)
assert not valid(rows[1:]) and not valid(rows[:1]+rows[2:])
assert not valid([rows[0],(A+F(1,1024),B,F(0),F(-1,2)),rows[2]])
assert not valid([rows[0],(A,B,F(1,100),F(-1,2)),rows[2]])
assert not valid(rows[::-1])
assert cay(F(-1,2))==(F(3,5),F(-4,5))
assert cay(F(-1,2))!=(F(-1),F(0))
assert tuple(-x for x in cay(F(-1,2)))!=(F(-1),F(0)) # fixed excluded point, not moving antipode
assert cut(L)==0 and inv(cay(F(-1)))-cut(L)<0
assert inv((F(1),F(0)))-cut(R)==F(1,2)
for v in [L,A,(A+B)/2,B,R]:
    for offset in [F(-2),F(-1,10),F(1,10),F(2)]:
        q=cut(v)+offset; w=cay(q)
        assert inv(w)-cut(v)==offset and w!=cay(cut(v)) and w!=(-1,0)
        g0=(F(3,20),F(1,5)) # exact modulus 1/4
        g=mul(g0,w)
        for u in [(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5))]:
            assert div(mul(u,g),mul(u,g0))==w
# Algebraic inverse for scaled arc u; rational span values are diagnostic, not recalibrations.
for span in [F(1,8),F(1,3),F(7,5)]:
    for v in [L,A,B,R]:
        kap=F(1,8)+v*span; d=16*v*span/(1+kap*kap)
        u=((1+d)/9,(8-d*kap)/9)
        assert d>0 and ((8-9*u[1])/(9*u[0]-1)-F(1,8))/span==v
# Anchor-zero removes phase coordinate; -1 removes finite Cayley coordinate.
for bad in [(F(-1),F(0))]:
    try:inv(bad)
    except AssertionError:pass
    else:raise AssertionError("unaligned domain accepted")
try:div((F(0),F(0)),(F(0),F(0)))
except AssertionError:pass
else:raise AssertionError("zero anchor accepted")
# At late fixed v, semicircle via -1 and upper circle avoids C(-1/2).
# Rational parameter samples confirm exact formula for two continuous arcs C(-1/t), C(1/t)
# t in (0,1] approach -1 as t -> 0+, followed by C(t) from 1 to 0.
for t in [F(1),F(1,2),F(1,100)]:
    assert -1/t<=-1 and 1/t>=1
    assert cay(-1/t)!=cay(F(-1,2)) and cay(1/t)!=cay(F(-1,2))
assert (F(-1),F(0))!=cay(F(-1,2))
print("PASS exact glued cover, 2 seams, 5 damaged covers, 20 inverse/sign and 60 gauge checks; fixed -1 distinction")
print("PASS 12 chart inverses, anchor-zero and -1 rejection, abstract cut-removal control; no prior interval replay")
