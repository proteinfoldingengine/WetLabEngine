"""Additional exact controls for R28 [242]. Run with assertions enabled beside
proportional_participation.py from 46e0a008140988e9fc38fb70cdf5114631a6ab9c.
The import runs the frozen checks before these coordinator checks.
"""
from itertools import combinations
import sympy as s
from proportional_participation import E, K, terms

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def inner(a, b):
    return s.simplify(s.trace(a * b).expand())


def zero(a):
    return all(s.simplify(x.expand()) == 0 for x in a)


# Use a projector E from [238]. A is traceless on its two-dimensional support.
# P = (E + A / sqrt(Tr(A^2)/2)) / 2 and E-P are complementary rank-one
# projectors. On a traceless contrast D their separate norm sum is
# 2 |Tr(PD)|, so its squared ratio to ||D||_1^2 = 2 Tr(D^2) is cos^2.
def counts(axis, endpoint):
    aa = inner(axis, axis)
    assert aa > 0 and axis.is_hermitian and s.simplify(axis.trace()) == 0
    assert zero(E * axis - axis) and zero(axis**2 - E * (aa / 2))
    visible = reduced = 0
    for i, j in combinations([0, 1, 2, endpoint], 2):
        diff = terms[i] - terms[j]
        dd, ad = inner(diff, diff), inner(axis, diff)
        assert dd > 0 and s.simplify(diff.trace()) == 0
        ratio2 = s.simplify(ad**2 / (aa * dd))
        assert 0 <= ratio2 <= 1
        visible += int(ratio2 != 0)
        reduced += int(ratio2 != 1)
    return visible, reduced


edge = terms[0] - terms[1]
other = terms[0] - terms[2]
normal = (s.I * (edge * other - other * edge)).applyfunc(
    lambda x: s.simplify(x.expand()))
for endpoint in (3, 4):
    flat = counts(normal, endpoint)
    aligned = counts(edge, endpoint)
    assert flat[0] == 3 and flat[1] >= 5
    assert aligned[1] == 5 and aligned[0] >= 3
    print("endpoint", endpoint, "(visible, reduced): normal", flat, "edge", aligned)

# E/10 has identical normalized states. Every unnormalized overlap gap
# scales by 1/100. This copy lies outside the fixed mass hypothesis.
assert s.simplify(terms[0].trace() / 10) < s.Rational(64485, 100000)
for i, j in combinations(range(5), 2):
    for a, b in ((i, j), (j, i)):
        gap = (K[a, a] - K[a, b]) / 100
        assert 0 < gap < s.Rational(459, 10000)
print("Scaled copy: all 20 gaps below 0.0459 outside the certificate.")
