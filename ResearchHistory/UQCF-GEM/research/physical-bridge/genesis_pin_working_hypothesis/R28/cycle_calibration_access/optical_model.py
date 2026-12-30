"""Exact model crosswalk to Jones et al. (2020), Eqs. (1)–(4)."""
from sympy import I, Matrix, Rational as R, kronecker_product, simplify, sqrt

H, V = Matrix([1, 0]), Matrix([0, 1])
t1 = (H + V) / sqrt(2)
a = kronecker_product(H, t1)
c = kronecker_product(V, t1)
b = kronecker_product((H + V) / sqrt(2), H)

def inner(left, right):
    return simplify((left.conjugate().T * right)[0])

coincidences = []
for phase, rank in ((1, 3), (-1, 4), (I, 4)):
    d = kronecker_product((H + phase*V) / sqrt(2), V)
    assert inner(a, c) == inner(b, d) == 0
    assert Matrix.hstack(a, b, c, d).rank() == rank
    edges = [inner(x, y) for x, y in ((a, b), (b, c), (c, d), (d, a))]
    assert all(simplify(e * e.conjugate()) == R(1, 4) for e in edges)
    B = simplify(edges[0] * edges[1] * edges[2] * edges[3])
    assert B == phase * R(1, 16)
    coincidences.append(R(17, 256) - R(3, 16) * B.as_real_imag()[0])
assert coincidences == [R(7, 128), R(5, 64), R(17, 256)]
gap = coincidences[1] - coincidences[0]
assert gap == R(3, 128) and gap / R(1, 16) == R(3, 8)
print("Ideal Jones endpoint coincidence gap 3/128; optimal invariant contrast 1/16; ratio 3/8")
