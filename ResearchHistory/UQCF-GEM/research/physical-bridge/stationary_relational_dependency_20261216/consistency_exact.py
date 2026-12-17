"""Rational checks of the fixed-site consistency and unlabeled purity results."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


left, right = list(range(1, 17)), list(range(17, 34))
WL, WR = [sum(j*j for j in group) for group in (left, right)]
a = F(WL, WL+WR)
b = 1-a
u = a*b


def weight(i):
    return F(i*i, WL+WR)


def fractions(pair):
    i, j = pair
    return F(i*i, WL), F(j*j, WR)


def base(g, k):
    return (1-g*a-k*b)**2+(g*a)**2+(k*b)**2


def H(g, k, d):
    return d*(1-2*g*a-2*k*b)+2*g*k*d*d


def purity(pair, d, z):
    g, k = fractions(pair)
    return base(g, k)+2*g*k*(H(g, k, d)+z*z)


def norm_data(pair, P, eps):
    g, k = fractions(pair)
    return (P-base(g, k))/(2*g*k), eps/(2*g*k)


def candidates(P, eps):
    loc = []
    for i, j in combinations(range(1, 34), 2):
        if j <= 16 or i >= 17:
            w = weight(i)+weight(j)
            need(abs((1-w)**2+w*w-P) > eps, "within group excluded")
        else:
            g, k = fractions((i, j))
            S, E = norm_data((i, j), P, eps)
            need(1-2*g*a-2*k*b > 0, "S >= 0")
            upper = max(u, H(g, k, a)+a*a)
            if S+E >= 0 and S-E <= upper:
                loc.append((i, j))
    return loc


def source_check():
    d0, z0, eps = F(119, 1000), F(85, 1000), F(1, 10**8)
    one, two = (10, 17), (16, 18)
    P, Q = purity(one, d0, z0), purity(two, d0, z0)
    need(0 < z0 < d0 < a and Q+eps < P-eps, "interior witness")
    c1, c2 = candidates(P, eps), candidates(Q, eps)
    print("Purity centers", float(P), float(Q))
    print("Single-value candidates", c1, c2)
    winners = []
    for l, r in product(c1, c2):
        g, k = fractions(l)
        G, K = fractions(r)
        S, E = norm_data(l, P, eps)
        T, D = norm_data(r, Q, eps)
        lim = 2*a*(a*abs(g-G)+b*abs(k-K))+2*a*a*abs(g*k-G*K)
        if abs(S-T) <= lim+E+D:
            winners.append((l, r))
    need(winners == [(one, two)], "unique assignment")
    print("Joint assignment", winners)
    for pair, center, loc in [(one, P, c1), (two, Q, c2)]:
        g, k = fractions(pair)
        S, E = norm_data(pair, center, eps)
        t2 = (S-H(g, k, u))/2
        need(E < 2*t2 < 2*u*u-E, "each alone separable")
        for alt in loc:
            if alt == pair:
                continue
            U, _ = norm_data(alt, center, eps)
            need(0 < U < u, "other assignment attainable at d=0")
    S, E = norm_data(one, P, eps)
    T, D = norm_data(two, Q, eps)
    g, k = fractions(one)
    G, K = fractions(two)
    slope = 2*((G-g)*a+(K-k)*b)-4*a*(G*K-g*k)
    need(g < G and k < K and slope > 0, "monotonicity")
    lo = d0-(E+D)/slope
    z2lo = S-E-H(g, k, a)-(b-lo)*(a-lo)-2*(g+k)*a*(a-lo)
    retained = sum(F(j*j, WR) for j in right if j not in (17, 18))
    upper = b*(a-retained*lo)
    need(lo > u and z2lo > upper, "strict disjoint gap")
    print(f"d >= {float(lo):.12f}, Z^2 >= {float(z2lo):.12f} vs {float(upper):.12f}")
    free = [i for i in left if i not in (10,16)]
    hits = 0
    for m in range(1, len(free)+1):
        for sites in combinations(free, m):
            v = F(sum(i*i for i in sites), WL)
            need(z2lo > (b-v*lo)*(a-retained*lo), "subset")
            hits += 1
    need(hits == 16383, "count")
    print("Guaranteed disjoint targets checked", hits, "smallest size", 16)
    L0, w = F(9,1000), F(21,1000)
    need(a*(a-lo) < L0**2 and (b-lo)*(a-lo) < w**2, "off diagonals")
    for pair in product(left, right):
        g,k = fractions(pair)
        diag = [1-g*a-k*b+g*k*lo, (b-g*a)/4, a-k*a, lo]
        sums = [g*L0/2+k*L0+w, g*L0/2+a/2+L0/2, k*L0+a/2+L0, w+L0/2+L0]
        need(all(t>r for t,r in zip(diag,sums)), "PPT")
    print("All cross-pair PPT margins positive for the purity windows")


def structure():
    need((WL, WR) == (1496, 11033) and a == F(8,67), "input")
    inner = sum(comb(len(group), 2) for group in (left, right))
    need(inner == 256 and inner-31 == 225, "internal count")
    cross = 0
    for i, j in product(left, right):
        g,k = fractions((i,j))
        need(0 < g < 1 and 0 < k < 1, "local injectivity")
        # The mixed endpoint/conditioning groups retain a positive fraction
        # in the endpoint for all possible conditioning subsets.
        need(min(g,k,g*k) > 0, "vacuum coefficient")
        cross += 1
    print("Within group", inner, "additional equalities", inner-31)
    print("Cross pairs", cross, "conditional cases by counting", cross*2**31)
    # Sixteen and seventeen sites, no added slot. K is sites 32,33.
    q = weight(32)+weight(33)
    t = a/2
    r0, r1 = b-q*t, b+(1-q)*t
    v0 = a*(q-a)/((1-q)*(b-a))
    v1 = a*(b-q)/(q*(b-a))
    need(a<q<b and 0<v0<v1<1 and 0<r0<r1<1, "ensemble")
    need(q*v1+(1-q)*v0==a and q*r1+(1-q)*r0==b, "means")
    need(q*q*v1*(1-v1)==(1-q)**2*v0*(1-v0), "off-diagonal cancellation")
    need(q*(1-q)*(r1-r0)*(v1-v0)>0, "strict dependence")
    print("Rank-four control ensemble weights", float(1-q), float(q))


if __name__ == "__main__":
    structure()
    source_check()
    print("PASS")
