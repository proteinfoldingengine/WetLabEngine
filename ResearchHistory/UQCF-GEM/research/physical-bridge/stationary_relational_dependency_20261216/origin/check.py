"""Finite checks for the origin-of-incompatibility report. Python 3.10+, no packages."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

root = Path(__file__).resolve().parents[1]
prior = root / "participation"
sys.path.insert(0, str(prior))
for name, digest in {
    "check.py": "a7572dd28ea73d376cc3424f79b6bab61afea1ad49e9df7ad5a90a0289fb5627",
    "symmetry.py": "69319a13d4280629bfac73b6276d99cefb63d0372ab32b4644d6a66d2670f5fa",
    "results.txt": "091280fd0510a9ad9f5f8b76bcad44c5bd1abfca1b5c528e3bcb504f6af9508e",
}.items():
    assert sha256((prior / name).read_bytes()).hexdigest() == digest
from symmetry import rank


def previous():
    assert check_output([sys.executable, "-B", str(prior / "check.py")]) == (prior / "results.txt").read_bytes()
    print("Parent replay matched | participation and prior standard-library checks")


def components(rows, cols):
    # Each shared label is a distinct active cell (row, col).
    # Labels in the same row or the same column must have equal amplitudes.
    groups = []
    for s, pair in enumerate(zip(rows, cols)):
        link = {s}
        keep = []
        for g in groups:
            if any(rows[t] == pair[0] or cols[t] == pair[1] for t in g):
                link.update(g)
            else:
                keep.append(g)
        groups = keep + [link]
    return groups


def classify(cells):
    rows, cols = map(list, zip(*cells))
    groups = components(rows, cols)
    product_ray = any(len(g) == 1 for g in groups)
    silent = any(len({rows[t] for t in g}) == 1 or len({cols[t] for t in g}) == 1 for g in groups)
    return len(groups), product_ray, silent


def tables():
    feasible = separate = top = threshold = silence = both = 0
    for d, c in product(range(2, 5), repeat=2):
        grid = list(product(range(d), range(c)))
        for bits in range(1 << len(grid)):
            cells = [e for i, e in enumerate(grid) if bits & (1 << i)]
            nr = Counter(i for i, j in cells)
            nc = Counter(j for i, j in cells)
            if len(nr) < d or len(nc) < c:
                continue
            feasible += 1
            if min(nr.values()) != 1 or min(nc.values()) != 1:
                continue
            separate += 1
            s, limit = len(cells), (c-1)*(d-1)+1
            dim, fully_product, silent = classify(cells)
            assert s <= limit + 1
            if silent:
                assert s <= limit
            if s == limit + 1:
                assert dim == 1 and not silent
                top += 1
            if s == limit:
                threshold += 1
                silence += int(silent)
                both += int(not silent)
            assert not fully_product or silent
    assert silence and both and threshold == silence + both
    print("Tables with 2-4 rows and columns | no isolated vertex", feasible,
          "| admit separate products", separate, "| at maximum", top)
    print("One below maximum | permits a product link", silence, "| forces both", both)
    # The two extremal constructions for every size in a larger grid.
    for c, d in product(range(2, 10), repeat=2):
        interior = list(product(range(1, d), range(1, c)))
        assert classify(interior + [(0, 0)]) == (2, True, True)
        assert classify(interior + [(0, 1), (1, 0)]) == (1, False, False)
    print("Sharp constructions | 64 size pairs | 128 cases")


def allowed(cells, perm):
    # Cells generate the original left code column-by-column, right code row-by-row.
    # Relabel ONLY the right S coordinates. An amplitude at s has private indices
    # row_left(s), col_right(s). Within a given left column the right index must be
    # constant. Within a right row the left index must be constant. Any violation
    # sets the whole connected component to zero.
    a, j = zip(*cells)
    i, b = zip(*(cells[t] for t in perm))
    valid = []
    for g in components(i, j):
        if all((j[x] != j[y] or b[x] == b[y]) and (i[x] != i[y] or a[x] == a[y])
               for x, y in combinations(g, 2)):
            valid.append(g)
    silent = any(len({a[t] for t in g}) == 1 or len({b[t] for t in g}) == 1 for g in valid)
    return len(valid), sum(len(g) for g in valid), silent


def direct_dimension(cells, perm):
    # Independent check via intersection of the two lifted spaces, over rationals.
    rows, cols = zip(*cells)
    i, b = zip(*(cells[t] for t in perm))
    labels = list(product(sorted(set(rows)), range(len(cells)), sorted(set(cols))))
    L = [[int(rows[s] == x and cols[s] == j and y == z) for x, s, y in labels]
         for j, z in product(sorted(set(cols)), repeat=2)]
    R = [[int(i[s] == k and b[s] == y and x == z) for x, s, y in labels]
         for k, z in product(sorted(set(rows)), repeat=2)]
    return len(L) + len(R) - rank(L + R)


def multi():
    for n in (1, 2):
        cells = [(2*t+i, 2*t+j) for t in range(n) for i, j in ((0, 1), (1, 1), (1, 0))]
        assert allowed(cells, range(3*n)) == (n, 3*n, False)
        counts = Counter()
        for p in permutations(range(3*n)):
            k, s, silent = allowed(cells, p)
            assert k == direct_dimension(cells, p)
            if not k:
                counts["empty"] += 1
            elif s == len(cells):
                assert not silent and k == n
                counts["all"] += 1
            elif silent:
                counts["partial with product link"] += 1
            else:
                counts["partial both informative"] += 1
        assert counts["all"] and counts["partial with product link"]
        print("Shared labels", 3*n, "| permutations", sum(counts.values()),
              "| empty", counts["empty"], "| partial with product link", counts["partial with product link"],
              "| partial both informative", counts["partial both informative"], "| preserve all", counts["all"])


def bridge():
    labels = list(product(range(2), range(3), range(2)))
    def E(site, target, source):
        return [[int(v[site] == source and u == v[:site]+(target,)+v[site+1:])
                 for v in labels] for u in labels]
    def sub(X, Y):
        return [[a-b for a, b in zip(x, y)] for x, y in zip(X, Y)]
    def mul(X, Y):
        return [[sum(a*b for a, b in zip(x, y)) for y in zip(*Y)] for x in X]
    def comm(L):
        return [r for X, Y in combinations(L, 2) for r in sub(mul(X, Y), mul(Y, X))]
    def dims(left, right):
        M = [r for X, Y in left+right for r in sub(X, Y)]
        extra = [comm([Y for X, Y in links]) for links in (left, right)]
        return tuple(len(labels)-rank(M+e) for e in ([], *extra))
    left = [(E(0, 0, 0), E(1, 0, 0)), (E(0, 1, 0), E(1, 0, 1))]
    right = [(E(2, 1, 1), E(1, 2, 2)), (E(2, 0, 1), E(1, 2, 1))]
    assert dims(left, right) == (1, 0, 0)
    assert dims(left, [(E(2, 0, 1), E(1, 0, 2))]) == (1, 0, 1)
    assert dims(left[:1], right[:1]) == (3, 3, 3)
    assert dims(left, right[1:]) == (2, 1, 2)
    assert dims(left[1:], right) == (2, 2, 1)
    print("Bridge test | 5 exact kernel checks | two, one and zero forced links")


if __name__ == "__main__":
    previous()
    tables()
    multi()
    bridge()
    print("PASS")
