"""All local marginals. Bound normalized squared null coefficients. Run without -O."""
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
    return im,link
counts=Counter()
def visit(x,y,z,depth):
    assert depth<35
    counts[depth]+=1
    a=pair(0,1,x,y,depth)
    if a is None:return
    b=pair(1,2,y,z,depth);c=pair(0,2,x,z,depth)
    if b is None or c is None:return
    im=cm(cm(a[1],b[1]),conj(c[1]))[1]
    ds=[]
    for q in [im,b[0],c[0],a[0]]:
        rem=sub(point(3844*4770*3490),square(q))
        if rem[1]<0:return
        d=add(point(72**3-72*(3844+4770+3490)),times(2,root(rem)))
        if d[1]<0:return
        ds.append(d)
    # Require positive determinants; use other three upper/lower endpoints
    # respectively in the ratio bounds. No dependency assumptions needed.
    if all(lo>0 for lo,hi in ds):
        low=sum(lo for lo,hi in ds)
        high=sum(hi for lo,hi in ds)
        if all(lo*100000>13867*(lo+high-hi) and
               hi*100000<36133*(hi+low-lo) for lo,hi in ds):
            return
    if depth>=33:raise RuntimeError('unresolved box')
    for i,j,k in product(range(2),repeat=3):
        visit(2*x+i,2*y+j,2*z+k,depth+1)
for i,j,k in product(range(4),repeat=3):visit(i,j,k,0)
print('depth counts',sorted(counts.items()))
print('total',sum(counts.values()),'max depth',max(counts))
