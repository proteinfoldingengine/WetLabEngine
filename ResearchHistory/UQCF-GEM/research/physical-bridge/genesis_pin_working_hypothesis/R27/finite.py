"""R27 finite participation. Integer interval proof. Run without -O."""
from math import isqrt
from functools import lru_cache
from itertools import product
from collections import Counter
B=1<<120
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
counts=Counter()
def test(v,w):
 link=plus(base,plus(scale(point(3),cm(v[0],w[0])),scale(point(5),cm(v[1],w[1]))))
 lo,hi=add(square(link[0]),square(link[1]))
 return lo<=B*3844<=hi
leaves=[]
def visit(i,j,d):
 counts[d]+=1
 p=node(1,i,d);q=node(2,j,d)
 if p is None or q is None:return
 if not test(p,q) or not test(p,(conj(q[0]),conj(q[1]))):return
 if d>=60:
  leaves.append((i,j));return
 for a,b in product(range(2),repeat=2):visit(2*i+a,2*j+b,d+1)
for i,j in product(range(4),repeat=2):visit(i,j,0)
print('visited',sum(counts.values()),'surviving leaves',len(leaves))
# Collect survivors at common coarse ancestors. Each enclosure will be checked.
from collections import defaultdict
groups=defaultdict(list)
for i,j in leaves:groups[i>>48,j>>48].append((i,j))
print('groups',len(groups))
def div(x,y):
    if y[1]<0:return neg(mul(x,inv(neg(y))))
    return mul(x,inv(y))
def phasors(axis,chart,t):
    X=scale(times((-1)**(chart%2),inv(add(point(1),square(t)))),(sub(point(1),square(t)),times(2,t)))
    D=plus(base,scale(point(3),X))
    f=add(point(4105),times(384,X[0]))
    h=sub(point(lengths[axis]-25),f)
    rad=sub(times(100,f),square(h))
    assert rad[0]>0
    Y=scale(inv(times(10,f)),cm(D,(h,times((-1)**(chart//2),root(rad)))))
    return X,Y
def grad(v):
    x,y=v
    h=times(30,cm(x,conj(y))[1])
    return neg(add(times(384,x[1]),h)),sub(h,times(640,y[1]))
def tangent(v,t):
    a,b=grad(v)
    da=times(2,inv(add(point(1),square(t))))
    return da,neg(mul(da,div(a,b)))
def link(v):
    return plus(base,plus(scale(point(3),v[0]),scale(point(5),v[1])))
def dot(x,y):return add(mul(x[0],y[0]),mul(x[1],y[1]))
def both(v,w):return cm(v[0],w[0]),cm(v[1],w[1])
def bar(v):return conj(v[0]),conj(v[1])
def evaluate(ch,t):
    q,r=[phasors(k+1,ch[k],t[k]) for k in range(2)]
    v,w=tangent(q,t[0]),tangent(r,t[1])
    F=[];J=[]
    for sign in [1,-1]:
        u=both(q,r if sign==1 else bar(r))
        g=link(u)
        F.append(sub(add(square(g[0]),square(g[1])),point(3844)))
        a=grad(u)
        J.append([dot(a,v),times(sign,dot(a,w))])
    return F,J,q,r
def check(ch,c,width):
    f,j,_,_=evaluate(ch,[(v,v) for v in c])
    _,H,q,r=evaluate(ch,[(v-width,v+width) for v in c])
    a,b=j[0];e,d=j[1]
    det=sub(mul(a,d),mul(b,e))
    L=[[div(v,det) for v in row] for row in [[d,neg(b)],[neg(e),a]]]
    size=lambda v:max(abs(v[0]),abs(v[1]))
    eta=max(size(dot(row,f)) for row in L)
    norm=max(sum(size(sub(point(int(i==k)),dot(row,col))) for k,col in enumerate(zip(*H))) for i,row in enumerate(L))
    assert eta*B+norm*width<width*B,(eta/width,norm/B)
    return q,r,eta/width+norm/B
def share(q,r):
    # D0=D1 and D2=D3, use D1 (023) and D3 (012).
    P=both(q,r)
    def minor(A,C):
        z=cm(cm(link(A),link(both(bar(A),C))),conj(link(C)))
        return add(point(72**3-72*sum(lengths)),times(2,z[0]))
    m,n=minor(q,r),minor(P,q)
    assert m[0]>0 and n[0]>0
    return div(m,times(2,add(m,n)))
def fmt(v):return [round(w/B,13) for w in v]
def sensitivity(ch,c,width):
    # Parameter L = squared scaled overlap on 01 and 23.
    # Differentiate the reduced equations: J (dt,dv)^T=(1,1)^T.
    t=[(v-width,v+width) for v in c]
    _,J,q,r=evaluate(ch,t)
    (a,b),(e,d)=J
    det=sub(mul(a,d),mul(b,e))
    qp=scale(div(sub(d,b),det),tangent(q,t[0]))
    rp=scale(div(sub(a,e),det),tangent(r,t[1]))
    def derivative_pair(X,Y):
        U,up=X; V,vp=Y
        return both(U,V),[add(x,y) for x,y in zip(up,vp)]
    def reverse(X):
        U,up=X
        return bar(U),[neg(x) for x in up]
    def factor(X):
        (x,y),(xp,yp)=X
        w=plus(scale(times(3,xp),x),scale(times(5,yp),y))
        return link((x,y)),(neg(w[1]),w[0])
    def prod(X,Y):
        x,xp=X;y,yp=Y
        return cm(x,y),plus(cm(xp,y),cm(x,yp))
    def minor(A,C):
        g,gp=prod(prod(factor(A),factor(derivative_pair(reverse(A),C))),factor(reverse(C)))
        return add(point(72**3-72*sum(lengths)),times(2,g[0])),add(point(-72),times(2,gp[0]))
    Q=(q,qp);R=(r,rp);P=derivative_pair(Q,R)
    m,mp=minor(Q,R);n,np=minor(P,Q)
    return div(sub(mul(mp,n),mul(m,np)),times(2,square(add(m,n))))
seen=[]
labels=Counter()
for key,boxes in sorted(groups.items()):
    ch=[v>>12 for v in key]
    c=[]
    width=B>>44
    for h,axis in zip(ch,zip(*boxes)):
        lo=(min(axis)-(h<<60))*(B>>59)-B
        hi=(max(axis)+1-(h<<60))*(B>>59)-B
        c.append((lo+hi)//2)
        assert hi-lo<=width
        assert abs(c[-1])+width<B
    q,r,ratio=check(ch,c,width)
    s=share(q,r)
    # Enclosures are distinct in the dephased coordinates.
    new=[a for z in (q[0],q[1],r[0],r[1]) for a in z]
    for old in seen:
        assert any(x[1]<y[0] or y[1]<x[0] for x,y in zip(old,new))
    seen.append(new)
    assert all(z[1][0]>0 or z[1][1]<0 for z in (q[0],r[0]))
    ds=sensitivity(ch,c,width)
    assert ds[0]>0 or ds[1]<0
    def tag(v):return (10**9*v+B//2)//B
    assert tag(s[0])==tag(s[1])
    labels[tag(s[0])]+=1
    print(key,fmt(s),ratio,fmt(ds))
assert len(seen)==16 and len(labels)==8 and set(labels.values())=={2}
assert all(500000000-x in labels for x in labels)
print('billionth rounding',sorted(labels))
