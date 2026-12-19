"""Outward-rounded integer certificate for an intact R27 triangle. Run with assertions."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from finite import node,cm,conj,plus,base,scale,point,square,add,sub,B
from itertools import product
from collections import Counter
counts=Counter()
def minus(z,w):return sub(z[0],w[0]),sub(z[1],w[1])
def sq(z):return add(square(z[0]),square(z[1]))
one=point(1),point(0)
def visit(i,j,d):
    counts[d]+=1
    assert d<33
    P=node(1,i,d)
    Q=node(2,j,d)
    if P is None or Q is None:return
    x,y=P[:2]
    u,v=Q[:2]
    z=plus(base,plus(scale(point(3),cm(conj(x),u)),scale(point(5),cm(conj(y),v))))
    a,b=sq(z)
    if not a<=3844*B<=b:return
    det=minus(cm(minus(x,one),minus(v,one)),cm(minus(u,one),minus(y,one)))
    if 960*sq(det)[0]>84572*B//100:return
    for p,q in product(range(2),repeat=2):visit(2*i+p,2*j+q,d+1)
for i,j in product(range(4),repeat=2):visit(i,j,0)
print(sum(counts.values()),max(counts),counts)
