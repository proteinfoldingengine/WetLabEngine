"""Exact control of the fixed-expectation and cross-pair claims.
Uses computational matrix entries and rational row reduction, with no NumPy.
"""
from fractions import Fraction as F
from itertools import combinations, product


def rank(rows):
    mat = [list(map(F, row)) for row in rows]
    r = 0
    for col in range(len(mat[0])):
        k = next((i for i in range(r, len(mat)) if mat[i][col]), None)
        if k is None:
            continue
        mat[r], mat[k] = mat[k], mat[r]
        scale = mat[r][col]
        mat[r] = [v/scale for v in mat[r]]
        for i in range(r+1, len(mat)):
            v = mat[i][col]
            if v:
                mat[i] = [x-v*y for x, y in zip(mat[i], mat[r])]
        r += 1
    return r


def require(condition):
    if not condition:
        raise AssertionError("exact control failed")


def entries(i, j, sign):
    m = [0]*16
    m[4*i+j] = 1
    if i != j:
        m[4*j+i] = sign
    return m


def partial(m):
    # The second block traces the first factor.
    return [sum(m[4*(2*i+k)+2*j+k] for k in (0, 1))
            for i, j in product(range(2), repeat=2)] + [
                sum(m[4*(2*k+i)+2*k+j] for k in (0, 1))
                for i, j in product(range(2), repeat=2)]


def pair_kernel(i, j):
    # Physical W amplitudes are proportional to site number.
    # Divide the logical 01 and 10 operator directions by their
    # group amplitude scales to keep the computation rational.
    # For a given group the three columns represent a traceless
    # population difference and two independent off-diagonal entries.
    def columns(site, total):
        p = F(site*site, total)
        return [(p, 0, 0, -p), (0, site, 0, 0), (0, 0, site, 0)]
    L = columns(i, sum(k*k for k in range(1, 17)))
    R = columns(j, sum(k*k for k in range(17, 34)))
    return [[u[2*x+z]*v[2*y+w] for x, y, z, w in product(range(2), repeat=4)]
            for u, v in product(L, R)]


if __name__ == "__main__":
    # Real symmetric and imaginary antisymmetric entries are separate.
    re = [entries(i, i, 1) for i in range(4)]
    re.extend(entries(i, j, 1) for i, j in combinations(range(4), 2))
    im = [entries(i, j, -1) for i, j in combinations(range(4), 2)]
    ranks = [rank([partial(m) for m in basis]) for basis in (re, im)]
    require(ranks == [5, 2])
    print("Partial-trace joint rank 5 + 2 = 7, kernel dimension 16 - 7 = 9")
    a, b = F(8, 67), F(59, 67)
    pi = [a*b, b*b, a*a, a*b]
    require(sum(pi) == 1 and min(pi) == F(64, 4489))
    require(pi[0]+pi[3] == F(944, 4489))
    print("Product minimum eigenvalue", min(pi), "variance", pi[0]+pi[3])
    pairs = list(product(range(1, 17), range(17, 34)))
    require(len(pairs) == 272)
    for i, j in pairs:
        cols = pair_kernel(i, j)
        require(all(not any(partial(c)) for c in cols))
        require(rank(cols) == 9)
    print("All 272 cross-pair restrictions have exact rank 9 on the complexified kernel")
    print("PASS")
