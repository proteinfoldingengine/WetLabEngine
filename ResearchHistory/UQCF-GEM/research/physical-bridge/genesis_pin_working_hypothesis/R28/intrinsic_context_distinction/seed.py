"""Genesis Pin | Independent check of the four-role example, 30 December 2026.

Run with Python 3 and SymPy 1.14.0, assertions enabled. No external files.
Input data and orientation convention are from WetLabEngine #763 and #764.
https://github.com/proteinfoldingengine/WetLabEngine/pull/763
https://github.com/proteinfoldingengine/WetLabEngine/pull/764
Evidence 301575d300183f37e06a497237fe8bd3122f3e11
Grok's assessment of #764 is at
https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8232440641

Part 1 independently checks the 64 subsets in all four orientations. It
retains the two full labeled rank-three Gram matrices, given here by their
frames. It uses exact integer phase equations instead of the forest criterion.

Part 2 is a follow-up check by GPT, outside the cited independent review.
Each triangular context has three role operators on the original C^4. Pair
data fix magnitudes in both blocks and the entrywise ratio between them.
Row phases shared by the blocks and a common block-diagonal right factor
per face preserve these data. No extra cross-context moments are prescribed.

Minimum number of assignments, counting distinct (role, operator) pairs.
Four would be a global realization, ruled out by Part 1. Five would split
just one role into two versions among its three faces. Two faces would then
use the same version. Between them those faces supply all three incident
edges. The opposite face supplies the other three, again giving a forbidden
global realization. Part 2 attains six by using one operator for each role
on a reference face and three versions of the remaining role. Each choice
of the reference face is checked.

The count concerns a static description using the specified pair classes.
It counts neither physical systems nor events. Its proof relies on the given
two-block model and its four-orientation classification. Additional constraints
on cross-context products or fixed absolute frames could change the answer.
"""

from collections import Counter
from itertools import combinations, product
from math import gcd

from sympy import I, Matrix, Rational, conjugate, diag, eye, simplify, sqrt

if not __debug__:
    raise RuntimeError("Run without -O so that all assertions are checked.")


# The six triples below are in lexicographic edge order.
EDGES = list(combinations(range(4), 2))
BITS = list(product([0, 1], repeat=2))
FRAMES = ((0, 1 + I, 1 - I, 2*I), (0, 2, -1 + I, 1 + I))
SPEC = (
    (1, 1, 1), (1, 1 - I, 1), (1, 1, 1),
    (3 - 4*I, 2 + I, 13 - 9*I), (1, 1 - I, 1 - I),
    (3 + 4*I, 13 - 9*I, 2 + I),
)
RHO = diag(*(Rational(x, 8) for x in (3, 3, 1, 1)))


def canonical(a, b):
    """A primitive Gaussian integer on the same positive ray."""
    divisor = gcd(a, b)
    assert divisor != 0
    return a // divisor, b // divisor


def times(*factors):
    a, b = 1, 0
    for c, d in factors:
        a, b = a*c - b*d, b*c + a*d
    return canonical(a, b)


def star(pair):
    return pair[0], -pair[1]


def ray(value):
    parts = value.expand().as_real_imag()
    assert all(v.is_Integer for v in parts)
    return canonical(*map(int, parts))


def frame(z):
    # Positive denominators can be dropped while comparing phases.
    return Matrix([[1, z], [-conjugate(z), 1]])


def frames(orientation):
    return [
        [frame(conjugate(z) if bit else z) for z in group]
        for bit, group in zip(orientation, FRAMES)
    ]


def build(orientation):
    first, second = frames(orientation)
    result = []
    for (i, j), (t, u, v) in zip(EDGES, SPEC):
        x = first[j] * first[i].H
        y = second[j] * second[i].H
        entries = []
        for r, s in BITS:
            target = t * conjugate(v)**r * u**s
            q = ray(target * x[r, s] * conjugate(y[r, s]))
            entries.append((2*i + s, 2*j + r, q))
        result.append(entries)
    return result


CONSTRAINTS = {o: build(o) for o in BITS}


def solve(subset, orientation):
    """Solve all relative phases by merging components of the eight row labels."""
    component = list(range(8))
    phase = [(1, 0)] * 8
    for edge in subset:
        for a, b, q in CONSTRAINTS[orientation][edge]:
            correction = times(phase[a], q, star(phase[b]))
            if component[a] == component[b]:
                if correction != (1, 0):
                    return None
                continue
            old = component[b]
            for vertex in range(8):
                if component[vertex] == old:
                    phase[vertex] = times(phase[vertex], correction)
                    component[vertex] = component[a]
    return phase


def classify():
    answers = {
        subset: [o for o in BITS if solve(subset, o) is not None]
        for size in range(7) for subset in combinations(range(6), size)
    }
    rejected = [s for s, choices in answers.items() if not choices]
    minimal = [
        s for s in rejected
        if all(answers[tuple(e for e in s if e != drop)] for drop in s)
    ]
    patterns = Counter(
        tuple(sorted(Counter(i for e in s for i in EDGES[e]).values()))
        for s in minimal
    )
    counts = Counter(map(len, rejected))
    assert len(answers) == 64
    assert counts == {3: 16, 4: 15, 5: 6, 6: 1}
    assert patterns == {(1, 1, 2, 2): 12, (1, 1, 1, 3): 4}
    print("Orientation checks", len(answers) * len(BITS))
    print("Subsets passing / failing", len(answers) - len(rejected), len(rejected))
    print("Minimal rejecting degree patterns", dict(patterns))
    faces = {s: choices for s, choices in answers.items() if len(s) == 3 and choices}
    assert len(faces) == 4
    for subset, choices in faces.items():
        assert len(choices) == 1
        assert len({i for e in subset for i in EDGES[e]}) == 3
    return faces


def unit(pair):
    a, b = pair
    return (a + b*I) / sqrt(a*a + b*b)


def normalized(matrix):
    return matrix / sqrt((matrix * matrix.H)[0, 0])


def reduce_matrix(matrix):
    return matrix.applyfunc(lambda v: simplify(v.expand()))


def equal(first, second):
    return reduce_matrix(first - second).is_zero_matrix is True


def overlap(operators, i, j):
    return reduce_matrix(operators[j] * operators[i].H)


def check_stationary(operators):
    for v in operators.values():
        assert equal(v * v.H, eye(4))
        assert equal(v * RHO * v.H, RHO)


def check_pair(matrix, edge):
    """Check the complete ratio, including magnitudes, against the original input."""
    i, j = EDGES[edge]
    t, u, v = SPEC[edge]
    for block, group in enumerate(FRAMES):
        original = normalized(frame(group[j])) * normalized(frame(group[i])).H
        for r, s in BITS:
            actual = matrix[2*block + r, 2*block + s]
            expected = original[r, s]
            assert simplify(actual * conjugate(actual) - expected * conjugate(expected)) == 0
    for r, s in BITS:
        x, y = matrix[r, s], matrix[2 + r, 2 + s]
        assert x != 0 and y != 0
        target = unit(ray(t * conjugate(v)**r * u**s))
        signed = simplify((y * conjugate(x) * conjugate(target)).expand())
        assert signed.is_positive is True


def make_face(subset, orientation):
    a, b = frames(orientation)
    f = list(map(unit, solve(subset, orientation)))
    operators = {
        i: diag(normalized(a[i]), diag(*f[2*i:2*i+2]) * normalized(b[i]))
        for i in sorted({i for edge in subset for i in EDGES[edge]})
    }
    check_stationary(operators)
    for edge in subset:
        check_pair(overlap(operators, *EDGES[edge]), edge)
    return operators


def common_phase(a, b):
    return diag(a, b, a, b)


def align(reference, face):
    """Preserve each pair class while matching two shared operators exactly."""
    i, j = sorted(reference.keys() & face.keys())
    x, y = overlap(face, i, j), overlap(reference, i, j)
    ratio = [[simplify(y[r, s] / x[r, s]) for s in range(2)] for r in range(2)]
    left = {k: eye(4) for k in face}
    left[i] = common_phase(1, simplify(ratio[0][0] / ratio[0][1]))
    left[j] = common_phase(ratio[0][0], ratio[1][0])
    for m in left.values():
        assert equal(m * m.H, eye(4))
    assert equal(left[j] * x * left[i].H, y)

    # If the two rephased operators already have the right overlap,
    # aligning the first by a right unitary aligns the second as well.
    right = reduce_matrix(face[i].H * left[i].H * reference[i])
    assert equal(right * right.H, eye(4))
    aligned = {k: reduce_matrix(left[k] * v * right) for k, v in face.items()}
    check_stationary(aligned)
    for role in (i, j):
        assert equal(aligned[role], reference[role])
    for l, r in combinations(sorted(face), 2):
        actual = overlap(aligned, l, r)
        assert equal(actual, left[r] * overlap(face, l, r) * left[l].H)
        check_pair(actual, EDGES.index((l, r)))
    return aligned


def main():
    faces = [make_face(s, o) for s, (o,) in classify().items()]
    for reference in faces:
        remaining, = set(range(4)) - set(reference)
        variants = [
            align(reference, other)[remaining] for other in faces if other is not reference
        ]
        assert len(variants) == 3
        assert all(not equal(x, y) for x, y in combinations(variants, 2))
        print("Shared roles", sorted(reference), "| remaining role", remaining,
              "| distinct versions", len(variants), "| assignments", len(reference) + len(variants))


if __name__ == "__main__":
    main()

