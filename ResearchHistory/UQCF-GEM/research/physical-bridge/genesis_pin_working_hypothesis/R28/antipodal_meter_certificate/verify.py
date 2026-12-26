"""Exact controls. Run: python3 -B verify.py"""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def sqrt_exact(x):
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    assert (a * a, b * b) == (x.numerator, x.denominator)
    return F(a, b)


def cross(left, right, weight):
    return sum(
        sign * other_sign * sqrt_exact(p * q) * weight(s, y)
        for (s, y, flag), (sign, p) in left.items()
        if (s, y, flag) in right
        for other_sign, q in [right[s, y, flag]]
        if p and q
    )


def metrics(w):
    left, right = w
    one = lambda s, y: 1
    meter = lambda s, y: y
    parity = lambda s, y: (-1)**s * y
    assert cross(left, left, one) == cross(right, right, one) == 1
    assert cross(left, right, one) == 0
    e = cross(left, left, lambda s, y: s)
    f = cross(right, right, lambda s, y: 1 - s)
    d = (cross(left, left, meter) - cross(right, right, meter)) / 2
    mean = (cross(left, left, parity) + cross(right, right, parity)) / 2
    phase = cross(left, right, parity)
    return e, f, d, mean + phase, mean - phase


def model(e, f, a, b):
    """Build flagged isometry by splitting each source path into meter ±1."""
    # a = M - D, b = M + D
    s = e + f
    err = a / s if s else F(0)
    correct = b / (2 - s) if s != 2 else F(0)
    masses = [[(1 - e, correct), (e, -err)], [(f, err), (1 - f, -correct)]]
    rows = []
    for j, row in enumerate(masses):
        entries = {}
        for output, (mass, signmean) in enumerate(row):
            for y in [-1, 1]:
                probability = mass * (1 + y * signmean) / 2
                assert probability >= 0
                entries[output, y, (j, output)] = (1, probability)
        rows.append(entries)
    return rows


def feasible(e, f, d, m):
    s = e + f
    return abs(m - d) <= s and abs(m + d) <= 2 - s


cases = [(F(0), F(0)), (F(9, 100), F(9, 100)), (F(1, 5), F(1, 2)),
         (F(1, 4), F(3, 4)), (F(4, 5), F(7, 10)), (F(1), F(1))]
vertices = 0
for e, f in cases:
    s = e + f
    for x, y in product((-1, 1), repeat=2):
        a, b = x * s, y * (2 - s)
        target_d, target_m = (b - a) / 2, (a + b) / 2
        assert metrics(model(e, f, a, b)) == (e, f, target_d, target_m, target_m)
        assert feasible(e, f, target_d, target_m)
        assert feasible(f, e, -target_d, -target_m)
        if x == 1:
            outside = a + F(1, 100)
            assert not feasible(e, f, (b - outside) / 2, (outside + b) / 2)
        if y == 1:
            outside = b + F(1, 100)
            assert not feasible(e, f, (outside - a) / 2, (outside + a) / 2)
        vertices += 1

# Identity on the source with a constant receiver.
identity = [{(0, 1, 0): (1, F(1))}, {(1, 1, 0): (1, F(1))}]
assert metrics(identity) == (0, 0, 0, 0, 0)

# Globally reversible source-only rotation, plus wrong-channel control.
rotated = [{(0, 1, 0): (1, F(16, 25)), (1, 1, 0): (1, F(9, 25))},
           {(0, 1, 0): (1, F(9, 25)), (1, 1, 0): (-1, F(16, 25))}]
e, f, d, plus, minus = metrics(rotated)
assert (e, f, d, plus, minus) == (F(9, 25), F(9, 25), 0, F(24, 25), F(-24, 25))
flipped = [rotated[0], {key: (-sign, p) for key, (sign, p) in rotated[1].items()}]
assert metrics(flipped) == (e, f, d, minus, plus)
assert not feasible(e, f, d, (plus + metrics(flipped)[4]) / 2)

# Antipodal certificate detects a sharp contrast where each prior bound is zero.
e = f = F(9, 100)
d, m = F(8, 25), F(1, 2)
assert metrics(model(e, f, m - d, m + d)) == (e, f, d, m, m)
assert sqrt_exact(e) * 2 == F(3, 5) > m
assert m - e - f == d
# Under the flagged construction the observed marginals are diagonal, so
# their trace distance is |D| by direct two-outcome probability difference.
left, right = model(e, f, m - d, m + d)
prob = lambda row: sum(p for (s, y, flag), (_, p) in row.items() if y == 1)
assert abs(prob(left) - prob(right)) == d
print(f"{vertices} exact corners; infeasible outward controls and label exchange")
print("identity quiet; coherent rotation K+ = 24/25, K- = -24/25")
print("substituting a second channel yields spurious mean 24/25 at D = 0")
print("e=f=9/100, K+=K-=1/2: sharp receiver floor 8/25; single probes 0")
