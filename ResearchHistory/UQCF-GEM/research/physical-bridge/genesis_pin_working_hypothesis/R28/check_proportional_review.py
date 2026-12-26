"""Exact checks of the [242] review. Use the sibling blind_remainder.py
at e9e200427afc46acfebd400b6b36bd5ffc9686ed with assertions enabled.
Cyclic traces avoid constructing any matrix square roots.
"""
from itertools import combinations, permutations
import sympy as s
from blind_remainder import K as E, N, rho, simp

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def tr(mat):
    return s.simplify(mat.trace().expand())


def gap(effect, i, j):
    return tr(effect * rho[i] * effect * (rho[i] - rho[j]))


# An uncertified rank-two blind block collapses the Y pair.
assert N.rank() == 2 and simp(N * (rho[3] - rho[4]) * N) == s.zeros(3)
for i in (3, 4):
    gaps = [gap(N, i, j) for j in range(3)]
    print("N, endpoint", i, "gaps", gaps)
    assert -s.Rational(7, 38016) in gaps

assert E.rank() == 2 and simp(E**2 - E) != s.zeros(3)
gaps = [gap(E, i, j) for i, j in permutations(range(5), 2)]
assert min(gaps) == (8367 - 5 * s.sqrt(77)) / 37268
assert min(gaps) > s.Rational(459, 10000)
print("E2, 20 ordered comparisons, minimum", min(gaps))

# F=E rho[0] E is between zero and E. The corresponding H on the support
# is C_0, so Tr(H)=2c, Tr(H^2)=2(c^2+|v|^2). For X=C_i-C_j,
# Tr(HX)=2b v.n. The squared norm of each compression with nonpositive
# determinant is its discriminant. Compute it directly from cyclic traces.
F = simp(E * rho[0] * E)
c = tr(E * rho[0]) / 2
v2 = tr(F * rho[0]) / 2 - c**2
assert 0 < v2 <= min(c, 1 - c)**2
for i, j in combinations(range(5), 2):
    D = rho[i] - rho[j]
    b2 = tr(E * D * E * D) / 2
    assert tr(E * D) == 0 and b2 > 0
    q2 = s.simplify(v2 - tr(F * D)**2 / (4 * b2))
    assert 0 < q2 <= v2
    for A, alpha in ((F, c), (E - F, 1 - c)):
        d2 = 2 * tr(A * D * A * D) - tr(A * D)**2
        assert s.simplify(d2 - 4 * b2 * (alpha**2 - q2)) == 0
print("E2, B0 and complement, both discriminants match on all 10 pairs.")
print("All 10 separate sums strictly smaller since q^2 > 0.")
