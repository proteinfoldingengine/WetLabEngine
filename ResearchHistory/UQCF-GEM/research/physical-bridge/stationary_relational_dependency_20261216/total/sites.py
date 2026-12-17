"""Unlabeled 33-site controls. Python 3.10+, integer and rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


SITES = range(1, 34)
PAIRS = tuple(combinations(SITES, 2))
L, R = tuple(range(1, 17)), tuple(range(17, 34))
X, Y = (sum(i*i for i in g) for g in (L, R))
N = X + Y


def masks():
    # Coefficients of prod_i (1 + y x^(i^2)), truncated above x^1496.
    counts = Counter({(0, 0): 1})
    for i in SITES:
        counts.update({(w+i*i, k+1): n for (w, k), n in counts.items() if w+i*i <= X})
    totals = {k: n for (w, k), n in counts.items() if w == X}

    # Independent inclusion/exclusion recursion with a remaining-capacity test.
    def visit(i, need, bits):
        if not need:
            yield bits
        elif 0 < need <= i*(i+1)*(2*i+1)//6:
            yield from visit(i-1, need, bits)
            yield from visit(i-1, need-i*i, bits | (1 << i))

    out = list(visit(33, X, 0))
    assert len(out) == len(set(out)) == 6585
    assert Counter(v.bit_count() for v in out) == totals
    assert [totals[i] for i in range(3, 17)] == [
        2, 8, 76, 444, 1125, 1632, 1511, 1002, 506, 213, 51, 11, 3, 1]
    assert [m for m in out if m.bit_count() == 16] == [sum(1 << i for i in L)]
    return out


def partitions():
    all_masks = masks()
    # Columns 00,10,01,11 have disjoint computational supports. Before
    # normalization their squared norms are 1, x, y and xy, respectively.
    for m in all_masks:
        x = sum(i*i for i in SITES if m >> i & 1)
        y = sum(i*i for i in SITES if not (m >> i & 1))
        assert (x, y, x*y) == (X, Y, X*Y)
        # Total unnormalized sum of squared exchanges at the logical product.
        group = [0, 0]
        within = 0
        for i in SITES:
            j = (m >> i) & 1
            within += group[j]*i*i
            group[j] += i*i
        assert F(within, N*N) == F(308912, 839443)
        # Product in the unnormalized basis scaled by N^2 has diagonal
        # coefficients XY, X, Y, 1. The last term supplies the double sector.
        for i in SITES:
            singleton, opposite = (X, y) if m >> i & 1 else (Y, x)
            assert singleton*i*i + opposite*i*i == N*i*i
        # Weighted exchange across all within-component pairs, scalar form.
        assert F(x*x+y*y-sum(i**4 for i in SITES), 2*N*N) == F(308912, 839443)
    sep = {(i, j): sum(((m >> i) ^ (m >> j)) & 1 for m in all_masks)
           for i, j in PAIRS}
    assert len(sep) == 528 and all(0 < n < len(all_masks) for n in sep.values())
    assert min((n, p) for p, n in sep.items()) == (139, (32, 33))
    assert max((n, p) for p, n in sep.items()) == (3498, (1, 5))
    same = [528 - m.bit_count()*(33-m.bit_count()) for m in all_masks]
    assert (min(same), max(same)) == (256, 438)
    overlap = F(X*X + Y*Y - sum(i**4 for i in SITES), 2*N*N)
    assert overlap == F(308912, 839443)
    print("33-site partitions | 6585 | size 16 unique | 528 pairs variable | separation counts 139-3498")
    print("Logical product | entangled pairs 256-438 | summed squared exchange", overlap)


def reduce(cols, terms, keep):
    # Direct partial trace using unnormalized columns and a sparse logical
    # density. Use only integer entries here and divide by N^2 at the end.
    mask = sum(1 << i for i in keep)
    grouped = []
    for col in cols:
        buckets = {}
        for word, amp in col.items():
            idx = sum(((word >> i) & 1) << k for k, i in enumerate(keep))
            buckets.setdefault(word & ~mask, []).append((idx, amp))
        grouped.append(buckets)
    ans = Counter()
    for u, v, z in terms:
        if z:
            for key, left in grouped[u].items():
                for i, a in left:
                    for j, b in grouped[v].get(key, ()):
                        ans[i, j] += a*b*z
    return ans


def direct(group):
    # Check a product and a coherent, positive definite alternative at w=0,
    # then the pure union ray (in the broader family with unrestricted w).
    other = set(SITES) - group
    cols = [{0: 1}, {1 << i: i for i in group}, {1 << j: j for j in other},
            {(1 << i) | (1 << j): i*j for i in group for j in other}]
    assert [sum(v*v for v in c.values()) for c in cols] == [1, X, Y, X*Y]
    assert all(not (a.keys() & b.keys()) for a, b in combinations(cols, 2))
    pi = [(i, i, v) for i, v in enumerate((X*Y, X, Y, 1))]
    assert X*Y > 1  # positivity of the extra 00,11 block below
    coherent = pi + [(0, 3, 1), (3, 0, 1)]
    pure = [(i, j, N) for i in (1, 2) for j in (1, 2)]
    for i in SITES:
        for terms in (pi, coherent, pure):
            assert reduce(cols, terms, (i,)) == Counter({
                (0, 0): N*(N-i*i), (1, 1): N*i*i})
    for i, j in PAIRS:
        together = (i in group) == (j in group)
        single = Counter({(0, 0): N*(N-i*i-j*j), (1, 1): N*i*i, (2, 2): N*j*j,
                          (1, 2): N*i*j, (2, 1): N*i*j})
        prod = Counter({(0, 0): (N-i*i)*(N-j*j), (1, 1): i*i*(N-j*j),
                        (2, 2): j*j*(N-i*i), (3, 3): i*i*j*j})
        p = reduce(cols, pi, (i, j))
        assert p == (single if together else prod)
        assert reduce(cols, pure, (i, j)) == single
        extra = Counter({(0, 3): i*j, (3, 0): i*j})
        assert reduce(cols, coherent, (i, j)) == (single if together else prod+extra)
        # pi has full rank on K, so these are also the pair support ranks of K.
        if together:
            assert p[0, 0] > 0 and p[1, 1]*p[2, 2] == p[1, 2]**2 > 0  # rank 2
            assert p[0, 0]*p[3, 3] - p[1, 2]**2 < 0  # partial transpose
        else:
            assert min(p[k, k] for k in range(4)) > 0  # rank 4


def cofactor(n):
    # Matrix-tree theorem for a complete graph. Bareiss integer elimination.
    a = [[n*int(i == j)-1 for j in range(n-1)] for i in range(n-1)]
    prev = 1
    for k in range(n-2):
        pivot = a[k][k]
        for i in range(k+1, n-1):
            for j in range(k+1, n-1):
                q, rem = divmod(a[i][j]*pivot - a[i][k]*a[k][j], prev)
                assert rem == 0
                a[i][j] = q
        prev = pivot
    return a[-1][-1]


def trees():
    eig = {i: F(i*i, 2*(X if i in L else Y)) for i in SITES}
    assert len(set(eig.values())) == 33 and max(eig.values()) < F(1, 2)
    assert min(abs(eig[i]-eig[j]) for i, j in PAIRS) == F(3, 176528)
    ntrees = cofactor(16)*cofactor(17)
    assert ntrees == 16**14 * 17**15 == 206259318210501191729371038768693248
    base = {tuple(sorted((3, i))) for i in L if i not in (2, 3)}
    base.update(zip(R, R[1:]))
    one, two = base | {(1, 2)}, base | {(2, 4)}
    swap = lambda i: {1: 4, 4: 1}.get(i, i)
    assert {tuple(sorted((swap(i), swap(j)))) for i, j in one} == two
    assert Counter(F(j, i) for i, j in one) == Counter(F(j, i) for i, j in two)
    for graph in (one, two):
        assert len(graph) == 31
        for g in (L, R):
            reached = {g[0]}
            for _ in g:
                for i, j in graph:
                    if i in reached or j in reached:
                        reached.update((i, j))
            assert reached == set(g)
    print("Fixed site factors | 33 distinct signatures | trees", ntrees, "| matched alternatives pass")


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert (X, Y, N) == (1496, 11033, 12529)
    partitions()
    direct(set(L))
    direct({6, 26, 28})
    print("Two embeddings | 3 states each | 33 single and 528 pair reductions per state")
    trees()


if __name__ == "__main__":
    run()
