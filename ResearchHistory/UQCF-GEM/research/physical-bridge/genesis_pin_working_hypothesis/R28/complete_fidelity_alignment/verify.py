from itertools import combinations, permutations

from sympy import I, Matrix, Rational as Q, conjugate, eye, re, simplify, sqrt


def inner(x, y):
    return simplify((x.conjugate().T * y)[0])


def fid(x, y):
    v = inner(x, y)
    return simplify(v * conjugate(v))


def triad(x, y, z):
    return simplify(re(inner(x, y) * inner(y, z) * inner(z, x)))


def gram_det(*vectors):
    matrix = Matrix.hstack(*vectors)
    return simplify((matrix.conjugate().T * matrix).det())


def rotate(c, s):
    return Matrix([[1, 0, 0], [0, c, -s], [0, s, c]])


k = 2 * sqrt(2) / 3
p = Q(1, 12) + 2 * sqrt(2) / 9
q = Q(1, 4)
Y = (q - p / 3) / k
Z = (p - q / 3) / k
A = sqrt(1 - p**2 - Y**2)
B = sqrt(1 - q**2 - Z**2)
assert all(bool(simplify(x) > 0) for x in (Y, Z, A, B))
h = Matrix([1, 0, 0])
a = Matrix([Q(1, 3), k, 0])
b = Matrix([Q(1, 3), I * k, 0])
y = Matrix([p, Y, A])
z = Matrix([q, I * Z, B])
rays = {"h": h, "a": a, "b": b, "y": y, "z": z}
assert all(inner(x, x) == 1 for x in rays.values())
assert all(fid(x, y) < 1 for x, y in combinations(rays.values(), 2))
tile = [(a, h, Q(1, 9)), (b, h, Q(1, 9)), (a, y, q*q),
        (h, y, p*p), (h, z, q*q), (b, z, p*p)]
assert all(simplify(fid(x, y) - f) == 0 for x, y, f in tile)
assert bool(gram_det(a, h, y) > 0) and bool(gram_det(b, h, z) > 0)
print("Distinct rank-three aligned control: six inherited fidelities exact, F(a,b)=65/81")
assert fid(a, b) == Q(65, 81)

# Determine the Jacobian by differentiating Cartesian inner products at the
# aligned point. Column order is beta, psi, phi, gamma.
zero = Matrix.zeros(3, 1)
tangents = [
    {"b": Matrix([0, -k, 0]), "z": Matrix([0, -Z, 0])},
    {"z": Matrix([0, -p / k, 0])},
    {"y": Matrix([0, I * q / k, 0])},
    {"z": Matrix([0, 0, I * B])},
]
cross = [("a", "b"), ("a", "z"), ("y", "b"), ("y", "z")]
J = Matrix([[simplify(2 * re(conjugate(inner(rays[i], rays[j])) *
            (inner(t.get(i, zero), rays[j]) + inner(rays[i], t.get(j, zero)))))
            for t in tangents] for i, j in cross])
assert all(J[i,j] == 0 for i in range(4) for j in range(i+1,4))
diag = [-Q(16,81), -2*p*q/3, 2*p*q/3, 2*Y*Z*A*B]
assert all(simplify(J[i,i]-diag[i]) == 0 for i in range(4))
assert bool(simplify(J.det()) > 0)
print("Four cross-fidelities: lower triangular exact 4x4 Jacobian with positive determinant")
print("Diagonal: -16/81, -2*p*q/3, 2*p*q/3, 2*Y*Z*A*B")

# Fixed phase fails the full comparison condition; compensation is essential.
tilt = rotate(Q(3,5), Q(4,5))
assert tilt.T * tilt == eye(3)
assert fid(a, tilt*b) == Q(601,2025)
assert fid(a, tilt*b) != fid(a,b)
assert simplify(fid(tilt*b, tilt*z) - p*p) == 0
print("Reject fixed phases: F(a,b) becomes 601/2025 under a 3-4-5 tilt")

# A separate exact anchor-only comparison exercises the scalar invariant.
# It is not used as a full-table tilted solution.
beta_phase = (1 + I*sqrt(14))/sqrt(15)
tilt2 = rotate(sqrt(15)/4,Q(1,4))
b2 = tilt2*Matrix([Q(1,3),k*beta_phase,0])
assert fid(h,b2) == Q(1,9) and fid(a,b2) == Q(65,81)
assert gram_det(a,h,b) == 0 and gram_det(a,h,b2) == Q(4,81)
assert all(triad(*xs) == Q(1,81) for xs in permutations((a,h,b)))
assert all(triad(*xs) == Q(1,27) for xs in permutations((a,h,b2)))
assert all(eye(3)*x == x for x in rays.values())
print("Exact anchor-only control: real triad 1/81 -> 1/27 at fixed pairwise fidelities")
print("All six triangle-label permutations and stationary identity verified")
