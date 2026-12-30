from itertools import combinations

from sympy import Matrix, Rational as Q, eye, simplify, sqrt


def dot(a, b):
    return simplify(a.dot(b))


def projector(v):
    return v * v.T


def fidelity(a, b):
    return simplify(dot(a, b) ** 2)


def table(rays, edges):
    return {frozenset((a, b)): fidelity(rays[a], rays[b]) for a, b in edges}


def distinct(rays):
    for a, b in combinations(rays.values(), 2):
        assert fidelity(a, b) != 1


def geometry(count):
    rot = Matrix([[-Q(1, 3), -2 * sqrt(2) / 3, 0],
                  [2 * sqrt(2) / 3, -Q(1, 3), 0], [0, 0, 1]])
    a = Matrix([1, 0, 0])
    b = Matrix([Q(1, 4), -Q(1, 3), sqrt(119) / 12])
    rays = {("x", 0): a}
    edges = []
    tiles = []
    for i in range(count):
        left, right, site = ("x", i), ("x", i + 1), ("y", i)
        a_next = (rot * a).applyfunc(simplify)
        rays[right], rays[site] = a_next, b
        edges.extend(((left, right), (left, site), (right, site)))
        tiles.append((left, right, site))
        a, b = a_next, (rot * b).applyfunc(simplify)
    return rays, edges, tiles


def quarter_turn(axis, point):
    return (axis * dot(axis, point) + axis.cross(point)).applyfunc(simplify)


small, middle = Q(1, 16), Q(1, 9)
large = (Q(1, 12) + 2 * sqrt(2) / 9) ** 2
assert bool(large > Q(3, 20)) and bool(large < Q(1, 6))
assert middle - small > Q(1, 32) and Q(3, 20) - middle > Q(1, 32)
gap = (Q(3, 4) - (small + middle + Q(1, 6))) / 3
assert gap == Q(59, 432) and gap > Q(1, 8)
floor = 1 - (small + Q(1, 6)) / (Q(3, 4) - middle)
assert floor == Q(59, 92)
assert 1 - (small + Q(1, 6) + Q(1, 8)) / (Q(3, 4) - middle - Q(1, 16)) == Q(32, 83)

for n in (2, 3, 5):
    rays, edges, tiles = geometry(n)
    assert all(dot(v, v) == 1 for v in rays.values())
    distinct(rays)
    calc = table(rays, edges)
    degrees = {v: sum(v in e for e in calc) for v in rays}
    assert len(calc) == 3 * n and max(degrees.values()) == 4
    cliques = {frozenset(s) for s in combinations(rays, 3)
               if all(frozenset(e) in calc for e in combinations(s, 2))}
    assert cliques == {frozenset(t) for t in tiles}
    rename = dict(zip(rays, reversed(range(len(rays)))))
    reversed_rays = {rename[label]: v for label, v in reversed(list(rays.items()))}
    relabeled = table(reversed_rays, [(rename[a], rename[b]) for a, b in reversed(edges)])
    assert relabeled == {frozenset(rename[v] for v in e): f for e, f in calc.items()}
    for a, b, z in tiles:
        assert calc[frozenset((a, b))] == middle
        assert calc[frozenset((a, z))] == small
        assert simplify(calc[frozenset((b, z))] - large) == 0
        assert simplify(Matrix.hstack(rays[a], rays[b], rays[z]).det() ** 2) == Q(119, 162)
        normal = rays[a].cross(rays[b])
        assert simplify(fidelity(normal, rays[z]) / dot(normal, normal)) == Q(119, 144)
    # After deleting the middle edges the remaining supplied graph is one path.
    path = [("x", 0)]
    for i in range(n):
        path.extend((("y", i), ("x", i+1)))
    assert {frozenset(e) for e in zip(path, path[1:])} == {e for e in calc if calc[e] != middle}
    if n == 2:
        hinge = rays[("x", 1)]
        tilted = dict(rays)
        for label in (("x", 2), ("y", 1)):
            tilted[label] = quarter_turn(hinge, tilted[label])
        assert table(tilted, edges) == calc
        assert all(dot(v, v) == 1 for v in tilted.values())
        distinct(tilted)
        a, b, _ = tiles[0]
        u, v, _ = tiles[1]
        first = tilted[a].cross(tilted[b])
        second = tilted[u].cross(tilted[v])
        assert dot(first, second) == 0
        assert dot(first, first) == dot(second, second) == Q(8, 9)
        # A projector from one tile does not become a shared reference.
        assert projector(first) != projector(second)
        assert (eye(3) * tilted[("y", 1)]).applyfunc(simplify) == tilted[("y", 1)]
    print(f"m={n}: distinct normalized qutrit rays, {len(calc)} fidelities, degree 4, relabeling and deletion path")
print("two-cell quarter turn: all listed values unchanged; local normals orthogonal")
print(f"qubit gap > {gap}; residual > {floor} exact and > 32/83 at error <= 1/16")
