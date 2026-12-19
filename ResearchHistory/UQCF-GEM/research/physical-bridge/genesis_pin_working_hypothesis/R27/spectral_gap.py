"""R27. Enclose the middle frame eigenvalue for 3844 omissions."""
import contextlib
from collections import Counter
import io
from itertools import product

from gap_tails import allowed, pair, regular, rot
with contextlib.redirect_stdout(io.StringIO()):
    from finite import (node, cm, conj, plus, point, square, add, mul, sub,
                        B, scale, times, grad, bar, both, dot, phasors, link)

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
one = point(1), point(0)

def norm(z):
    return add(square(z[0]), square(z[1]))

def frame(p, q, r):
    x = plus(plus(one, p[0]), plus(q[0], r[0]))
    y = plus(plus(one, p[1]), plus(q[1], r[1]))
    w = plus(plus(one, cm(conj(p[0]), p[1])),
             plus(cm(conj(q[0]), q[1]), cm(conj(r[0]), r[1])))
    return norm(x), norm(y), norm(w), cm(cm(x, w), conj(y))[0]

def det(data, h):
    # det(100 S - h I), S = sum of the four scaled outer products.
    u,v,w,m = data
    a,b,c = 25600-h, 1200-h, 2000-h
    return sub(add(point(a*b*c), times(1920*100**3, m)),
               add(times(15*a*10000, w), add(times(320*b*10000, v), times(192*c*10000, u))))

counts = Counter()
def visit(x,y,z,d):
    counts[d] += 1
    assert d < 24, (x,y,z,d)
    if not allowed(0,1,x,y,d) or not allowed(0,2,x,z,d):
        return
    p,q,r = node(0,x,d),node(1,y,d),node(2,z,d)
    data = frame(p,q,r)
    if det(data,2090)[1]<0:
        return
    if det(data,2001)[0]>0:
        lo,hi = pair(1,2,y,z,d)[0]
        if 3843*B < lo and hi < 3848*B:
            return
    for i,j,k in product(range(2), repeat=3):
        visit(2*x+i,2*y+j,2*z+k,d+1)

def witnesses():
    # Same anchor in each interval. Verify rank five as well.
    t = B//1024
    p = phasors(0,0,(t,t))
    assert regular(grad(p)[0]) or regular(grad(p)[1])
    def root(chart,index):
        a,c = index*(B>>28),(index+1)*(B>>28)
        def residual(w):
            u = phasors(1,chart,(w,w))
            return sub(norm(link(both(bar(p),u))),point(3490))
        assert mul(residual(a),residual(c))[1]<0
        u = phasors(1,chart,(a,c))
        assert regular(dot(rot(grad(u)),grad(both(bar(p),u))))
        return u
    q = root(0,-268211182)
    for chart,index in [(2,-268176477),(1,-268184270)]:
        z = root(chart,index)
        r = both(p,bar(z))
        data = frame(p,q,r)
        assert det(data,2090)[1]<0 if chart==2 else det(data,2001)[0]>0

if __name__ == "__main__":
    witnesses()
    for x,y,z in product(range(4),repeat=3):
        visit(x,y,z,0)
    print("Spectral exclusion",sum(counts.values()),max(counts),counts)
