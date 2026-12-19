"""R27 outer tails. Pure Python with finite.py, assertions required."""
import contextlib
import io
from functools import lru_cache
from itertools import product
from collections import Counter

with contextlib.redirect_stdout(io.StringIO()):
    from finite import (B, node, cm, plus, point, scale, base, square, add,
                        sub, times, mul, neg, div, dot, grad, bar, both, lengths)

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def rot(v):
    return neg(v[1]), v[0]

def diff(v, w):
    return sub(v[0], w[0]), sub(v[1], w[1])

def difference(p, q):
    return both(bar(p), q)

def regular(x):
    return x[0] > 0 or x[1] < 0

def hess(p, v):
    # v^T Hess(L) v for the relative phasors p.
    x, y = p
    a, b = v
    return neg(add(add(times(384, mul(x[0], square(a))),
                       times(640, mul(y[0], square(b)))),
                   times(30, mul(cm(x, (y[0], neg(y[1])))[0], square(sub(a, b))))))

def solve(g, h, r, s, det):
    # (g dot a,h dot a)=(r,s), det=g0 h1 - g1 h0
    return (div(sub(mul(r, h[1]), mul(s, g[1])), det),
            div(sub(mul(s, g[0]), mul(r, h[0])), det))

@lru_cache(120000)
def pair(i, j, x, y, d):
    p, q = node(i, x, d), node(j, y, d)
    if p is None or q is None:
        return None
    u = difference(p, q)
    z = plus(base, plus(scale(point(3), u[0]), scale(point(5), u[1])))
    return add(square(z[0]), square(z[1])), u

def allowed(i, j, x, y, d):
    data = pair(i, j, x, y, d)
    return data is not None and data[0][0] <= lengths[3-i-j]*B <= data[0][1]

@lru_cache(120000)
def frame(i, x, d):
    p = node(i, x, d)[:2]
    g = grad(p)
    n2 = add(square(g[0]), square(g[1]))
    if not regular(n2):
        return None
    v = rot(g)
    a = scale(div(neg(hess(p, v)), n2), g)
    return v, a

@lru_cache(120000)
def move(i, j, x, y, d):
    basis = frame(i, x, d)
    if basis is None:
        return None
    v, a = basis
    q = node(j, y, d)[:2]
    u = pair(i, j, x, y, d)[1]
    g, h = grad(q), grad(u)
    t = rot(g)
    det = dot(t, h)
    if not regular(det):
        return None
    w = scale(div(dot(h, v), det), t)
    r = neg(hess(q, w))
    s = sub(dot(h, a), hess(u, diff(w, v)))
    return w, solve(g, h, r, s, det)

# L within the indicated central band already has an independent realization.
bands = [(3136, 3929), (3583, 4853), (3414, 4673)]
def certify(i):
    j, k = [h for h in range(3) if h != i]
    lo, hi = bands[i]
    counts, closed = Counter(), Counter()
    critical = [[6000*B, 0], [6000*B, 0]]
    def visit(x, y, z, d):
        counts[d] += 1
        assert d < 55, (i, x, y, z, d)
        if not allowed(i, j, x, y, d) or not allowed(i, k, x, z, d):
            return
        (left, right), u = pair(j, k, y, z, d)
        low, high = i != 0 and left < lo*B, right > hi*B
        if not low and not high:
            return
        if d >= 5 and not (low and high):
            X = move(i, j, x, y, d)
            Y = move(i, k, x, z, d)
            if X is not None and Y is not None:
                g = grad(u)
                v = diff(Y[0], X[0])
                if regular(dot(g, v)):
                    closed['slope'] += 1
                    return
                acc = add(hess(u, v), dot(g, diff(Y[1], X[1])))
                if (low and acc[0] > 0) or (high and acc[1] < 0):
                    if (right-left)*10**9 <= B:
                        bounds = critical[int(high)]
                        bounds[0] = min(bounds[0], left)
                        bounds[1] = max(bounds[1], right)
                        closed['curvature'] += 1
                        return
        for a, b, c in product(range(2), repeat=3):
            visit(2*x+a, 2*y+b, 2*z+c, d+1)
    for x, y, z in product(range(4), repeat=3):
        visit(x, y, z, 0)
    if i == 0:
        critical[0] = [3136*B,3136*B]  # analytic floor and exact witness
    print(lengths[i], sum(counts.values()), max(counts), closed)
    expected = [(3136000000,3929362569),(3582222535,4853886013),
                (3413640763,4673929121)]
    distances = [(62853936,49195641),(55586406,25234777),(58438385,31367707)]
    for (a,b),m,t in zip(critical,expected[i],distances[i]):
        # Certify rounding of L and sqrt(1-L/5184) with integers only.
        assert (2*m-1)*B < 2*10**6*a <= 2*10**6*b < (2*m+1)*B
        assert (2*t-1)**2*5184*B < 4*10**16*(5184*B-b)
        assert (2*t+1)**2*5184*B > 4*10**16*(5184*B-a)
        print("  L x 10^6 rounded",m," T x 10^8 rounded",t,flush=True)
    for f in [move, frame, pair, node]:
        f.cache_clear()

if __name__ == "__main__":
    for i in range(3):
        certify(i)
