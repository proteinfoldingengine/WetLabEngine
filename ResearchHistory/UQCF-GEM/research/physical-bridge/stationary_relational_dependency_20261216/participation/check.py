"""Reproducible finite checks. Run with Python 3.10+ and assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
from subprocess import check_output
import runpy
import sys

from symmetry import rank, run as symmetry_checks

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]


def previous():
    parent = root / "sharing" / "check.py"
    digest = "fb784fb52a915f2847a5dc67fd5977193264a96651096d121402fd63c6448d8a"
    assert sha256(parent.read_bytes()).hexdigest() == digest
    expected = parent.with_name("results.txt").read_text().split("NumPy |")[0] + "PASS\n"
    assert check_output([sys.executable, "-B", str(parent)]).decode() == expected
    print("Prior sharing replay matched (standard library)")


def family():
    # Tensor basis: 0 = identity. A,S use X,Y,Z. B has 8 traceless generators.
    # The only brackets leaving V are AS vs SB terms with different S Paulis.
    # Their triple labels are distinct at fixed test, so cancellation is impossible.
    basis = set(product(range(4), range(4), range(9))) - {(0, 0, 0)}
    V = {p for p in basis if not (p[0] and p[2])}
    N = set(V)
    for x, t, y in V:
        seen = set()
        for a, s, b in V:
            if s and t and s != t and ((a and y) or (x and b)):
                triple = (a or x, s ^ t, b or y)
                assert triple in basis - V and triple not in seen
                seen.add(triple)
                N.discard((a, s, b))
    assert len(V) == 47 and len(N) == 14
    assert N == {p for p in V if p.count(0) == 2}
    ideals = [{p for p in N if p[j]} for j in range(3)]
    edges = [(i, j) for i, j in combinations(range(3), 2) if
             all(tuple(x or y for x, y in zip(p, q)) in V
                 for p, q in product(ideals[i], ideals[j]))]
    assert list(map(len, ideals)) == [3, 3, 8] and edges == [(0, 1), (1, 2)]
    print("Intrinsic family | dim V 47 | dim N 14 | ideal dimensions 3,3,8 | links AS,SB")

    def marginal(P, indices):
        result = Counter()
        for key, val in P.items():
            result[tuple(key[j] for j in indices)] += val
        return result

    def informative(P, i, j):
        L, R = marginal(P, [i]), marginal(P, [j])
        return any(p != L[x,] * R[y,] for (x, y), p in marginal(P, [i, j]).items())

    # All 12 eigenvalues positive, with identical one-site and AB marginals.
    counts = Counter()
    for i, j in product(range(-5, 6), repeat=2):
        r, t = F(i, 11), F(j, 11)
        P = {(a, s, b): (1 + r*a*s + t*s*b)/12
             for a, s, b in product((-1, 1), (-1, 1), (1, -1, 0))}
        assert min(P.values()) > 0 and sum(P.values()) == 1
        assert set(marginal(P, [0, 2]).values()) == {F(1, 6)}
        assert set(marginal(P, [1]).values()) == {F(1, 2)}
        pattern = informative(P, 0, 1), informative(P, 1, 2)
        assert pattern == (r != 0, t != 0)
        counts[pattern] += 1
    assert sorted(counts.values()) == [1, 10, 10, 100]
    print("Full-rank controls | neither 1 | AS only 10 | SB only 10 | both 100")


def site_checks():
    blocks = runpy.run_path(str(root / "boundary" / "check.py"))["blocks"]
    sites = tuple(range(1, 34))
    edges = [(i, i+1) for i in sites[:-1] if i != 16]
    left, right = sorted(blocks(sites, edges), key=len)
    norm2 = sum(i*i for i in sites)
    eta = {i: F(i*i, norm2) for i in sites}
    assert (norm2, len(left), len(right)) == (12529, 16, 17)
    # Sparse vacuum and unnormalized single-occupation vector with c_i=i.
    def lowering(state, i):
        bit = 1 << (i-1)
        return {k ^ bit: F(v, i) for k, v in state.items() if k & bit}
    vacuum = {0: 1}
    ray = {1 << (i-1): i for i in sites}
    for i in sites:
        assert lowering(vacuum, i) == {}
        assert lowering(ray, i) == {0: 1}
    joins = 0
    for i, j in product(left, right):
        assert len(blocks(sites, edges + [(i, j)])) == 1
        for v in (vacuum, ray):
            assert lowering(v, i) == lowering(v, j)
        joins += 1
    assert joins == 272
    # At the original group product any distinct cross pair is a product,
    # although every single site has positive occupation and full rank.
    for i, j in product(left, right):
        x, y = eta[i], eta[j]
        assert 0 < x < 1 and 0 < y < 1
        assert (1-x)*(1-y)*x*y == (x*(1-y))*((1-x)*y)
    print("33 sites | original product allowed | joined alternatives 272 | vacuum and ray pass")
    # D^2 changes by eta^2 on diagonal differences and eta on coherences.
    for i in sites:
        e = eta[i]
        for dt, dc2 in ((1, 0), (0, 1), (F(1, 3), F(2, 9))):
            d2 = dt**2 + dc2
            local2 = (e*dt)**2 + e*dc2
            assert 0 < e*e*d2 <= local2 <= e*d2
    pairs = list(combinations(sites, 2))
    for t in (F(0), F(1, 10**6), F(1, 2), F(1)):
        minors = [-t*t*eta[i]*eta[j] for i, j in pairs]
        assert sum(x < 0 for x in minors) == (528 if t else 0)
    print("Joined support | 33 injective reductions | negative minors 0 at vacuum, 528 at each positive test weight")


def rotate_common_site():
    # After compressing each private component to vacuum and its one-ray,
    # the supports have bases 00, 10 + alpha 01 and 00, 01 + beta 10.
    # Rotate S only on the right by [[x,-y],[y,x]] up to normalization.
    labels = list(product(range(2), repeat=3))
    counts = Counter()
    for alpha, beta in product((F(1), F(-2), F(3, 7)), repeat=2):
        left = []
        for b in (0, 1):
            left.append([int(k == (0, 0, b)) for k in labels])
            left.append([int(k == (1, 0, b)) + alpha*(k == (0, 1, b)) for k in labels])
        for x, y in ((1, 0), (0, 1), (3, 4), (12, -5), (10**6, 1)):
            right = []
            for a in (0, 1):
                right.append([(x, y)[s]*(u == a and b == 0) for u, s, b in labels])
                right.append([(u == a)*((x, y)[s]*b + beta*(-y, x)[s]*(1-b))
                              for u, s, b in labels])
            assert rank(left) == rank(right) == 4
            dim = 8 - rank(left + right)
            assert dim == (2 if not y else 0)
            counts[dim] += 1
    assert counts == {2: 9, 0: 36}
    print("Relative orientation | 9 aligned, vacuum allowed | 36 misaligned, no state")


def three_levels():
    # AS order 0,1 and SB order 1,2. Permute the labels of S on the right only.
    labels = list(product(range(2), range(3), range(2)))
    def op(site, target, source, scale=1):
        M = [[0]*12 for _ in labels]
        for j, k in enumerate(labels):
            if k[site] == source:
                out = k[:site] + (target,) + k[site+1:]
                M[labels.index(out)][j] = scale
        return M

    def eq(L, R):
        return [[x-y for x, y in zip(l, r)] for l, r in zip(L, R)]

    def satisfies(M, vector):
        return all(sum(x*vector.get(k, 0) for x, k in zip(row, labels)) == 0 for row in M)

    counts = Counter()
    for alpha, beta in product((F(-2), F(1, 3), F(1), F(5, 2)), repeat=2):
        C = (eq(op(0, 0, 0), op(1, 0, 0)) +
             eq(op(0, 1, 0, alpha), op(1, 0, 1)))
        assert rank(C) == 8 and satisfies(C, {(1, 2, 0): 1})
        for d, z, w in permutations(range(3)):
            D = (eq(op(2, 1, 1), op(1, w, w)) +
                 eq(op(2, 0, 1), op(1, w, z, beta)))
            assert rank(D) == 8 and satisfies(D, {(0, d, 0): 1})
            nullity = 12 - rank(C+D)
            if d == 2:
                assert nullity == 1 and satisfies(C+D, {(1, 2, 0): 1})
                counts["product"] += 1
            elif d == 0 and w == 2:
                state = {(0, 0, 0): 1, (1, 1, 0): alpha, (1, 2, 1): alpha*beta}
                assert nullity == 1 and satisfies(C+D, state)
                ranks = []
                for site, n in enumerate((2, 3, 2)):
                    rows = [[state.get(k, 0) for k in labels if k[site] == idx]
                            for idx in range(n)]
                    ranks.append(rank(rows))
                assert ranks == [2, 3, 2]
                counts["both"] += 1
            else:
                assert nullity == 0
                counts["infeasible"] += 1
    assert counts == {"both": 16, "product": 32, "infeasible": 48}
    print("Three-level shared element | 96 checks | both forced 16 | product 32 | incompatible 48")


if __name__ == "__main__":
    previous()
    family()
    site_checks()
    rotate_common_site()
    three_levels()
    symmetry_checks()
    print("PASS")
