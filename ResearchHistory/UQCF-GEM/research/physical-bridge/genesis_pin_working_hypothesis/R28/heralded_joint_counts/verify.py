"""Reproduce bounded controls for the joint-count receiver certificate."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial


def check_grid():
    odds = [F(i, 12) for i in range(13)]
    count = 0
    for a, b in product(odds, repeat=2):
        target = abs(a - b)
        for m in (1, 2, 3, 4, 6, 12):
            candidates = [2 * max(abs(a - F(k, m)), abs(b - F(k, m))) for k in range(m + 1)]
            observed = min(candidates)
            midpoint = (a + b) / 2
            nearest = (2 * m * midpoint + 1) // 2
            expected = target + 2 * abs(midpoint - F(nearest, m))
            assert observed == expected
            assert target <= observed <= target + F(1, m)
            count += 1
    return count


def types(n):
    for a, b in product(range(n + 1), repeat=2):
        if a + b <= n:
            yield a, b, n - a - b


def check_coverage():
    n, alpha = 6, F(1, 4)
    labels = list(types(n))
    assert len(labels) == comb(n + 2, 2) and len(set(labels)) == len(labels)
    masses = []
    for p in sorted(set(permutations((F(1, 6), F(1, 3), F(1, 2))))):
        rejected, total = F(0), F(0)
        for row in labels:
            coefficient = factorial(n)
            numerator, denominator = F(1), F(1)
            for k, prob in zip(row, p):
                coefficient //= factorial(k)
                numerator *= F(k, n) ** k
                denominator *= prob ** k
            mass = coefficient * denominator
            total += mass
            if denominator * len(labels) < alpha * numerator:
                rejected += mass
        assert total == 1 and rejected <= alpha
        masses.append(rejected)
    assert len(set(masses)) == 1
    return len(labels), len(masses), masses[0]


def effect(p, q, z=0):
    return F(p), F(q), F(z)


def positive(e):
    p, q, z = e
    return p >= 0 and q >= 0 and p * q >= z * z


def data(es):
    assert len(es) == 5 and all(map(positive, es))
    assert tuple(map(sum, zip(*es))) == (1, 1, 0)
    probabilities = [(p, q, (p + q) / 2 + z, (p + q) / 2 - z) for p, q, z in es]
    cols = list(zip(*probabilities))
    a, b, cp, cm = cols
    coarsened = (
        (a[0] + a[1], a[2] + a[3], a[4]),
        (b[0] + b[1], b[2] + b[3], b[4]),
        (cp[0] + cp[3], cp[1] + cp[2], cp[4]),
        (cm[0] + cm[3], cm[1] + cm[2], cm[4]),
    )
    if 1 in (a[4], b[4]):
        return coarsened, None
    delta = abs((a[0] + a[2]) / (1 - a[4]) - (b[0] + b[2]) / (1 - b[4]))
    return coarsened, delta


def perfect(source0_plus, source1_plus):
    return [
        effect(F(3, 4) * source0_plus, 0), effect(F(3, 4) * (1 - source0_plus), 0),
        effect(0, F(1, 4) * source1_plus), effect(0, F(1, 4) * (1 - source1_plus)),
        effect(F(1, 4), F(3, 4)),
    ]


def check_instruments():
    silent, d0 = data(perfect(F(1), F(1)))
    alternate, d1 = data(perfect(F(3, 4), F(1, 4)))
    assert silent == alternate and d0 == 0 and d1 == F(1, 2)
    _, forced = data(perfect(F(1), F(1, 2)))
    assert forced == F(1, 2)
    odd = [effect(F(1, 4), F(1, 4), z) for z in (F(1, 8), -F(1, 8), 0, 0)] + [effect(0, 0)]
    outcomes, gap = data(odd)
    assert gap == 0 and outcomes[2] == (F(5, 8), F(3, 8), 0) and outcomes[3] == (F(3, 8), F(5, 8), 0)
    swapped = [odd[1], odd[0], odd[3], odd[2], odd[4]]
    r, gap_after = data(swapped)
    assert r[:2] == outcomes[:2] and gap_after == gap and r[2:] == outcomes[2:][::-1]
    fail = effect(0, F(1, 2), -F(1, 8))
    assert fail[0] * fail[1] - fail[2] ** 2 == -F(1, 64) and not positive(fail)
    assert data([effect(0, 1), effect(0, 0), effect(0, 0), effect(0, 0), effect(1, 0)])[1] is None
    print("Exact instruments: identical coarsened rows allow distance 0 and 1/2; positive floor 1/2 fixture")
    print("Odd-phase data, receiver sign exchange, impossible failure determinant and zero success checked")


if __name__ == "__main__":
    print(f"Verified {check_grid()} exact grid points across all normalized meter-odds pairs")
    rows, orders, rejected_mass = check_coverage()
    print(f"Exact type check: {rows} rows × {orders} probability permutations; rejected mass {rejected_mass}")
    check_instruments()
