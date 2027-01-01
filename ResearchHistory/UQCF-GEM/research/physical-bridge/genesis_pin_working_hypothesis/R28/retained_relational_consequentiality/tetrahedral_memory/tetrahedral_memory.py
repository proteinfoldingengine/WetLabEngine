"""Exact conditional predictions for the four-face qutrit instrument in §153.

Run with Python 3.9+ and no third-party packages. Each branch matrix is
scaled by a constant so all state entries are integers. No floating-point
values participate in the tests.
"""
from fractions import Fraction as F
from itertools import product

LABELS = range(4)
EYE = (1, 0, 0, 0, 1, 0, 0, 0, 1)
V = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
# Q_j = 3 P_j. Matrices use row-major order.
Q = tuple(tuple(3 * int(i == j) - v[i] * v[j]
                for i in range(3) for j in range(3)) for v in V)


def multiply(a, b):
    return tuple(a[i] * b[j] + a[i+1] * b[j+3] + a[i+2] * b[j+6]
                 for i in (0, 3, 6) for j in range(3))


def trace(a):
    return a[0] + a[4] + a[8]


def update(a, j):
    # Actual subnormalized branch is Q_j a Q_j / 24.
    return multiply(multiply(Q[j], a), Q[j])


def history(word):
    a = EYE
    for j in word:
        a = update(a, j)
    return a


def predictions(a):
    # trace(Q_j a) = Frobenius inner product since a is symmetric.
    return tuple(F(sum(x*y for x, y in zip(q, a)), 8 * trace(a)) for q in Q)


def distance(p, q):
    return sum(abs(x-y) for x, y in zip(p, q)) / 2


def check():
    left, right = history((1, 0)), history((2, 0))
    assert F(trace(left), 3 * 24**2) == F(trace(right), 3 * 24**2) == F(5, 96)
    assert predictions(left) == (F(3, 8), F(41, 120), F(17, 120), F(17, 120))
    assert predictions(right) == (F(3, 8), F(17, 120), F(41, 120), F(17, 120))
    start = F(1, 5)
    masses = [F(0), F(0)]
    stronger = []
    # Enumerate every outcome sequence, including idle repeats.
    for n in range(4):
        total = [F(0), F(0)]
        for word in product(LABELS, repeat=n):
            a = history((1, 0) + word)
            b = history((2, 0) + word)
            p, q = predictions(a), predictions(b)
            gap = distance(p, q)
            weight = [F(trace(x), trace(base)*24**n)
                      for x, base in ((a, left), (b, right))]
            for i in (0, 1):
                total[i] += weight[i]
            if word == (1, 3, 2)[:n]:
                print('shared outcomes', word, 'TV', gap, f'({100*float(gap):.6f} points)')
                if n == 3:
                    print('next face 3', p[3], q[3])
                    assert abs(p[3]-q[3]) == gap
            if gap > start:
                assert n == 3
                stronger.append(word)
                for i in (0, 1):
                    masses[i] += weight[i]
        assert total == [1, 1]
    assert stronger == [(1,3,2), (2,3,1), (3,1,2), (3,2,1)]
    assert masses == [F(137,17280)]*2
    print('above initial TV', stronger, 'masses', masses)

    # Check the rank and real-state readout argument numerically in exact
    # arithmetic on every common suffix through length eight. This finite
    # check is separate from the all-length proof in the accompanying note.
    def visit(a, b, last, depth):
        ta, tb = trace(a), trace(b)
        assert ta > 0 and tb > 0
        assert sum(a[i]*a[i] for i in range(9)) < ta**2
        assert sum(b[i]*b[i] for i in range(9)) < tb**2
        sa = [sum(x*y for x, y in zip(u, a)) for u in Q]
        sb = [sum(x*y for x, y in zip(u, b)) for u in Q]
        assert min(sa) > 0 and min(sb) > 0
        assert sum(sa) == 8*ta and sum(sb) == 8*tb
        assert sa[last] == 3*ta and sb[last] == 3*tb
        assert any(x*tb != y*ta for x, y in zip(sa, sb))
        if depth == 8:
            return 1
        return 1 + sum(visit(update(a, j), update(b, j), j, depth+1)
                       for j in LABELS)

    count = visit(left, right, 0, 0)
    assert count == 87381
    print('distinct predictions for all common continuations checked', count)


if __name__ == '__main__':
    check()
