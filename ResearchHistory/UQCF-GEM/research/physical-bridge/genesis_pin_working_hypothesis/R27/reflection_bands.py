"""R27. Conditional reflection and separation. Run next to finite.py with assertions.

The dephased secondary coordinates of A,B,X,Y are 1,b,X,Y.
Z=b*conj(Y), so X,Z have identical prescribed overlaps to both anchors.
All arithmetic up to printing uses finite.py outward integer intervals.
"""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

from collections import Counter
import contextlib
from functools import lru_cache
import io
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    from finite import (node, cm, conj, plus, point, square, add, mul, sub,
                        B, lengths, both, bar, link, phasors)

def norm2(w):
    return add(square(w[0]), square(w[1]))

def minus(w,z):
    return sub(w[0],z[0]), sub(w[1],z[1])

one = (point(1),point(0))

# With g(u)=64+3u1+5u2, D=g(U) and E=g(V), this row multiplies
# (3t1,5t2), where Uj-Vj=i*tj*(Uj+Vj) whenever Uj+Vj is nonzero.
# The product is |E|^2-|D|^2. A nonsingular stacked matrix rules
# out an antipodal coordinate (a zero column) and forces X=Z.
def secant(U,V,D,E):
    g = conj(plus(D,E))
    return [cm(plus(u,v),g)[1] for u,v in zip(U,V)]

def certify(anchor):
    m,n = [i for i in range(3) if i!=anchor]
    @lru_cache(120000)
    def candidate(i,j,d):
        b,x = node(anchor,i,d), node(m,j,d)
        if b is None or x is None:
            return None
        u = both(bar(b),x)
        v = link(u)
        a,c = norm2(v)
        if not a<=lengths[n]*B<=c:
            return None
        return x[:2],u,x[2],v

    # The pair check bounds all exceptions to X=Z. The diagonal
    # check bounds L when X=Z for anchors 4770 and 3490.
    count = Counter()
    def visit(i,j,k,d):
        if j>k:
            return  # symmetric in X and Z
        count[d] += 1
        assert d<=25, (i,j,k,d)
        px = candidate(i,j,d)
        if px is None:
            return
        pz = candidate(i,k,d)
        if pz is None:
            return
        X,U,D,F = px
        Z,V,E,G = pz
        s,t = both(X,V)
        if anchor==0:
            # L = 3136+192|s+1|²+320|t+1|²−15|s−t|²
            #   = 3844−192|s−1|²+320|t+1|²+15|s+t|²
            delta = norm2(minus(X[0],Z[0]))
            if (delta[1]<3*B and
                192*norm2(plus(s,one))[1]+320*norm2(plus(t,one))[1]<5*B):
                return
            if delta[0]*100>399*B and 192*norm2(minus(s,one))[1]<B:
                return
        else:
            lo,hi = norm2(link((s,t)))
            if (anchor==1 and lo>3940*B) or (anchor==2 and hi<4325*B):
                return
        a,b = secant(X,Z,D,E)
        c,e = secant(U,V,F,G)
        det = sub(mul(a,e),mul(b,c))
        if det[0]>0 or det[1]<0:
            return  # X=Z forced
        for p,q,r in product(range(2),repeat=3):
            visit(2*i+p,2*j+q,2*k+r,d+1)

    for i,j,k in product(range(4),repeat=3):
        visit(i,j,k,0)
    print(lengths[anchor],'pair checks',sum(count.values()),max(count),flush=True)
    if anchor:
        count.clear()
        def diagonal(i,j,d):
            count[d] += 1
            assert d<=25,(i,j,d)
            p = candidate(i,j,d)
            if p is None:
                return
            X,U,_,_ = p
            lo,hi = norm2(link(both(X,U)))
            if (anchor==1 and hi<4775*B) or (anchor==2 and lo>3485*B):
                return
            for r,s in product(range(2),repeat=2):
                diagonal(2*i+r,2*j+s,d+1)
        for i,j in product(range(4),repeat=2):
            diagonal(i,j,0)
        print(lengths[anchor],'diagonal checks',sum(count.values()),max(count),flush=True)
    candidate.cache_clear()
    node.cache_clear()
for anchor in range(3):
    certify(anchor)

# The same B supports both separated sectors. True roots by bracketing.
def witnesses():
    t = B//1024
    b = phasors(0,0,(t,t))
    def root(chart,index):
        a,c = index*(B>>28),(index+1)*(B>>28)
        def residual(w):
            u = phasors(1,chart,(w,w))
            return sub(norm2(link(both(bar(b),u))),point(3490))
        assert mul(residual(a),residual(c))[1]<0
        return phasors(1,chart,(a,c))
    def cycle(u):
        return cm(cm(link(b),link(both(bar(b),u))),conj(link(u)))
    # The oriented cycle through Y has the same value as that through
    # Z. Unequal real parts give unequal full Gram determinants of
    # the two intact triangles, since all three lengths agree.
    X = root(0,-268211182)
    for chart,index,low,high in [(2,-268176477,3138,3139),(1,-268184270,3846,3847)]:
        Z = root(chart,index)
        delta = norm2(minus(X[0],Z[0]))
        lo,hi = norm2(link(both(X,both(bar(b),Z))))
        assert low*B<lo<=hi<high*B
        assert (delta[1]<3*B if chart==2 else delta[0]*100>399*B)
        gap = sub(cycle(X)[0],cycle(Z)[0])
        assert gap[0]>0 or gap[1]<0
        assert (delta[1]<B//1000000 if chart==2 else delta[0]>4*B-B//1000000)
        assert (3138681*B<1000*lo<=1000*hi<3138682*B if chart==2 else
                3846707*B<1000*lo<=1000*hi<3846709*B)
        print('witness',lo/B,hi/B,'delta',delta[0]/B,delta[1]/B,
              'cycle contrast',gap[0]/B,gap[1]/B)
witnesses()
