"""Exact ranks for anonymous bipartitions. Python 3.10+, standard library."""
from collections import Counter
from hashlib import sha256
from itertools import combinations

from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
prior = root / "collective"
for name, digest in {
    "check.py": "21a8208c5d81c69472505392e2e9ce8c9180fa67a12bc242f1b4a6e049ee49c2",
    "results.txt": "adb28be29b97644a62a45bb4deb8cddb2e430415b279fe1fdf7d71c66c1d57eb",
}.items():
    assert sha256((prior/name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(root/"total"))
import sites


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length()
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def rank_mod(rows, p=1009):
    pivots = {}
    for row in rows:
        row = [x % p for x in row]
        for i in range(len(row)):
            a = row[i]
            if not a:
                continue
            if i not in pivots:
                inv = pow(a, -1, p)
                pivots[i] = [x*inv % p for x in row]
                break
            row = [(x-a*y) % p for x, y in zip(row, pivots[i])]
    return len(pivots)


def recovered(ms):
    # Only smaller-side incidence is used for this nullspace.
    rows = [[1]+[(m >> i) & 1 for i in sites.SITES] for m in ms]
    from fractions import Fraction as F
    pivots = {}
    for row in rows:
        if len(pivots) == 33:
            break
        row = list(map(F, row))
        for i, a in enumerate(row):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [x/a for x in row]
                break
            old = pivots[i]
            for j in range(i, len(row)):
                row[j] -= a*old[j]
    assert set(pivots) == set(range(33))
    v = [F(0)]*33 + [F(1)]
    for i in reversed(range(33)):
        v[i] = -sum(x*y for x, y in zip(v, pivots[i]))
    v = [x/v[1] for x in v]
    assert all(x.denominator == 1 for x in v)
    v = list(map(int, v))
    assert all(sum(x*y for x, y in zip(row, v)) == 0 for row in rows)
    return v


def native():
    ms, ids, pairs = sites.masks(), sites.SITES, sites.PAIRS
    assert max(m.bit_count() for m in ms) == 16
    assert len(set(sum((m >> i) & 1 for m in ms) for i in ids)) == 33
    w = recovered(ms)
    assert w == [-1496]+[i*i for i in ids]
    X, Y = -w[0], sum(w)
    h = Y-X
    print("Smaller-side incidence | 6585 assignments | 33 distinct frequencies | rank 33/34")
    print("Recovered primitive weights 1^2 through 33^2 | totals", X, Y)
    counts = {e: sum((m>>e[0]) & (m>>e[1]) & 1 for m in ms) for e in pairs}
    missing = [e for e in pairs if not counts[e]]
    heavy = [e for e in missing if sum(w[i] for i in e) > X]
    assert (len(missing), len(heavy)) == (44, 38)
    print("Joint membership exclusions | 38 overweight | 6 other", [e for e in missing if e not in heavy])
    odd = sum(1 << i for i in ids if w[i] % 2)
    assert Counter((m & odd).bit_count() for m in ms if m >> 33) == {4: 61}
    print("Largest weight on smaller side | 61 assignments | always 3 other odd weights")
    # Homogeneous row coordinates [1, separated(i,j)...]. R_i evaluates to h x_i.
    R = {i: [-X]+[w[j] if i == k else w[k] if i == j else 0 for j,k in pairs] for i in ids}
    def joint(i, j):
        # Evaluates to 2 h x_i x_j.
        row = [x+y for x,y in zip(R[i], R[j])]
        row[1+pairs.index(tuple(sorted((i,j))))] -= h
        return row
    eq = [[-X*Y]+[w[i]*w[j] for i,j in pairs]] + [joint(*e) for e in missing]
    last = [-6*x for x in R[33]]
    for i in range(1,33,2):
        last = [x+y for x,y in zip(last, joint(i,33))]
    eq.append(last)
    assert rank_mod(eq) == 46
    # Exact lower bound via [1, x_i, x_i x_j] with duplicate columns permitted.
    # Each 33-bit block holds all x_i x_j for one i.
    rows = (1 | (m << 1) | sum(m << (35+33*(i-1)) for i in ids if m>>i & 1) for m in ms)
    assert binary_rank(rows) == 483
    print("Cut features | 529 columns including constant | rank >=483 mod 2 on lifted monomials")
    print("Constraint rank >=46 mod 1009 | exact real rank 483 | affine dimension 482")
    assert all(0 < sum(((m >> i) ^ (m >> j)) & 1 for m in ms) < len(ms) for i,j in pairs)


def controls():
    ntests = 0
    for n in range(5, 11):
        for k in range(2, (n-1)//2+1):
            pairs = list(combinations(range(n), 2))
            rows = [[1]+[int((i in g) != (j in g)) for i,j in pairs]
                    for g in combinations(range(n), k)]
            assert all(sum(r[1:]) == k*(n-k) for r in rows)
            assert rank_mod(rows) == len(pairs)
            ntests += 1
    print("Exchangeable one-equation controls", ntests)


if __name__ == "__main__":
    assert check_output([sys.executable, "-B", str(prior/"check.py")]) == (prior/"results.txt").read_bytes()
    print("Prior collective replay matched")
    controls()
    native()
    print("PASS")
