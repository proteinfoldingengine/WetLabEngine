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


u = normalize(a - h * ip(h, a))
n = Matrix([0, 0, 1])
for eps, miss in [(R(1,9),R(7,16)),(R(2,9),R(3,4)),(R(4,9),R(1))]:
    t = 9*eps/8
    c, sn = sqrt(1-t),sqrt(t)
    U = projector(h)+c*(projector(u)+projector(n))+sn*(n*u.T-u*n.T)
    opposite = U.T
    rr = dict(original, a=mat_clean(U*a), y=mat_clean(U*y), b=mat_clean(opposite*b), z=mat_clean(opposite*z))
    assert 1-check_completion(rr)==miss
    assert fid(u,h)==0
    assert fid(u,rr["a"])==fid(u,rr["b"])==R(8,9)-eps
    assert all(fid(u,x)<1 for x in rr.values())
    assert miss == 9*eps/2-81*eps**2/16
    print("Exact inherited six-ray equality:", eps, miss)
