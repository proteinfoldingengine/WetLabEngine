"""Exact certificates of connected arcs through the interior R27 overlap bands.
Run python inner_arcs.py with NumPy and assertions enabled. Only the guesses
use floating point. SCALE, EPS, all checks in enclose(), and endpoint bounds
are Python integers. No seed accuracy or curve-tracer reliability is assumed.
"""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

from itertools import combinations
from math import factorial
import numpy as np

SCALE = 10**24
EPS = 5_000_000
TIGHT = SCALE // 10**9
EDGES = list(combinations(range(4), 2))
# Residual error <= 81*3**10 units from term rounding plus one from truncation.
assert 81 * 3**10 + 1 <= EPS and SCALE * 10**81 < factorial(81)

def trig(x):
    """Scaled cos and sin. Each is accurate to EPS/SCALE in real units."""
    assert type(x) is int and abs(x) <= 10 * SCALE
    a, b, term = SCALE, 0, SCALE
    for k in range(1, 81):
        term = term * x // (k * SCALE)
        sign = 1 if k % 4 < 2 else -1
        if k % 2:
            b += sign * term
        else:
            a += sign * term
    return a, b

def evaluate(z, d, levels):
    """Five-edge residuals, Jacobian, missing value at one rational center."""
    z = [0, 0] + z
    vals, J, angles = [], [], []
    for i, j in EDGES:
        x, y = (z[2*j+h] - z[2*i+h] for h in (0, 1))
        angles.append((x, y))
        a, b = trig(x)
        c, e = trig(y)
        g, h = trig(x-y)
        vals.append(4130*SCALE + 384*a + 640*c + 30*g)
        J.append([((k == j) - (k == i)) * s for k in (1, 2, 3)
                  for s in (-384*b-30*h, -640*e+30*h)])
    F = [v - L*SCALE for v, L in zip(vals, levels)]
    J[-1] = [500 * t for t in d]
    return F, J, angles, vals[-1]

def enclose(P, Q, A, r):
    """Uniform contraction on radius r around every interpolated center.

    A is an integer approximate inverse, scaled by SCALE. W bounds the
    row sums of |J(actual)-J(P)|. H bounds the residuals at each interpolated
    center, by the endpoint residuals plus the linear interpolation error.
    """
    assert type(r) is int and r >= TIGHT
    assert len(A) == 6 and all(len(row)==6 and all(type(v) is int for v in row) for row in A)
    F, J, angles, _ = P
    G, K, other, _ = Q
    H, W = [], []
    for k, (f, g) in enumerate(zip(F, G)):
        x, y = angles[k]
        a, b = other[k]
        u, v = a-x, b-y
        n = 1 if EDGES[k][0] == 0 else 2
        curvature = 384*u*u + 640*v*v + 30*(u-v)**2
        H.append(max(abs(f), abs(g)) + 1054*EPS + curvature // (8*SCALE) + 1)
        W.append(n * (384*(abs(u)+n*r+EPS) + 640*(abs(v)+n*r+EPS)
                      + 60*(abs(u-v)+2*n*r+EPS)))
    H.append(0)
    W.append(sum(abs(p-q) for p, q in zip(J[5], K[5])))
    for i, row in enumerate(A):
        q = sum(abs((i == k)*SCALE**2 - sum(row[j]*J[j][k] for j in range(6)))
                for k in range(6))
        q += sum(abs(t)*w for t,w in zip(row, W))
        shift = sum(abs(t)*h for t,h in zip(row, H))
        if q*r + shift*SCALE >= r*SCALE**2:
            return False
    return True

def endpoint(P, A, level, side):
    assert enclose(P, P, A, TIGHT)
    # The missing edge uses differences of two uncertain angle pairs.
    assert side*(P[3]-level*SCALE) > 1054*EPS + 2168*TIGHT

# Numerical proposals only. Changing these does not change the proof tests.
M = np.kron(np.array([[(k==j)-(k==i) for k in (1,2,3)]
                      for i,j in EDGES]),np.eye(2)).reshape((6,2,6))
def guess(z):
    x, y = (M@z).T
    a, b = -384*np.sin(x)-30*np.sin(x-y), -640*np.sin(y)+30*np.sin(x-y)
    return (4130+384*np.cos(x)+640*np.cos(y)+30*np.cos(x-y),
            (M[:,0,:]*a[:,None]+M[:,1,:]*b[:,None])[:5])

def rational(xs):
    return [int(t*float(SCALE)) for t in xs]

def proposal(z, direction, levels):
    f, J = guess(z)
    _, s, V = np.linalg.svd(J)
    d = V[-1] if V[-1]@direction >= 0 else -V[-1]
    A = [rational(row) for row in np.linalg.inv(np.vstack([J,500*d]))]
    P = evaluate(rational(z), rational(d), levels)
    return P, A, d, s[-1], f[-1]

def arc(L, start, end, direction, seed):
    m, n = [v for v in (3844,4770,3490) if v != L]
    levels = [L,m,n,n,m]
    sign = 1 if end>start else -1
    z = np.array(seed)
    P, A, d, s, value = proposal(z, direction, levels)
    endpoint(P,A,start,-sign)
    steps = 0
    while sign*(value-end) <= 0.05:
        step = min(0.03, s/1000)
        while True:
            w = z+step*d
            for _ in range(5):
                f, J = guess(w)
                w += np.linalg.solve(np.vstack([J,d]),np.append(levels-f[:5],(z-w)@d+step))
            Q, B, e, t, y = proposal(w,d,levels)
            if enclose(P,Q,A,int(step*float(SCALE)/4)):
                break
            step /= 2
            assert step>1.e-8
        z,P,A,d,s,value = w,Q,B,e,t,y
        steps += 1
        assert steps<10000
    endpoint(P,A,end,sign)
    print(L, start, end, steps, flush=True)

if __name__ == '__main__':
    arc(3844,3929,3137,[-1,0,0,0,0,0],[
        1.6484028995383593,-1.9369458350364748,0.07913451119132459,
        1.1802827622548686,1.5692683883470346,-3.1172285972913434])
    arc(4770,3583,4300,[-1,0,0,0,0,0],[
        0.6522881557172053,1.0697623950244806,2.440744731657338,
        -1.5273237272038143,-1.7884565759401325,2.597086122228295])
    arc(4770,4853,4200,[1,0,0,0,0,0],[
        0.04715336065425581,1.180141489470657,-1.5303704187403344,
        -2.106484184457166,-1.570403754515397,3.1367055125593923])
    arc(3490,3414,3900,[0,-1,0,0,0,0],[
        1.5698139651145997,-3.061466669146344,1.7333954650651817,
        -1.8839660526283768,-0.05403554059971322,1.1753902342235196])
    arc(3490,4673,3850,[0,0,1,0,0,0],[
        1.6346498360142014,-2.823839629702933,1.2062426573336427,
        2.3205478836131204,0.4284071786805589,1.1387977938635332])
