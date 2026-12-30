from itertools import combinations

from sympy import I, Matrix, Rational as R, conjugate, eye, simplify, sqrt


def ip(a, b):
    return simplify((a.conjugate().T * b)[0])


def fid(a, b):
    z = ip(a, b)
    return simplify(z * conjugate(z))


def projector(v):
    return v * v.conjugate().T


def outer_normal(a, b):
    # A complex orthogonal normal is the conjugate of the bilinear cross.
    n = a.cross(b).conjugate()
    return n / sqrt(ip(n, n))


def normalize(v):
    return (v / sqrt(ip(v, v))).applyfunc(simplify)


def mat_clean(m):
    return m.applyfunc(simplify)


rot = Matrix([[-R(1, 3), -2 * sqrt(2) / 3, 0],
              [2 * sqrt(2) / 3, -R(1, 3), 0], [0, 0, 1]])
a = Matrix([1, 0, 0])
h = rot * a
b = rot * h
y = Matrix([R(1, 4), -R(1, 3), sqrt(119) / 12])
z = rot * y
original = {"a": a, "h": h, "b": b, "y": y, "z": z}
edges = [("a", "h"), ("a", "y"), ("h", "y"),
         ("h", "b"), ("h", "z"), ("b", "z")]
table = {edge: fid(*(original[v] for v in edge)) for edge in edges}


def check_completion(rays, cross=None):
    assert all(ip(v, v) == 1 for v in rays.values())
    assert all(fid(x, y) != 1 for x, y in combinations(rays.values(), 2))
    assert all(fid(*(rays[v] for v in edge)) == f for edge, f in table.items())
    if cross is not None:
        assert fid(*(rays[v] for v in cross)) == fid(*(original[v] for v in cross))
    p = outer_normal(rays["a"], rays["h"])
    q = outer_normal(rays["b"], rays["h"])
    return fid(p, q)


assert check_completion(original) == 1

# With x1 as the common ray, zeta=-1 and zeta=3/4 give the same cross value.
u = normalize(a - h * ip(h, a))
n = Matrix([0, 0, 1])
assert ip(u, normalize(b - h * ip(h, b))) == -1
cosine, sine = -R(3, 4), -sqrt(7) / 4
U = projector(h) + cosine * (projector(u) + projector(n)) + sine * (n * u.T - u * n.T)
assert mat_clean(U.T * U) == eye(3)
moved = dict(original, b=mat_clean(U * b), z=mat_clean(U * z))
assert fid(a, b) == R(49, 81)
assert check_completion(moved, ("a", "b")) == R(9, 16)
assert R(1, 9) + 8 * R(3, 4) / 9 == R(7, 9)
print("Anchor bridge 49/81: identical listed and added values, normal fidelity 1 versus 9/16")

# A phase on the complement of the measured site's hinge plane fixes the site.
for cross, site, side in [(("a", "z"), "z", ("b", "z")),
                          (("y", "b"), "y", ("a", "y")),
                          (("y", "z"), "z", ("b", "z"))]:
    normal = outer_normal(h, original[site])
    U = eye(3) + (R(3, 5) + I * R(4, 5) - 1) * projector(normal)
    assert mat_clean(U.conjugate().T * U) == eye(3)
    candidates = original.copy()
    for label in side:
        candidates[label] = mat_clean(U * original[label])
    assert candidates[site] == original[site].applyfunc(simplify)
    changed = check_completion(candidates, cross)
    assert changed < 1
    print("Site bridge " + "-".join(cross) + ": all listed and added values fixed, normals differ")

aux = u
assert fid(aux, h) == 0
assert fid(aux, a) == fid(aux, b) == R(8, 9)
assert all(fid(aux, v) < 1 for v in original.values())
assert fid(aux, moved["b"]) == R(1, 2)
assert check_completion(moved) == R(9, 16)
assert mat_clean(eye(3) * moved["b"]) == moved["b"]
print("Three added comparisons attain (0, 8/9, 8/9); the tilted control fails its last saturation")
print("Both static five-ray configurations remain stationary under identity")
