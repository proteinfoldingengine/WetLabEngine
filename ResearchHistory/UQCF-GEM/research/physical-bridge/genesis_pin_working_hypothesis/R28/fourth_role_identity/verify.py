"""Exact checks for both findings. Run with Python 3, SymPy 1.14.0, assertions on."""
from collections import Counter
from itertools import combinations, permutations, product
from functools import lru_cache
from sympy import Matrix, Rational as R, I, eye, diag, simplify
import seed as s

BASE = '834dc7b9bb5a0ea2d5cd2b744808e819b34e735b'
LABELS = tuple(range(4))
# A face is named by the absent label.
occurs = {i: tuple(j for j in LABELS if j != i) for i in LABELS}
parts = ('000', '001', '010', '011', '012')


def name(pattern, role, face):
    return pattern[role][occurs[role].index(face)]


def forced_global(pattern):
    # Pick a version for each role. Each of six pairs must occur on some face.
    for pick in product(*(sorted(set(word)) for word in pattern)):
        if all(any(name(pattern, i, f) == pick[i] and name(pattern, j, f) == pick[j]
                   for f in LABELS if f != i and f != j) for i, j in s.EDGES):
            return True
    return False


def joins(pattern):
    return tuple((a, b) for a, b in s.EDGES if all(
        name(pattern, i, a) == name(pattern, i, b)
        for i in LABELS if i not in (a, b)))


def patterns():
    counts, forced, saved = Counter(), Counter(), {}
    for p in product(parts, repeat=4):
        cost = sum(len(set(w)) for w in p)
        counts[cost] += 1
        if forced_global(p):
            forced[cost] += 1
        elif cost <= 6:
            assert cost == 6 and joins(p) not in saved
            saved[joins(p)] = p
    # A three-edge simple graph touching all four vertices is a tree.
    trees = {t for t in combinations(s.EDGES, 3) if len(set(sum(t, ()))) == 4}
    assert sum(counts.values()) == 625 and set(saved) == trees
    assert [(counts[i], forced[i]) for i in (4, 5, 6)] == [(1, 1), (12, 12), (58, 42)]
    print('Cost 4,5,6 (total, forced global)', [(counts[i], forced[i]) for i in (4, 5, 6)])
    return saved


def pattern_of(complete):
    def word(i):
        versions, indices = [], []
        for f in occurs[i]:
            v = complete[f][i]
            index = next((k for k, w in enumerate(versions) if s.equal(v, w)), None)
            if index is None:
                index = len(versions)
                versions.append(v)
            indices.append(str(index))
        return ''.join(indices)
    return tuple(map(word, LABELS))


def distance_sq(u, v, b):
    # First-row projector trace distance squared.
    x = u[2*b, 2*b:2*b+2]
    y = v[2*b, 2*b:2*b+2]
    p, q = x.H*x, y.H*y
    assert s.equal(p*p, p) and s.equal(q*q, q)
    return simplify(((p-q)**2).trace().expand()/2)


def matrix_route():
    faces, bits = {}, {}
    for subset, (o,) in s.classify().items():
        op = s.make_face(subset, o)
        missing, = set(LABELS) - set(op)
        faces[missing], bits[missing] = op, o
    assert tuple(bits[d] for d in LABELS) == ((0,0),(1,0),(1,1),(0,1))
    print('Orientation by omitted label', [bits[d] for d in LABELS])

    @lru_cache(None)
    def attached(path):
        if len(path) == 1:
            return faces[path[0]]
        return s.align(attached(path[:-1]), faces[path[-1]])

    rows, kinds = {}, Counter()
    for tree, expected in sorted(patterns().items()):
        degree = Counter(sum(tree, ()))
        root = max(LABELS, key=degree.get)
        paths = {root: (root,)}
        for _ in range(3):
            for a, b in tree:
                if (a in paths) != (b in paths):
                    if b in paths:
                        a, b = b, a
                    paths[b] = paths[a] + (b,)
        objects = {f: attached(paths[f]) for f in LABELS}
        actual = pattern_of(objects)
        assert actual == expected
        kind = ''.join(sorted(str(len(set(w))) for w in actual))
        kinds[kind] += 1
        if degree[root] == 3:
            for b in range(2):
                for i, j in combinations(occurs[root], 2):
                    rows[root, b, i, j] = distance_sq(objects[i][root], objects[j][root], b)
    assert kinds == {'1113': 4, '1122': 12}
    print('Exact operator patterns', sorted(kinds.items()))
    return rows


# Independent Gram calculation, entered directly from #763. No phase solver or operator alignment.
G = Matrix([[1,-R(1,3),-R(1,3),-R(3,5)],[-R(1,3),1,R(1,9),R(11,15)],
            [-R(1,3),R(1,9),1,-R(1,3)],[-R(3,5),R(11,15),-R(1,3),1]])
H = Matrix([[1,-R(3,5),-R(1,3),-R(1,3)],[-R(3,5),1,-R(1,3),R(11,15)],
            [-R(1,3),-R(1,3),1,R(1,9)],[-R(1,3),R(11,15),R(1,9),1]])
ORIENT = ('00','10','11','01')


def gram_route(order):
    # Relabel the matrices, faces and orientation choices. A common bit flip cancels.
    out, counts = {}, Counter()
    for b, raw in enumerate((G,H)):
        K = raw.extract(order, order)
        assert K.rank() == 3
        assert all(K.extract(t,t).det() > 0 for t in combinations(LABELS,3))
        for d in LABELS:
            e = eye(4)[:,d]
            coeff = {}
            for k in occurs[d]:
                anchors = [i for i in LABELS if i not in (d,k)]
                A = eye(4)[:,anchors]
                v = e
                changed = ORIENT[order[d]][b] != ORIENT[order[k]][b]
                if changed:
                    v = 2*A*(A.T*K*A).inv()*A.T*K*e-e
                assert (v.T*K*v)[0] == 1 and A.T*K*v == A.T*K*e
                assert bool((K*v)[k] != K[k,d]) == changed
                counts[d] += int(changed)
                coeff[k] = v
            for i, j in combinations(occurs[d],2):
                delta = coeff[i] - coeff[j]
                r, t = sorted((order[i],order[j]))
                out[order[d],b,r,t] = (delta.T*K*delta)[0]/4
    assert set(counts.values()) == {4}
    return out


def validates(records, expected, base=BASE, n=24):
    assert base == BASE and n == 24 and len(records) == n
    assert len(dict(records)) == n and dict(records) == expected


def reject(*args, **kwargs):
    try:
        validates(*args, **kwargs)
    except AssertionError:
        return
    raise AssertionError('mutation escaped')


def controls(rows, gram):
    records = sorted(rows.items())
    validates(records, gram)
    reject(records[1:], gram)
    reject(records + records[:1], gram)
    reject(records[:-1] + records[:1], gram)
    reject([((4,0,1,2), records[0][1])] + records[1:], gram)
    reject([(records[0][0],0)] + records[1:], gram)
    reject(records, gram, base='0'*40)
    reject(records, gram, n=23)
    # Constant compatible quotient in orientation 00, then twist edge 01 by i.
    old = s.CONSTRAINTS[(0,0)]
    try:
        s.CONSTRAINTS[(0,0)] = [[(i,j,(1,0)) for i,j,q in edge] for edge in old]
        assert s.solve(range(6), (0,0)) is not None
    finally:
        s.CONSTRAINTS[(0,0)] = old
    original = {o: data[0] for o, data in s.CONSTRAINTS.items()}
    try:
        for o, data in s.CONSTRAINTS.items():
            data[0] = [(i,j,s.times((0,1),q)) for i,j,q in original[o]]
        assert all(s.solve((0,1,3),o) is None for o in s.BITS)
    finally:
        for o, data in s.CONSTRAINTS.items():
            data[0] = original[o]
    for u in (eye(4), diag(1,1,I,I)):
        assert u*s.RHO*u.H == s.RHO and u.H*u == u*u.H == eye(4)
    print('Uniform quotient, twisted 012, identity, silent phase and seven data mutations passed')


if __name__ == '__main__':
    direct = matrix_route()
    gram = gram_route(LABELS)
    controls(direct, gram)
    for order in permutations(LABELS):
        assert gram_route(order) == direct
    assert min(direct.values()) == R(8,25) and max(direct.values()) == R(8,9)
    print('24 relabelings, 24 distances each. Four of six omitted inner products change per reference.')
    print('Exceptional role | missing faces | squared distances in blocks G,H')
    for d in LABELS:
        for i,j in combinations(occurs[d],2):
            print(d, i, j, direct[d,0,i,j], direct[d,1,i,j])
