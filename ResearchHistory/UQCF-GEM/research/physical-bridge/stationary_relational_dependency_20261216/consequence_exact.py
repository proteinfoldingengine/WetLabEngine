"""Exact compatibility checks. No floating point decisions."""
from fractions import Fraction as F
from collections import Counter
from math import comb
from bisect import bisect_left


def need(test, name):
    if not test:
        raise ArithmeticError(name)


def sums(start, stop):
    vals = [0]
    for j in range(start, stop):
        vals += [x+j*j for x in vals]
    return sorted(vals[1:])


def strictly_below(x, y, z):
    # sqrt(x) + sqrt(y) < z, for nonnegative inputs
    return z > 0 and z*z > x+y and (z*z-x-y)**2 > 4*x*y


a, b = F(8, 67), F(59, 67)
u = a*b
d, z = F(119, 1000), F(1, 20)
x, y = b-d, a-d
need(0 < z < u < d < a and x*y < z*z, "joint and single controls")
L, R = sums(1, 17), sums(17, 34)
need((len(L), len(R), L[-1], R[-1]) == (65535, 131071, 1496, 11033), "sets")
need(F(L[-1], L[-1]+R[-1]) == a, "means")
# Monotone in right weight. Include all multiplicities, without 8.6e9 loops.
RH = [a-d*F(r, R[-1]) for r in reversed(R)]


def counts(z2):
    result = Counter()
    for l, multiplicity in Counter(L).items():
        limit = z2/(b-d*F(l, L[-1]))
        result[bisect_left(RH, limit)] += multiplicity
    return result


main = counts(z*z)
need(main == {1: len(L)}, "all nonempty left with full right only")
need(b*y < z*z < (b-d)*(a-d*F(R[-2], R[-1])), "strict margins")
print("Mixed subsets", len(L)*len(R), "forced", len(L), "minimal", 16, "size", 18)
print("Endpoint bounds for Z squared", float(b*y), float(z*z), float((b-d)*RH[1]))
# Retain group entanglement, drop the value of Z only.
weak2 = x*y + d*y/(2*L[-1])
need(x*y < weak2 < d*d and counts(weak2) == {0: len(L)-1, 1: 1}, "weak case")
print("Weaker Z squared", weak2, "only full 33-site set forced among mixed subsets")
# Uniform strict diagonal dominance on all proper cross-pair PTs.
q = F(7, 1000)
w = F(18, 1000)
need(d*y < q*q and x*y < w*w, "coherence bounds")
for i in range(1, 17):
    for j in range(17, 34):
        g, k = F(i*i, L[-1]), F(j*j, R[-1])
        diag = [1-g*a-k*b+g*k*d, (b-g*d)/4, a-k*d, d]
        rows = [g*q/2+k*q+w, g*q/2+d/2+q/2, k*q+d/2+q, w+q/2+q]
        need(all(D > s for D, s in zip(diag, rows)), "proper pair")
        need(d > u and g*k*(d-u) > 0, "positive covariance")
print("All 272 pairs pass exact uniform separability and positive covariance bounds")
# Three-qubit margin via squared rational inequalities.
D, Z = F(11935, 100000), F(81, 1000)
Y = a-D
eps = F(1, 500)
need(strictly_below(a*(u+eps)/2, (a*a+eps)*Y, Z), "forced BC")
need(min(b-7*D/4, a-3*Y/2, D, Y) > 0 and 5*D/4*(a-3*Y/2) > 2*Z*Z,
     "joint witness positive definite")
# d-only diagonal or weaker Z via one off-diagonal term in symmetric basis.
for t in (D, d):
    h = a-t
    need(0 < h/2 < min(a*a, u) and 0 < a-3*h/2 < b*b and
         (u-h/2)*(a-3*h/2) > 2*z*z and z*z > (a-t)*(b-t), "weaker example")
r = a*a/4
s, t = (u-r)*(a-r)/2, a*a*r/2
need(min(b*b-a+r, u-r, a-r, r, a*a, u) > 0 and
     (s+t > Z*Z or 4*s*t > (Z*Z-s-t)**2), "Z control")
print("Three-qubit product excluded through distance 1/500, all controls feasible")


def extension(k):
    return (x+b/k)*(y+a/k)


k = 42
need(extension(k+1) < z*z < extension(k), "upper limit")
c = (k*y+a)/(k*x+b)
mu, h = k*d/b, (b+a/c)/((k+1)*b)
prob = {21: F(21, 20)*(22*(1-h)-(mu-1)), 22: F(22, 21)*((mu-1)-21*(1-h))}
prob[1] = 1-sum(prob.values())
P = {l: b*val for l, val in prob.items()}
Q = {l: c*(k+1-l)*v/l for l, v in P.items()}
need(min(*P.values(), *Q.values()) > 0, "sector weights")
need(sum(P.values()) == b and sum(Q.values()) == a, "A fixed")
need(sum(l*v for l, v in P.items()) == k*d and
     sum((l-1)*v for l, v in Q.items()) == k*y, "all diagonals")
# Each coherence equals sqrt(c) (k+1-l) P_l / k before common scaling.
need(c*(sum((k+1-l)*v for l, v in P.items())/k)**2 == extension(k), "attained")
for l in P:
    # Dicke marginal matrix element squared by combinatorial contraction.
    need(F(comb(k-1, l-1)**2, comb(k, l)*comb(k, l-1)) == F(l*(k+1-l), k*k), "Dicke")
print("k=42 witness sector probabilities", [round(float(prob[l]), 10) for l in sorted(P)])
print("Upper bounds squared at 42 and 43", extension(42), extension(43))
print("PASS")
