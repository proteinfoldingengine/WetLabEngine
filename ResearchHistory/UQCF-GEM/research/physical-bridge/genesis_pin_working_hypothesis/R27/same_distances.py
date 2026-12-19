"""Two regular six-edge witnesses with identical distances across the gap."""
from itertools import combinations
from functools import reduce
import numpy as np
from spectral_gap import frame, det, norm, one
from finite import (B, grad, times, link, point, add, sub, inv, scale, square,
                    bar, both, mul, cm, div)

levels = (3844,4770,3490,3490,4770,3845)
seeds = [
    [(0,1740206887677), (1,1345242529239), (1,-998372775389888),
     (0,18702096981584), (1,-998272100628003), (1,-8619380597115)],
    [(1,-674424088041673), (1,-759280795203800), (0,173047409826615),
     (0,-631255744021085), (1,-959445875351550), (1,-86544324843775)]
]
def evaluate(seed, radius):
    w, d = [], []
    for chart, n in seed:
        c = n*B//10**15
        t = (c-radius,c+radius)
        a = inv(add(point(1),square(t)))
        w.append(scale(times((-1)**chart,a),(sub(point(1),square(t)),times(2,t))))
        d.append(times(2,a))
    rays = [(one,one)] + list(zip(w[::2],w[1::2]))
    F,J = [],[]
    for (i,j),l in zip(combinations(range(4),2),levels):
        u = both(bar(rays[i]),rays[j])
        F.append(sub(norm(link(u)), point(l)))
        g = grad(u)
        J.append([times((j==k//2+1)-(i==k//2+1),mul(d[k],g[k%2])) for k in range(6)])
    return F,J,rays

def minor(p,q,r):
    def minus(a,b):
        return sub(a[0],b[0]),sub(a[1],b[1])
    u = cm(minus(q[0],p[0]),minus(r[1],p[1]))
    v = cm(minus(q[1],p[1]),minus(r[0],p[0]))
    return times(960,norm(minus(u,v)))

def check(seed, low, expected):
    radius = B//10**10
    F,J,_ = evaluate(seed,0)
    _,H,rays = evaluate(seed,radius)
    # Only suggests a preconditioner. Every proof test below uses integers.
    C = np.linalg.inv([[(a+b)/(2*B) for a,b in row] for row in J])
    size = lambda v: max(abs(v[0]),abs(v[1]))
    for i,row in enumerate(C):
        A = [(int(v*B),int(v*B)) for v in row]
        def product(col):
            return reduce(add,map(mul,A,col))
        q = sum(size(sub(point(int(i==k)),product(col))) for k,col in enumerate(zip(*H)))
        assert size(product(F))*B + q*radius < radius*B
    data = frame(*rays[1:])
    lo,hi = (1999,2000) if low else (2358,2359)
    assert det(data,lo)[1]<0 and det(data,hi)[0]>0
    minors = [minor(*(rays[:i]+rays[i+1:])) for i in range(4)]
    total = reduce(add,minors)
    for m,n in zip(minors,expected):
        a,b = div(m,total)
        assert (2*n-1)*B < 2*10**6*a <= 2*10**6*b < (2*n+1)*B
    print("L",levels[-1],"middle eigenvalue in hundredths",lo,hi,
          "shares in millionths",expected)

if __name__=="__main__":
    check(seeds[0],True,[249478,250323,249673,250526])
    check(seeds[1],False,[195584,195584,304416,304416])
