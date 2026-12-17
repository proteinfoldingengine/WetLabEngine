"""Unlabeled structure checks. Python 3.10+, exact integers and rationals."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from subprocess import check_output
import sys
import sites

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

root = Path(__file__).resolve().parents[1]
old = root / "definition"
for name, digest in {
    "check.py": "e0c2dd2a8afddbd997672db3696ef127cb64f92d295ebb8fb1faaea95dd063ab",
    "sites.py": "a80ca197bdff63133f083573ebf4496aa532f23c16f037eefd19adfc9714e3ea",
    "results.txt": "fbeb8ba5ee0c7a1922806718aeaad7625f8a6c804b9e249e860859939a3d7990",
}.items():
    assert sha256((old / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(old))
from check import constraints, kernel, rank, reductions, I, X, Z, labels


def order_test():
    # For differences in one group's marginal, the coefficients of dt^2 and
    # |dz|^2 are eta^2 and eta. Independent logical alternatives realize
    # each direction separately in each group in the full support model.
    coeff = {}
    for n, (group, norm) in enumerate(((sites.L, sites.X), (sites.R, sites.Y))):
        for i in group:
            e = F(i*i, norm)
            coeff[i] = (0,)*(2*n) + (e*e, e) + (0,)*(2-2*n)
    order = {(i, j) for i, j in product(coeff, repeat=2) if i != j and
             all(x <= y for x, y in zip(coeff[i], coeff[j]))}
    covers = {(i, j) for i, j in order if
              not any((i, k) in order and (k, j) in order for k in coeff)}
    assert len(order) == 256
    assert covers == {(i, i+1) for i in range(1, 33) if i != 16}
    # Every within-group ratio factors through exactly the intermediate sites.
    assert all(sum((i, k) in order and (k, j) in order for k in coeff) == j-i-1
               for i, j in order)
    print("Distinguishability on full support | 256 strict comparisons | 31 covers equal original paths")


def descriptions():
    # Same ambient space, same two lifted projectors in two identifications.
    # The controlled flip preserves the left space and identifies the right
    # spaces. Row-space equality of constraints certifies equal kernels.
    T = ((1, 1), (0, 1))
    TX = ((1, 1), (1, 0))
    minus, plus = (I, Z, T), (I, Z, TX)
    P = [labels.index((a, s, b ^ int(s == 2))) for a, s, b in labels]

    def flip(v):
        return [v[i] for i in P]

    eq, alt = constraints(minus), constraints(plus)
    assert all(P[P[i]] == i for i in range(12))
    for r in (slice(None, 6), slice(6, None)):
        assert rank(eq[r] + [flip(v) for v in alt[r]]) == rank(eq[r]) == rank(alt[r])
    for m in (eq, alt):
        K = kernel(m, 12)
        dims = [reductions(K, sub)[0] for sub in ((0,), (1,), (2,), (0, 1), (1, 2))]
        assert dims == [2, 3, 2, 3, 4]
        assert len(K) == 2 == 2*dims[-2]+2*dims[-1]-12
        assert rank(m[:6]) == 6 and rank(m[6:]) == 4
    # A B-factor requires a common eigenline of Z and the third matrix.
    # Since Z has only the two coordinate eigenlines this exhausts all rays.
    assert [[j for j in range(2) if M[1-j][j] == 0] for M in (T, TX)] == [[0], []]
    u = [(1 if s != 2 else -1)*int(b == 0 and (a == s or s == 2)) for a, s, b in labels]
    for w, m, r in ((u, eq, 1), (flip(u), alt, 2)):
        assert all(sum(x*y for x, y in zip(w, row)) == 0 for row in m)
        assert reductions([w], (2,))[0] == r
    print("Same two global projectors | unique local rules 3,4 in each split | private rank 1 vs 2")


# Pauli products use the integers 0,1,2,3 for I,X,Y,Z. Coefficients are
# real integers; multiplication phases use powers of i modulo four.
def phase(i, j):
    if not i or not j or i == j:
        return 0
    return 1 if (i, j) in ((1, 2), (2, 3), (3, 1)) else 3


def anti(U, V):
    ans = {}
    for (i, j), x in U.items():
        for (k, l), y in V.items():
            q = (phase(i, k)+phase(j, l)) % 4
            if q in (0, 2):
                label = (i ^ k, j ^ l)
                ans[label] = ans.get(label, 0) + (2 if q == 0 else -2)*x*y
    return {label: val for label, val in ans.items() if val}


def alternatives():
    axes = range(1, 4)
    local = [{(i, 0): 1} for i in axes] + [{(0, i): 1} for i in axes]
    extra = [{(1, 1): 1, (2, 2): 1}, {(1, 2): 1, (2, 1): -1}]
    assert not anti(*extra)
    assert all(anti(t, t) == {(0, 0): 4, (3, 3): -4} for t in extra)
    assert all(all(i*j == 0 for i, j in anti(p, t)) for p in local for t in extra)
    assert all(not anti(p, q) for i, p in enumerate(local) for j, q in enumerate(local)
               if i != j and i//3 == j//3)
    basis = list(product(range(4), repeat=2))[1:]
    def vec(P):
        return [P.get(k, 0) for k in basis]
    assert [15-rank(list(map(vec, w))) for w in
            (local, local+extra, local[:2]+local[3:5], local[:2]+local[3:5]+extra)] == [9, 7, 11, 9]
    # Check the structural identities on a grid, in addition to the proof.
    ops = []
    for coef in product((-1, 0, 1), repeat=8):
        if not any(coef):
            continue
        t = {k: sum(x*p.get(k, 0) for p, x in zip(local+extra, coef)) for k in basis}
        t = {k: v for k, v in t.items() if v}
        if set(anti(t, t)) == {(0, 0)}:
            ops.append((coef, t))
    pairs = 0
    for (u, p), (v, q) in product(ops, repeat=2):
        if not anti(p, q):
            assert (not any(u[3:]) and not any(v[3:])) or (
                not any(u[:3]+u[6:]) and not any(v[:3]+v[6:]))
            pairs += 1
    assert pairs > 0
    print("Logical families | variation dimensions 9,7,11,9 | involution directions tested",
          len(ops), "| ordered anticommuting pairs", pairs)


if __name__ == "__main__":
    assert check_output([sys.executable, "-B", str(old / "check.py")]) == (old / "results.txt").read_bytes()
    print("Prior definition replay matched")
    descriptions()
    alternatives()
    sites.run()
    order_test()
    print("PASS")
