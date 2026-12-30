"""Exact analytic-envelope control using independently enumerated count tables."""
from fractions import Fraction as F
from itertools import product


def certificate(s0, s1, error0, error1, parity):
    if not (0 < s0 <= 1 and 0 < s1 <= 1):
        raise ValueError("invalid basis success")
    if not (0 <= error0 <= 1 and 0 <= error1 <= 1 and abs(parity) <= 1):
        raise ValueError("invalid error or weighted parity")
    weak_weight = min(s0, s1) / (s0 + s1)
    return max(F(0), abs(1 - error0 - error1) - (1 - abs(parity)) / (2 * weak_weight))


def count_tables(n):
    for counts in product(range(n + 1), repeat=4):
        if sum(counts) == n:
            yield counts


def read_table(counts, n, input_label):
    if len(counts) != 4 or any(count < 0 for count in counts) or sum(counts) != n:
        raise ValueError("invalid joint counts")
    a, b, c, d = counts
    source_error = (c + d) if input_label == 0 else (a + b)
    return source_error, a - b + c - d, a - b - c + d


def predicted(n, weight0, weight1):
    return {
        (e, f, cap): n * (weight0 + weight1)
        - 2 * min(weight0, weight1) * max(0, abs(n - e - f) - cap)
        for e, f, cap in product(range(n + 1), repeat=3)
    }


def from_counts(n, weight0, weight1):
    tables = list(count_tables(n))
    rows = [[read_table(counts, n, label) for counts in tables] for label in (0, 1)]
    maximum = {}
    for (e, x, parity0), (f, y, parity1) in product(*rows):
        cap_min = abs(x - y) // 2
        parity = weight0 * parity0 + weight1 * parity1
        for cap in range(cap_min, n + 1):
            key = (e, f, cap)
            maximum[key] = max(maximum.get(key, parity), parity)
    return sorted(maximum.items()), len(tables) ** 2


def compare(records, model):
    ids = [key for key, _ in records]
    if len(ids) != len(set(ids)) or set(ids) != set(model):
        raise ValueError("record coverage mismatch")
    if dict(records) != model:
        raise ValueError("envelope mismatch")


def reject(check, description):
    try:
        check()
    except ValueError:
        return
    raise AssertionError(f"false acceptance: {description}")


def run():
    cases = evaluations = 0
    for n in (4, 5):
        for w0, w1 in ((1, 1), (1, 3), (3, 1), (2, 3), (3, 2)):
            observed, pairs = from_counts(n, w0, w1)
            expected = predicted(n, w0, w1)
            compare(observed, expected)
            cases += len(expected)
            evaluations += pairs
    first_key, first_value = observed[0]
    reject(lambda: compare(observed[1:], expected), "missing")
    reject(lambda: compare(observed + observed[:1], expected), "duplicated")
    reject(lambda: compare([((-1, 0, 0), first_value)] + observed[1:], expected), "substituted")
    reject(lambda: compare([(first_key, first_value + 1)] + observed[1:], expected), "wrong value")
    reject(lambda: read_table((-1, 0, 0, 6), 5, 0), "negative count")
    reject(lambda: read_table((2, 2, 2, 0), 5, 1), "wrong total")
    print(f"{cases} exact envelope cells from {evaluations} paired count tables across 10 designs")
    print("Six adverse controls rejected")

    s0, s1 = F(3, 4), F(1, 4)
    assert certificate(s0, s1, 0, 0, F(1, 2)) == 0
    assert certificate(s0, s1, 0, 0, F(3, 4)) == F(1, 2)
    assert certificate(s0, s1, 0, 0, -F(3, 4)) == F(1, 2)
    assert certificate(F(1, 2), F(1, 2), 0, 0, F(1, 2)) == F(1, 2)
    assert certificate(s0, s1, F(3, 4), F(3, 4), 1) == F(1, 2)
    assert certificate(s0, s1, F(1, 4), F(1, 2), F(7, 8)) == 0
    assert certificate(s1, s0, F(1, 2), F(1, 4), F(7, 8)) == 0
    assert certificate(s0, s1, F(1, 4), F(1, 2), F(15, 16)) == F(1, 8)
    print("Silent threshold, unequal/balanced success, negative parity and relabeling verified")

    # Independently construct the joint endpoint rows for the crossed interval example.
    # s0=19/25, s1=6/25; e=1/10, f=1/20; K=7/10.
    row0 = (F(9, 10), F(0), F(0), F(1, 10))
    row1 = (F(1, 20), F(0), F(25, 40), F(13, 40))
    p0, p1 = (a - b - c + d for a, b, c, d in (row0, row1))
    x, y = (a - b + c - d for a, b, c, d in (row0, row1))
    assert p0 * F(19, 25) + p1 * F(6, 25) == F(7, 10)
    assert row0[2] + row0[3] == F(1, 10) and row1[0] + row1[1] == F(1, 20)
    assert (x - y) / 2 == certificate(F(19, 25), F(6, 25), F(1, 10), F(1, 20), F(7, 10))
    assert (x - y) / 2 == F(9, 40)
    print("Crossed interval floor 9/40, attained by explicit joint count proportions")


if __name__ == "__main__":
    run()
