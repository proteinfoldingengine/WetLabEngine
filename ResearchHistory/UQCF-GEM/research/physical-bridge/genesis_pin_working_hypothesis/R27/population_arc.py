"""R27. Five fixed squared overlaps and one common variable writer strength.
Python 3, NumPy. All certificate inequalities use integer intervals.
"""
if not __debug__:
    raise RuntimeError("Run without -O")
import contextlib
from functools import reduce
import io
from itertools import combinations
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    from finite import (B, point, add, sub, mul, times, neg, inv, square, conj,
                        cm, scale, plus, both, bar)
from spectral_gap import frame

EDGES = list(combinations(range(4),2))
LEVELS = (3844,4770,3490,3490,4770,0)
ONE, ZERO = point(1), point(0)
ROOT = (ONE,ZERO)
def isum(s):
    return reduce(add,s,ZERO)
def dot(a,b):
    return isum(mul(x,y) for x,y in zip(a,b))
def size(x):
    return max(abs(x[0]),abs(x[1]))
def const(x):
    return x,x
def cayley(x):
    a = inv(add(ONE,square(x)))
    return scale(a,(sub(ONE,square(x)),times(2,x))), times(2,a)
def ii(z):
    return neg(z[1]),z[0]
def minus(z):
    return neg(z[0]),neg(z[1])

# Variables t, v, w, z, r, k. t indexes the slice. k=24*kappa.
def evaluate(box):
    (T,dt),(V,dv),(W,dw),(Z,dz),(R,dr) = map(cayley,box[:5])
    rays = [(ROOT,ROOT),(T,minus(V)),(ii(conj(T)),W),(ii(Z),minus(R))]
    k = box[5]
    s,a,b = sub(point(72),times(8,k)),times(3,k),times(5,k)
    F,J = [],[]
    for (i,j),target in zip(EDGES,LEVELS):
        x,y = both(bar(rays[i]),rays[j])
        u = plus((s,ZERO),plus(scale(a,x),scale(b,y)))
        F.append(sub(add(square(u[0]),square(u[1])),point(target)))
        def slope(v):
            return times(2,cm(conj(u),v)[0])
        gx,gy = slope(scale(a,ii(x))),slope(scale(b,ii(y)))
        gk = slope(plus((point(-8),ZERO),plus(scale(point(3),x),scale(point(5),y))))
        ib,ix,iy = [(j==p)-(i==p) for p in [1,2,3]]
        J.append([times(ib-ix,mul(gx,dt)),times(ib,mul(gy,dv)),
                  times(ix,mul(gy,dw)),times(iy,mul(gx,dz)),times(iy,mul(gy,dr)),gk])
    return F,J,rays

def signs(box,rays,m):
    # Sign of det(S-m I). The diagonal includes 4s>m and 4a<m here.
    k = box[5]
    s,a,b = sub(point(72),times(8,k)),times(3,k),times(5,k)
    d,e,f = [sub(times(4,h),point(m)) for h in [s,a,b]]
    assert d[0]>0 and e[1]<0
    u,v,w,p = frame(*rays[1:])
    return isum([mul(mul(d,e),f),times(2,mul(mul(s,a),mul(b,p))),
                 neg(mul(mul(d,a),mul(b,w))),neg(mul(mul(e,s),mul(b,v))),
                 neg(mul(mul(f,s),mul(a,u)))])

def certify(P,Q,radius):
    # Centers are affine. Keep the same radius at all interpolation points.
    centers = [(min(x,y),max(x,y)) for x,y in zip(P,Q)]
    box = [centers[0]]+[(a-radius,b+radius) for a,b in centers[1:]]
    if not (9*B < 10*box[-1][0] and 10*box[-1][1] < 14*B):
        return False
    # Integer endpoints are even, so midpoints are exact.
    mid = [const((x+y)//2) for x,y in zip(P,Q)]
    assert all((x+y)%2==0 for x,y in zip(P,Q))
    f,j,_ = evaluate(mid)
    _,H,rays = evaluate(box)
    # Floating point proposes a matrix only. A is enclosed exactly.
    C = np.linalg.inv([[(a+b)/(2*B) for a,b in row[1:]] for row in j[:5]])
    delta = [const((y-x)//2) for x,y in zip(P,Q)]
    D = [dot(row,delta) for row in H[:5]]
    for i,row in enumerate(C):
        A = [const(int(x*B)) for x in row]
        # Center residual via mean value. Include all six derivatives.
        shift = size(dot(A,f[:5])) + size(dot(A,D))
        q = sum(size(sub(point(int(i==l)),dot(A,col))) for l,col in enumerate(
                zip(*(row[1:] for row in H[:5]))))
        if B*shift + radius*q >= radius*B:
            return False
    # On the last portion show the larger spectral side directly.
    if P[0]>=B and signs(box,rays,25)[1]>=0:
        return False
    return True

def proposal(t, guess):
    # No proof depends on Newton convergence or floating-point decisions.
    z = np.array([t/B]+[c/B for c in guess[1:]])
    for _ in range(9):
        F,J,_ = evaluate([const(int(x*B)) for x in z])
        f = np.array([(a+b)/(2*B) for a,b in F[:5]])
        if max(abs(f))<1e-13:
            break
        j = [[(a+b)/(2*B) for a,b in row[1:]] for row in J[:5]]
        z[1:] -= np.linalg.solve(j,f)
        if max(abs(z))>4:
            return None
    return [t]+[2*int(x*(B//2)) for x in z[1:]]

def run():
    P = [0,0,0,0,0,B]
    assert max(map(size,evaluate(list(map(const,P)))[0][:5]))==0
    step = B//1024
    count = 0
    bounds = [B,B]
    for goal in [B,B+B//128]:
        while P[0]<goal:
            inc = min(step,goal-P[0])
            Q = proposal(P[0]+inc,P)
            if Q:
                length = max(abs(a-b) for a,b in zip(P,Q))
                radius = length//8
                if certify(P,Q,radius):
                    bounds = [min(bounds[0],P[-1]-radius,Q[-1]-radius),
                              max(bounds[1],P[-1]+radius,Q[-1]+radius)]
                    count += 1
                    P = Q
                    if step < B//32:
                        step *= 2
                    continue
            step //= 2
            assert step >= B//2**24
        tiny = B//10**10
        assert radius>=tiny and certify(P,P,tiny)
        if goal==B:
            assert P[-1]-tiny>B
        else:
            assert P[-1]+tiny<B
        print("t",P[0]/B,"k near",P[-1]/B,"segments",count,flush=True)
    print("k enclosure (display decimals)",bounds[0]/B,bounds[1]/B)
    return count
if __name__=="__main__":
    run()
