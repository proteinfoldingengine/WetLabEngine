"""Exact arithmetic controls for MINIMUM.md. No floating-point support tests."""
from fractions import Fraction as F


def require(ok):
    if not ok:
        raise AssertionError("failed exact identity")


a, b = F(8, 67), F(59, 67)
u, r = a*b, a*a+b*b
R = 2*u*u/r
t0 = a*a/(b*b)
weights = [F(i*i, 12529) for i in range(1, 34)]
require(sum(weights[:16]) == a and sum(weights[16:]) == b)


def boundary(t):
    # Rank-three family with middle block proportional to (1,t)(1,t)^T.
    s = (a*a-b*b*t*t)/(1-t*t)
    z = t*(b*b-s)
    require(R/2 <= s < a*a and 0 < z <= s)
    require(z*z == (a*a-s)*(b*b-s))
    require((b*b-s)*t == z and z*t == a*a-s)
    return s, z


def distance(ds, dz):
    return abs(ds)+max(abs(ds), abs(dz))


if __name__ == "__main__":
    s0, z0 = boundary(t0)
    require(s0 == z0 == R/2)
    require(distance(s0, z0) == R)
    require(2/r * u*u == F(445568, 15913505))
    print("R =", R, "u =", u)
    print("Product to rank-three endpoint =", distance(s0, z0))
    for digits in (2, 4, 8, 16, 32, 64):
        h = F(1, 10**digits)
        eps = u*h
        require(0 < eps < 2*eps < u)
        # Full rank, same occupation table, different exchange strengths.
        require(a*a*b*b-(2*eps)**2 > 0)
        require(distance(0, 2*eps-eps) == eps)
        # Crossing the partial transpose boundary without loss of rank.
        delta = u/2
        require((a-delta)*(b-delta) > (delta+2*eps)**2)
        require(delta**2-(delta-eps)**2 > 0 > delta**2-(delta+eps)**2)
        require(distance(-delta, delta+eps) == u+eps)
        # General entanglement boundary via 00,11 coherence.
        x = R/2+(a*a-R/2)*h
        require(R/2 < x < a*a)
        require((b*b-x)*(a*a-x)-x*x < 0)
        # Two globally incomparable supports, both arbitrarily near R.
        t = t0*(1-h)
        s, z = boundary(t)
        require((b*b-s)*(t0-t)**2 > 0 and (b*b-s0)*(t-t0)**2 > 0)
        gap = distance(s-s0, z-z0)
        require(0 < gap < h)
        # Real part of a phase e^(2i arctan h), exact chord squared.
        c, v = (1-h*h)/(1+h*h), 2*h/(1+h*h)
        require(c*c+v*v == 1)
        d2 = u*((1-c)**2+v*v)
        require(0 < d2 == 4*u*h*h/(1+h*h) < h*h)
        count = 0
        for p in weights[:16]:
            for q in weights[16:]:
                g, k = p/a, q/b
                require(0 < g < 1 and 0 < k < 1 and p+q < 1)
                # A nonzero |11> population gives four nonzero pivots.
                require((u+s)**4*(g*k*(1-g)*(1-k))**2 > 0)
                # Kernel direction on a proper pair, vacuum is present.
                require(p*q == u*g*k)
                contrast = 2*p*q*(1-c)/(p+q)
                require(0 < contrast == g*k*d2/(p+q))
                require(contrast < h*h)
                require(h*p*q*(2-p-q)/(p+q) > 0)
                count += 1
        require(count == 272)
        print(f"h=10^-{digits}: coherent, entanglement, rank-three and phase gaps < h. Pairs {count}")
    print("PASS")
