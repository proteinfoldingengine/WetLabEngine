"""Collective constraints. Run with python3 -B check.py. No packages."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from itertools import product
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
old = Path(__file__).resolve().parents[1] / "total"
for name, digest in {
    "check.py": "91fd7bc41b381d61ef6194e584aff23d55989e1a6ee8d38ae53bc7240110351a",
    "sites.py": "465eb4ae8cc10803cbeee8706e213d93baccc8a5ba442e0748b461ad689c191e",
    "results.txt": "bbba2ecd2dd31415b88147554d553b67595fc6be58769d8c4392a44071d32707"
}.items():
    assert sha256((old/name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(old))
import sites

N, X, Y = sites.N, sites.X, sites.Y
a, b = F(X, N), F(Y, N)
weights = {i: F(i*i, N) for i in sites.SITES}


def counts():
    p = [F(1)]
    for t in weights.values():
        p = [(1-t)*r+t*s for r, s in zip(p+[0], [0]+p)]
    assert sum(p) == sum(i*x for i, x in enumerate(p)) == 1
    assert 1-2*a == F(51, 67) > p[1] and sum(p[3:]) > 0
    print("Independent sites | P(1) %.10f | P(>=3) %.10f | minimum P(1) gap %.10f" %
          (p[1], sum(p[3:]), 1-2*a-p[1]))
    # Exchange an even and odd site, or retain the initial group. Preserve
    # 16+17 sites, their densities and 256 entangled pairs, varying group weights.
    L = set(range(2, 34, 2))
    groups = [L] + [L ^ {i,j} for i in sorted(L) for j in sites.SITES if j not in L]
    d = (1-p[1])/2
    for g in groups:
        h = sum(weights[i] for i in g)
        assert len(g) == 16 and min(h, 1-h) > d
        assert sum((d, 1-h-d, h-d, d)) == 1
        assert (1-h-d)+(h-d) == p[1]
    assert all(any((i in g) != (j in g) for g in groups) for i,j in sites.PAIRS)
    print("Changed group weights |", len(groups), "controls match independent P(1)")


def partitions():
    masks = sites.masks()
    split = [0]*len(sites.PAIRS)
    worst = None
    # At d=z=a and w=0, cross-pair PPT determinant after dividing by x*y.
    for m in masks:
        J = [i for i in weights if m >> i & 1]
        R = [i for i in weights if not m >> i & 1]
        assert sum(i*i for i in J) == X and sum(i*i for i in R) == Y
        assert 3 <= len(J) <= 16 and len(R) >= 17
        # Worst pair in each assignment by monotonicity in x,y.
        x, y = F(max(J)**2, X), F(max(R)**2, Y)
        gap = (a-a*y)*(b-a*x)-a*a
        assert gap > 0
        worst = gap if worst is None else min(worst, gap)
        for k, (i,j) in enumerate(sites.PAIRS):
            split[k] += ((m >> i) ^ (m >> j)) & 1
    assert min(split) > 0 and max(split) < len(masks)
    print("Assignments",len(masks),"| depths at least 17 | all cross pairs PPT at d=z=a | minimum scaled gap", worst)
    print("Pairs separable somewhere at the same genuinely entangled logical state",len(split))


def bounds():
    # X-shaped completions. Compare both original determinant constraints
    # with those of the partial transpose, without taking square roots.
    total = genuine = 0
    for i, j, k in product(range(101), range(11), range(11)):
        d = a*i/100
        f = (a-d)*(b-d)
        W, Z = f*j/10, d*d*k/10
        assert f >= W and d*d >= Z
        ppt = min(d*d-W, f-Z) >= 0
        assert (not ppt) == (max(W,Z) > min(d*d,f))
        if d == a*b:
            assert ppt
        total += 1
        genuine += int(not ppt)
    d = a*b
    assert (a-d)*(b-d) == d*d
    print("Exact aggregate grid", total, "| forced genuine", genuine, "| boundary at ab passes")


if __name__ == "__main__":
    assert check_output([sys.executable, "-B", str(old/"check.py")]) == (old/"results.txt").read_bytes()
    print("Previous total-structure checks matched")
    counts()
    partitions()
    bounds()
    print("PASS")
