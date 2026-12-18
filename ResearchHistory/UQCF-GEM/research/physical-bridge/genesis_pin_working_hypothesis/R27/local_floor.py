"""Exhaustive local phase bound. Python integers, dyadic subdivisions, no floats.
Run without -O. The units of inner products are 72 times normalized units.
"""
from math import isqrt
from functools import lru_cache
from itertools import product
from collections import Counter
B=1<<60
def point(n):return n*B,n*B
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    a,b=x;c,d=y
    e=(a*c,a*d,b*c,b*d)
    return min(e)//B,-((-max(e))//B)
def times(n,x):return mul(point(n),x)
def square(x):
    a,b=x
    lo=0 if a<=0<=b else min(a*a,b*b)
    return lo//B,-((-max(a*a,b*b))//B)
def inv(x):
    a,b=x
    assert a>0
    return B*B//b,-((-B*B)//a)
def root(x):
    a,b=x
    assert b>=0
    return isqrt(max(a,0)*B),isqrt(b*B)+1
def scale(x,z):return mul(x,z[0]),mul(x,z[1])
def plus(z,w):return add(z[0],w[0]),add(z[1],w[1])
def conj(z):return z[0],neg(z[1])
def cm(z,w):
    a,b=z;c,d=w
    return sub(mul(a,c),mul(b,d)),add(mul(a,d),mul(b,c))
base=point(64),point(0)
lengths=(3844,4770,3490)
@lru_cache(None)
def node(axis,index,depth):
    # Two Cayley charts and the two intersections for the second phase.
    n=1<<depth
    assert B%n==0
    chart,j=divmod(index,n)
    t=(2*j*B//n-B,2*(j+1)*B//n-B)
    denom=add(point(1),square(t))
    X=scale(times((-1)**(chart%2),inv(denom)),(sub(point(1),square(t)),times(2,t)))
    D=plus(base,scale(point(3),X))
    f=add(point(4105),times(384,X[0]))
    h=sub(point(lengths[axis]-25),f)
    rad=sub(times(100,f),square(h))
    if rad[1]<0:return None
    Y=scale(inv(times(10,f)),cm(D,(h,times((-1)**(chart//2),root(rad)))))
    return X,Y,plus(D,scale(point(5),Y))
@lru_cache(None)
def pair(i,j,x,y,depth):
    P=node(i,x,depth);Q=node(j,y,depth)
    if P is None or Q is None:return None
    a,b,g=P;c,d,h=Q
    link=plus(base,plus(scale(point(3),cm(conj(a),c)),scale(point(5),cm(conj(b),d))))
    lo,hi=add(square(link[0]),square(link[1]))
    if not lo<=B*lengths[3-i-j]<=hi:return None
    im=cm(cm(g,link),conj(h))[1]
    lo=max(im[0],-1860*B);hi=min(im[1],1860*B)
    return (lo,hi) if lo<=hi else None
counts=Counter()
def visit(x,y,z,depth):
    assert depth<25
    counts[depth]+=1
    a=pair(0,1,x,y,depth)
    if a is None:return
    b=pair(1,2,y,z,depth)
    if b is None or pair(0,2,x,z,depth) is None:return
    lo,hi=add(a,b)
    if -1500*B<lo and hi<1500*B:return
    for i,j,k in product(range(2),repeat=3):
        visit(2*x+i,2*y+j,2*z+k,depth+1)
for i,j,k in product(range(4),repeat=3):visit(i,j,k,0)
print('depth counts',sorted(counts.items()))
print('total',sum(counts.values()),'max depth',max(counts))
print('certified |Im(B012)+Im(B023)| < 1500 in scaled units')
