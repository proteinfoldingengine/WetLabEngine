"""Exact controls for the rational likelihood certificate."""
from fractions import Fraction as F
from itertools import product
from math import comb


def threshold(rows, alpha):
    """Rows contain attempted totals and mutually exclusive observed counts."""
    empirical = F(1)
    types = 1
    for n, counts in rows:
        if n <= 0 or min(counts) < 0 or sum(counts) != n:
            raise ValueError("missing or inconsistent trial counts")
        types *= comb(n + len(counts) - 1, len(counts) - 1)
        for h in counts:
            empirical *= F(h, n) ** h
    return alpha * empirical / types


def favorable_rows(a, b):
    """Each basis row is ++,+-,-+,--, with remainder assigned to failure."""
    return a[0] + a[1], b[2] + b[3], (a[0] + a[3] + b[0] + b[3]) / 2


def check_all_favorable():
    tables = [tuple(F(x, 2) for x in row) for row in product(range(3), repeat=4) if 1 <= sum(row) <= 2]
    checked = 0
    for a, b in product(tables, repeat=2):
        g0, g1, gpm = favorable_rows(a, b)
        x = (a[0] + a[2]) / sum(a)
        y = (b[0] + b[2]) / sum(b)
        # Compute the bound directly from the two conditional odds and grouped probabilities.
        assert g0 + g1 + 2 * gpm <= 3 + abs(x - y)
        checked += 1
    assert checked == 196
    for delta in (F(0), F(1, 2), F(1)):
        x, y = (1 + delta) / 2, (1 - delta) / 2
        g0, g1, gpm = favorable_rows((x, 1-x, 0, 0), (0, 0, y, 1-y))
        assert (g0, g1, gpm) == (1, 1, (1+delta)/2)
        assert g0 + g1 + 2*gpm == 3+delta
    for n in (6, 100):
        k = threshold([(n, (n, 0, 0))] * 4, F(1, 20))
        high = F(7, 8) ** (4*n)
        if n == 6:
            assert F(1, 2) ** (2*n) > k  # feasible silent witness inside the region
            assert high > k
        else:
            assert high < k <= 1  # cap excluded; all-perfect model has likelihood 1
    try:
        threshold([(100, (99, 0, 0))], F(1, 20))
    except ValueError:
        pass
    else:
        raise AssertionError("accepted a missing attempted trial")
    print(f"Checked {checked} diagonal probability-table pairs, cap saturation and invalid totals")
    print("Synthetic n=100 per row excludes gap <= 1/2; n=6 admits a silent model")


def add(a, b, scale):
    return tuple(x + scale*y for x, y in zip(a, b))


def psd(m):
    a, b, z = m
    return a >= 0 and b >= 0 and a*b >= z*z


def dual_ok(A, G, scales, H, upper):
    if any(z < 0 for z in scales) or H[0]+H[1] > upper:
        return False
    for j, obj in enumerate(A):
        margin = add(H, obj, -1)
        for constraints, scale in zip(G, scales):
            margin = add(margin, constraints[j], -scale)
        if not psd(margin):
            return False
    return True


def covers(intervals):
    end = F(0)
    for a, b in sorted(intervals):
        if not (0 <= a <= b <= 1) or a > end:
            return False
        end = max(end, b)
    return end == 1


def check_dual():
    zero = (F(0), F(0), F(0))
    P = (F(1), F(0), F(0))
    H = (F(1, 2), F(0), F(0))
    A = (P, zero, P, zero, zero)  # objective t0
    G = [tuple((H[0]-a[0], F(0), F(0)) for a in A[:4]) + (zero,)]
    assert dual_ok(A, G, (F(1),), H, F(1, 2))
    assert not dual_ok(A, G, (F(1),), H, F(2, 5))
    assert not dual_ok(A, G, (F(-1),), H, F(1, 2))
    assert not dual_ok(A, G, (F(1),), (F(1, 2), F(0), F(1, 8)), F(1, 2))
    assert covers(((F(1, 2), F(1)), (F(0), F(1, 2))))
    assert not covers(((F(0), F(1, 3)), (F(1, 2), F(1))))
    assert not covers(((F(1, 2), F(1)),))
    # Direct AM-GM check with unequal exponents, anchored at a nonuniform rational point.
    q = (F(1, 3), F(2, 3))
    for a in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        score = (a/q[0] + 2*(1-a)/q[1])/3
        assert a*(1-a)**2 <= q[0]*q[1]**2*score**3
    print("Accepted exact PSD witness; rejected altered PSD, multiplier, bound and interval cover")
    print("Verified unequal-exponent rational likelihood upper bound")


if __name__ == "__main__":
    check_all_favorable()
    check_dual()
