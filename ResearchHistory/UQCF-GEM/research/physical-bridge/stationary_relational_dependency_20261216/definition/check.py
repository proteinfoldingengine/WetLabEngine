"""Exact tests of local identification, support and variation. Python 3.10+."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

root = Path(__file__).resolve().parents[1]
old = root / "origin"
for name, digest in {
    "check.py": "cc3667113bae698963bf2277c1deb3d56fb23989f182e2d633df3da2f779334d",
    "results.txt": "9ce7e498d9cafa9764acc5f9aa5cf40d6568f1a16dcc3ca139916a2e993d8a5a",
}.items():
    assert sha256((old / name).read_bytes()).hexdigest() == digest


def eliminate(rows, width):
    m = [list(map(F, r)) for r in rows]
    pivots = []
    assert all(len(r) == width for r in m)
    for i in range(width):
        j = len(pivots)
        p = next((r for r in range(j, len(m)) if m[r][i]), None)
        if p is None:
            continue
        m[j], m[p] = m[p], m[j]
        m[j] = [x / m[j][i] for x in m[j]]
        for h in range(len(m)):
            if h != j and m[h][i]:
                m[h] = [x-m[h][i]*y for x, y in zip(m[h], m[j])]
        pivots.append(i)
    return m[:len(pivots)], pivots


def kernel(rows, n):
    m, pivots = eliminate(rows, n)
    result = []
    for i in range(n):
        if i not in pivots:
            v = [F(j == i) for j in range(n)]
            for row, p in zip(m, pivots):
                v[p] = -row[i]
            result.append(v)
    return result


def rank(rows):
    return len(eliminate(rows, len(rows[0]))[1]) if rows else 0


I = ((1, 0), (0, 1))
X = ((0, 1), (1, 0))
Z = ((1, 0), (0, -1))
base = (X, Z, I)
labels = list(product(range(2), range(3), range(2)))


def mix(R):
    # Change only the relative identification of the same S in the right rule.
    assert all(sum(x*y for x, y in zip(r, t)) == int(i == j)
               for i, r in enumerate(R) for j, t in enumerate(R))
    return [[[sum(r[k]*base[k][i][j] for k in range(3))
              for j in range(2)] for i in range(2)] for r in R]


def constraints(M):
    # C requires the A coefficient at s=0,1,2 to lie on e0,e1,e0+e1.
    vanish = ((0, 1), (1, 0), (1, -1))
    L = [[vanish[j][a]*int(s == j and b == h) for a, s, b in labels]
         for j, h in product(range(3), range(2))]
    R = [[M[s][k][b]*int(a == h) for a, s, b in labels]
         for h, k in product(range(2), repeat=2)]
    assert rank(L) == 6 and rank(R) == 4
    return L+R


def slices(K, keep):
    # List the coefficient matrices for a vector, with kept indices on rows.
    ix = [tuple(z[t] for t in keep) for z in labels]
    rest = [tuple(z[t] for t in range(3) if t not in keep) for z in labels]
    table = {(i, j): n for n, (i, j) in enumerate(zip(ix, rest))}
    return [[[v[table[i, j]] for j in sorted(set(rest))] for i in sorted(set(ix))] for v in K]


def reductions(K, keep):
    mats = slices(K, keep)
    support = rank([col for mat in mats for col in zip(*mat)])
    # All basis dyads. Real rational rank here equals complex rank, which is
    # the real dimension of the Hermitian image of the partial trace.
    images = [[sum(x*y for x, y in zip(r, t)) for r in U for t in V]
              for U, V in product(mats, repeat=2)]
    return support, rank(images), images


def check_invertible(u, v):
    assert u*u+v*v == 1 and u*u != v*v
    M = mix(((u, 0, v), (0, 1, 0), (-v, 0, u)))
    eq = constraints(M)
    K = kernel(eq, 12)
    assert len(K) == 2
    sl, rl, _ = reductions(K, (0, 1))
    sr, rr, _ = reductions(K, (1, 2))
    ss, rs, _ = reductions(K, (1,))
    assert (sl, sr, ss) == (3, 4, 3)
    assert (rl, rr, rs) == (4, 4, 4 if u*v else 3)
    assert 2*sl + 2*sr - 12 == len(K)  # uniqueness by dimension

    # Two orthogonal global vectors parameterized by eigenvectors of X.
    states, probs = [], []
    for sign in (1, -1):
        coeff = [(F(1)/(v+u*sign), F(1)/(v+u*sign)*sign),
                 (F(1), F(-sign)), (-F(1)/(u-v*sign), -F(sign)/(u-v*sign))]
        state = [coeff[s][b]*int(s == a or s == 2) for a, s, b in labels]
        assert all(sum(t*w for t, w in zip(row, state)) == 0 for row in eq)
        weight = [sum(t*t for t, z in zip(state, labels) if z[1] == j) for j in range(3)]
        probs.append(weight[2]/sum(weight))
        states.append(state)
    assert sum(x*y for x, y in zip(*states)) == 0
    assert rank(states) == 2
    if not v:
        assert probs == [F(1, 2)]*2
        # All three projectors compress to scalars on the entire support.
        for p, q in product(K, repeat=2):
            parts = [sum(r*t for r, t, z in zip(p, q, labels) if z[1] == i) for i in range(3)]
            assert parts[0] == parts[1] and parts[2] == 2*parts[0]
        # Independent Y-sign control in logical coordinates 0,1.
        std = [[F((s == a or s == 2)*[X, Z, ((-1, 0), (0, -1))][s][b][j])
                for a, s, b in labels] for j in range(2)]
        assert rank(std+K) == 2
        _, _, out = reductions(std, (1,))
        assert out[1] == out[2]   # the imaginary antisymmetric contribution vanishes
        assert [(p+q)/8 for p, q in zip(out[0], out[3])] == [
            F(1, 4), 0, 0, 0, F(1, 4), 0, 0, 0, F(1, 2)]
    elif u*v:
        assert probs[0] != probs[1]
    return probs


def controls():
    p = check_invertible(F(1), F(0))
    print("Fixed comparison | C,D,K spans 3,4,2 | S operator rank 3 | p2", p[0], "| Y pair equal on S")
    q = check_invertible(F(3, 5), F(4, 5))
    assert q == [F(1225, 1262), F(25, 662)]
    print("Varying comparison | C,D,K spans 3,4,2 | S operator rank 4 | p2", *q)
    for n in range(2, 34):
        check_invertible(F(n*n-1, n*n+1), F(2*n, n*n+1))
    print("Rational identifications | 32 additional exact checks")

    # Same rules at a 45-degree relative alignment. Scaling the two singular
    # matrices by sqrt(2) does not change K: the common output must be zero
    # because images of I+X and I-X meet only at 0.
    singular = [((1, 1), (1, 1)), Z, ((1, -1), (-1, 1))]
    K = kernel(constraints(singular), 12)
    assert len(K) == 2
    assert [reductions(K, p)[0] for p in ((0, 1), (1, 2), (1,))] == [2, 2, 2]
    print("Singular alignment | C,D,K recovered spans 2,2,2 | products allowed")

    # A second example with a single singular block. Mix 3I and 4X by
    # [[4,3],[-3,4]]/5, multiplying the entire list by 5 for exact arithmetic.
    initial = [((3, 0), (0, 3)), ((0, 4), (4, 0)), Z]
    tilted = [((12, 12), (12, 12)), ((-9, 16), (16, -9)), ((5, 0), (0, -5))]
    for j, M in enumerate((initial, tilted)):
        K = kernel(constraints(M), 12)
        assert len(K) == 2
        assert [reductions(K, p)[0] for p in ((0, 1), (1, 2), (1,))] == [3, 4-j, 3]
    witness = [int(a == s == 0)*(1-2*b) for a, s, b in labels]
    assert rank(K+[witness]) == 2
    print("Separate scaled control | shared span 3 | right span 4 to 3 | product becomes possible")

    # Two distinct, uniquely reconstructible rules permitting independence.
    valid = [(a, s, b) for a, s, b in product(range(2), range(2), range(3))
             if (a, s) != (1, 1) and (s, b) != (0, 2)]
    c, d = len({t[:2] for t in valid}), len({t[1:] for t in valid})
    assert (c, d, len(valid)) == (3, 5, 7) and 3*c+2*d-12 == len(valid)
    assert all((0, s, 0) in valid for s in (0, 1))
    print("Independent control | unique rules of sizes 3 and 5 | joint span 7 | shared qubit free")


if __name__ == "__main__":
    assert check_output([sys.executable, "-B", str(old / "check.py")]) == (old / "results.txt").read_bytes()
    print("Prior origin replay matched")
    controls()
    from sites import run
    run()
    print("PASS")
