"""Exact arithmetic and structural tests. Python 3.10+, standard library."""
from pathlib import Path
import sys, io, contextlib
from itertools import product, permutations
from fractions import Fraction as F
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions required")
folder=Path(__file__).resolve().parents[1]/"kl_branch_origin"
sys.path.insert(0,str(folder))
from scan import replay,show
from witness import test
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    test()
assert buf.getvalue()==(folder/"witness.txt").read_text()
print("prior witness matched")

def topology():
    p=(-1,0,0,1,3)
    root=((0,1,3),(0,1,2,3),(0,1,3,4))
    n=0
    for perm in permutations(range(1,5)):
        g=(0,)+perm
        q=[-1]*5
        for j in range(1,5):
            q[g[j]]=g[p[j]]
        q=tuple(q)
        for order in permutations(range(3)):
            r=tuple(tuple(sorted(g[v] for v in root[i])) for i in order)
            x,y=replay(q,r)
            u,v=set(replay(q,x)),set(replay(q,y))
            m,=u&v
            l,=u-v
            h,=v-u
            a,=replay(q,l)
            b,=replay(q,h)
            assert a!=b and set(replay(q,m))=={a,b}
            assert set(replay(q,a))==set(replay(q,b))
            if not n:
                print("X Y L M N A B",*(show(z) for z in (x,y,l,m,h,a,b)))
            n+=1
    print("disjoint bypasses",n)
topology()

def colnorm(z):
    return sum(int((x*x.conjugate()).real) for x in z)
def inner(u,v):
    return sum(a.conjugate()*b for a,b in zip(u,v))

# Squared first-layer magnitudes r=c^2/n, s=d^2/m use integer
# numerators. Choose an unnormalized input (d*sqrt(n),-c*sqrt(m)).
# Then all intermediate coefficients can be evaluated as Gaussian integers.
phases=(1,-1,1j,-1j)
count=0
for a0,c0,b0,d0 in product(range(1,5),repeat=4):
    n=a0*a0+c0*c0
    m=b0*b0+d0*d0
    r,s=F(c0*c0,n),F(d0*d0,m)
    for pc,pd,pl,pn in product(phases,repeat=4):
        c,d=c0*pc,d0*pd
        middle=(a0*d,c*d-d*c,-b0*c)
        assert middle[1]==0
        out=(pl*middle[0],pn*middle[2])
        norm=d0*d0*n+c0*c0*m
        assert 1-F(colnorm(out),norm)==2*r*s/(r+s)>0
        count+=1
print("normalized-edge cancellation tests",count)
# With c=d and real positive M arms, imaginary bypasses yield
# columns (i*a+c/sqrt(2),c/sqrt(2)) and its exchange.
# Use c=sqrt(2)*j. Off-diagonal Gram error equals r, diagonal zero.
for a,j in product(range(1,21),repeat=2):
    z=(1j*a+j,j)
    n=a*a+2*j*j
    assert colnorm(z)==n and inner(z,z[::-1])==2*j*j
print("sharp symmetric defect tests",400)

# Unit path weights. Gauge fix shared routes to +1, test relative
# bypass phases on a rational grid of the unit circle. No rounding.
def circle(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
grid={circle(F(j,8)) for j in range(-32,33)}|{(F(-1),F(0))}
solutions=[]
for (a,b),(c,d) in product(grid,repeat=2):
    if 2+a+c==0 and -b+d==0:
        solutions.append((a,b,c,d))
assert solutions==[(-1,0,-1,0)]
print("equal-weight phase pairs",len(grid)**2,"solutions",len(solutions),"pure exchange")

# General unitary aggregate without a record. Gaussian integer numerators.
# Matrix rows (a,b*w),(b,-a*w); denominator sqrt(a^2+b^2).
count=0
for a,b,w in product(range(1,21),range(1,21),phases):
    x,y=(a,b),(b*w,-a*w)
    n=a*a+b*b
    assert inner(x,y)==0 and colnorm(x)==colnorm(y)==n
    z=x[0].conjugate()*y[0]
    t=x[1].conjugate()*y[1]
    assert z==-t and z*t.conjugate()==-a*a*b*b
    count+=1
print("full aggregate controls",count)
for w in (1,1j,-1):
    print("plus input, fixed 2:1 magnitudes, phase",w,"P(A)",F(colnorm((2+w,)),10))
