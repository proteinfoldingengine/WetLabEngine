"""Exact 7 x 7 calculations. Python 3, standard library only. Run normally."""
from fractions import Fraction as Q
from itertools import product, permutations
import json

if not __debug__:
    raise RuntimeError('Enable assertions')
L = 7
V = list(product(range(L), repeat=2))
E = [(p, a) for p in V for a in (0, 1)]


def step(p, a, d=1):
    return tuple((p[i]+(i == a)*d) % L for i in (0, 1))


def boundary(j):
    return {p: sum(j[step(p, a, -1), a]-j[p, a] for a in (0, 1)) for p in V}


def curl(j):
    return {p: j[p, 0]+j[step(p, 0), 1]-j[step(p, 1), 0]-j[p, 1] for p in V}


def face(r):
    return {(p, a): (-1)**a*(r[p]-r[step(p, 1-a, -1)]) for p, a in E}


def adj(q):
    return {p: sum(q[step(p, a, d)] for a in (0, 1) for d in (-1, 1)) for p in V}


def maps(q):
    out = []
    for _ in range(3):
        f = {(p, a): q[step(p, a, 2)]-q[step(p, a, -1)] for p, a in E}
        out.append(face(curl(f)))
        assert not any(boundary(out[-1]).values())
        q = adj(q)
    return out


def cubic(q):
    return tuple(sum(q[p]**2*(q[step(p, a)]-q[step(p, a, -1)]) for p in V) for a in (0, 1))


def rank(rows):
    pivots = {}
    for row in rows:
        r = list(map(Q, row))
        for i in range(len(r)):
            if not r[i]:
                continue
            if i not in pivots:
                pivots[i] = [x/r[i] for x in r]
                break
            r = [x-r[i]*y for x, y in zip(r, pivots[i])]
    return len(pivots)


def det3(t):
    a, b, c = t
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))


def distance(p):
    x, y = p
    return min(x, L-x)+min(y, L-1-y)


def dipole(edge):
    return boundary({e: int(e == edge) for e in E})


q = dipole(((0, 0), 0))
assert cubic(q) == (2, 0) and cubic({p: 2*q[p] for p in V}) == (16, 0)
cols = [curl(k) for k in maps(q)]
rows = {p: [c[p] for c in cols] for p in V}
ranks = [rank([rows[p] for p in V if distance(p) <= d]) for d in range(7)]
assert ranks == [0, 1, 2, 3, 3, 3, 3]
points = [(0, 1), (0, 2), (1, 2)]
matrix = [rows[p] for p in points]
assert det3(matrix) == -364
w = [6, 53, 24]
blind = {p: sum(a*b for a, b in zip(w, rows[p])) for p in V}
assert all(blind[p] == 0 for p in V if distance(p) <= 2)
assert blind[1, 2] == -91

# Check signed symmetry on a spanning family. Translation + coordinate
# exchange + reflection generate all 392 maps. Also sum the characters.
group = 0
char_sum = 0
checked = 0
for perm, signs, t in product(permutations((0, 1)), product((-1, 1), repeat=2), V):
    gp = {p: tuple((signs[i]*p[perm[i]]+t[i]) % L for i in (0, 1)) for p in V}
    ge = {}
    for p, a in E:
        b = perm.index(a)
        ge[p, a] = ((gp[p] if signs[b] == 1 else step(gp[p], b, -1), b), signs[b])
    cq = sum(gp[p] == p for p in V)-1
    cz = sum(s for e, (u, s) in ge.items() if e == u)-cq
    char_sum += cq*cz
    group += 1
    if (perm, signs, t) not in [((0,1),(1,1),(1,0)), ((0,1),(1,1),(0,1)),
                                ((1,0),(1,1),(0,0)), ((0,1),(-1,1),(0,0))]:
        continue
    for e in E:
        r = dipole(e)
        rotated = {gp[p]: r[p] for p in V}
        for first, second in zip(maps(r), maps(rotated)):
            assert all(second[u] == s*first[k] for k, (u, s) in ge.items())
        assert cubic(rotated) == tuple(signs[i]*cubic(r)[perm[i]] for i in (0, 1))
        checked += 1
assert (group, char_sum, checked) == (392, 1176, 392)
print(json.dumps(dict(size=L, group_size=group, character_sum=char_sum, freedom=char_sum//group,
    spanning_edge_generator_tests=checked, cumulative_face_counts=[sum(distance(p)<=d for p in V) for d in range(7)],
    cumulative_ranks=ranks, faces=points, matrix=matrix, determinant=det3(matrix),
    hidden_coefficients=w, first_distinguishing_value=blind[1,2],
    hidden_curls_by_increasing_y_then_x=[[blind[x,y] for x in range(L)] for y in range(L)],
    cubic_on_dipole=cubic(q)), indent=2))
