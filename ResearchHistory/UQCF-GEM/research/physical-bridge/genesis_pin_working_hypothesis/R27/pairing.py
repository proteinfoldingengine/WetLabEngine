"""Exact pair test. The first three helpers use scaled intervals. Run without -O."""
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
closed=Counter()
def size(a):return max(abs(a[0]),abs(a[1]))
def reference(P,Q,R):
    # The 01 and 23 links sit close to (1,-1), and 02 near (+/-i,1).
    x,y=P[:2]
    v,w=cm(conj(Q[0]),R[0]),cm(conj(Q[1]),R[1])
    return (min(x[0][0],v[0][0],-y[0][1],-w[0][1])*1000>996*B and
            (Q[0][1][0]*100>99*B or Q[0][1][1]*100< -99*B)
            and Q[1][0][0]*100>99*B)
def regular(P,Q,R):
    # The two pairs Q and R shift by the SAME vector of angles
    # to P/R and P/Q. Test injectivity along those segments.
    x,y=P[:2]
    dx=cm(cm(Q[0],R[0]),conj(x))
    dy=cm(cm(Q[1],R[1]),conj(y))
    if min(dx[0][0],dy[0][0])<=0:return False
    # |angle| <= 2 |sin(angle)| in the open right half-plane.
    h=2*size(dx[1]);k=2*size(dy[1])
    def grad(T):
        v,w=T[:2]
        m=add(v[1],(-h,h));n=add(w[1],(-k,k))
        l=add(cm(v,conj(w))[1],(-h-k,h+k))
        return add(times(384,m),times(30,l)),sub(times(640,n),times(30,l))
    a,b=grad(Q);c,d=grad(R)
    det=sub(mul(a,d),mul(b,c))
    return det[0]>0 or det[1]<0

def visit(x,y,z,depth):
    assert depth<35
    counts[depth]+=1
    a=pair(0,1,x,y,depth)
    if a is None:return
    b=pair(1,2,y,z,depth);c=pair(0,2,x,z,depth)
    if b is None or c is None:return
    P,Q,R=node(0,x,depth),node(1,y,depth),node(2,z,depth)
    if reference(P,Q,R):
        closed['reference']+=1
        return
    if regular(P,Q,R):
        closed['exchange']+=1
        return
    if depth>=22:
        print('fail',x,y,z,depth)
        for T in (P,Q,R):print([[round(q/B,7) for q in a] for a in T[:2]])
        raise RuntimeError('unresolved')
    for i,j,k in product(range(2),repeat=3):
        visit(2*x+i,2*y+j,2*z+k,depth+1)
for i,j,k in product(range(4),repeat=3):visit(i,j,k,0)
print('depth counts',sorted(counts.items()))
print('total',sum(counts.values()),'max depth',max(counts),closed)
