"""Exact finite checks. Python 3.10+, standard library."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb, prod
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
prior = root / "independent"
for name, digest in {
    "check.py": "da28bdf36877b870cef42966a423998a99b18eaa665f58e25f0848b38fac6428",
    "results.txt": "f566243b4dec9127f50cdf6ec5bcd47400cf37c7085c59a442ca2b3070a8e663",
}.items():
    assert sha256((prior/name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(prior))
from check import rank_mod
import sites


def stirling(n):
    row = [1]+[0]*n
    for _ in range(n):
        row = [0]+[row[j-1]+j*row[j] for j in range(1, n+1)]
    return row


def features(n, k):
    pairs = list(combinations(range(n), 2))
    result = []
    for d in range(k+1):
        for f in combinations(range(len(pairs)), d):
            deg = Counter(i for j in f for i in pairs[j])
            # Up to three edges, degree multiset specifies the graph shape.
            result.append((sum(1 << j for j in f), tuple(sorted(deg.values()))))
    return result


def exhaustive(n):
    pairs = list(combinations(range(n), 2))
    m = len(pairs)
    bit = {pair: 1 << j for j, pair in enumerate(pairs)}
    triples = [sum(bit[p] for p in combinations(t, 2)) for t in combinations(range(n), 3)]
    legal = []
    for mask in range(1 << m):
        violations = sum((mask & t).bit_count() == 2 for t in triples)
        # Independently check that every pair of intersecting closed
        # neighborhoods has equal neighborhoods.
        nb = [{i} for i in range(n)]
        for p, b in bit.items():
            if b & mask:
                i, j = p
                nb[i].add(j)
                nb[j].add(i)
        consistent = all(not (x & y) or x == y for x, y in combinations(nb, 2))
        assert consistent == (violations == 0)
        if consistent:
            legal.append(mask)
    row = stirling(n)
    assert len(legal) == sum(row)
    for d in (1, 2, 3):
        terms = features(n, d)
        mat = [[int((mask & f) == f) for f, _ in terms] for mask in legal]
        assert rank_mod(mat) == sum(row[max(1, n-d):])
        shapes = sorted({s for f, s in terms})
        sums = []
        for values in mat:
            totals = Counter()
            for value, (_, s) in zip(values, terms):
                totals[s] += value
            sums.append([totals[s] for s in shapes])
        expected = (0 if d < 3 else 1 + (n >= 4))
        assert len(shapes)-rank_mod(sums) == expected
        if d == 3:
            for r in sums:
                counts = dict(zip(shapes, r))
                assert counts[1,1,2] == 3*counts[2,2,2]
                if n >= 4:
                    assert counts[1,1,2,2] == 3*counts[1,1,1,3]
    print("Items", n, "| graphs", 1 << m, "| consistent", len(legal),
          "| invariant cubic identities", expected)


def benchmark():
    n = 33
    m = comb(n,2)
    features2 = 1+m+comb(m,2)
    any_classes = features2-sum(stirling(n)[n-2:])
    two_classes = features2-(1+m+comb(n,4))
    assert (any_classes, two_classes) == (10912, 98208)
    # Singleton and doubleton cuts give full affine rank even with two blocks.
    cuts = [set(t) for k in (1,2) for t in combinations(range(n),k)]
    pairs = list(combinations(range(n),2))
    matrix = [[1]+[int((i in g) != (j in g)) for i,j in pairs] for g in cuts]
    assert rank_mod(matrix) == 529
    print("33 items | unweighted two-block affine rank 529/529 | quadratic identities",
          two_classes, "| unrestricted number of classes", any_classes)
    sizes = {x.bit_count() for x in sites.masks()}
    assert sizes == set(range(3,17))
    def roots(h):
        return prod(h*(n-h)-k*(n-k) for k in sizes)
    assert [h for h in range(1,17) if roots(h)] == [1,2]
    for k in range(16):
        def vander(vals):
            return [[pow(h*(n-h),j,1009) for j in range(k+1)] for h in vals]
        assert rank_mod(vander(sizes)) == min(14,k+1)
        assert rank_mod(vander(range(1,17))) == k+1
    print("Single unlabeled division | sizes 3..16 | first additional invariant equation degree 14")


if __name__ == "__main__":
    assert check_output([sys.executable, "-B", str(prior/"check.py")]) == (prior/"results.txt").read_bytes()
    print("Prior 46-equation test replay matched")
    for n in range(3,7):
        exhaustive(n)
    benchmark()
    print("PASS")
