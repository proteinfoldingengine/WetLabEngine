"""Exact linear-channel checks. Python 3.10+, standard library.
Run python channel38.py and compare stdout with channel38.json.
Use integer realifications of dense 8 x 8 complex matrices.
"""
import json
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

bits = list(product((0, 1), repeat=3))
ix = range(16)
edges = [(0, 1), (1, 2), (2, 0)]
axes = "XYZ"


def dense(f):
    return [[f(i, j) for j in ix] for i in ix]


def transpose(a):
    return dense(lambda i, j: a[j][i])


def mul(a, b):
    cols = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def add(*terms):
    return dense(lambda i, j: sum(w*a[i][j] for w, a in terms))


def sandwich(a, m):
    return mul(mul(a, m), transpose(a))


def pauli(word):
    # Realification [[Re,-Im],[Im,Re]]. Y|0>=i|1>, Y|1>=-i|0>.
    def entry(i, j):
        target = list(bits[j % 8])
        phase = 0
        for k, op in enumerate(word):
            if op in "YZ":
                phase += 2*target[k]
            if op == "Y":
                phase += 1
            if op in "XY":
                target[k] ^= 1
        if target != list(bits[i % 8]):
            return 0
        return [1, 0, -1, 0][(phase + j//8 - i//8) % 4]
    return dense(entry)


words = {''.join(w): pauli(w) for w in product("IXYZ", repeat=3)}
P, Q, identity = [words[w] for w in ("ZII", "XXI", "III")]
U, V = add((1, P), (1, Q)), add((1, P), (-1, Q))
D = mul(P, Q)
assert mul(U, U) == mul(V, V) == add((2, identity))
assert mul(U, V) == add((-2, D)) and mul(V, U) == add((2, D))
assert mul(D, transpose(D)) == identity
spin = dense(lambda i, j: words["YYY"][i][j]*(1 if j < 8 else -1))
terms = {w: [(i, j, a[i][j]) for i in ix for j in ix if a[i][j]]
         for w, a in words.items()}


def coefficients(a, denominator):
    # The matrices encode numerators of 8 rho. Realification doubles the trace.
    return {w: F(sum(k*a[i][j] for i, j, k in loc), 16*denominator)
            for w, loc in terms.items()}


def label(*sites):
    s = list("III")
    for k, op in sites:
        s[k] = op
    return ''.join(s)


def connected(c, i, j):
    return [[c[label((i, a), (j, b))]-c[label((i, a))]*c[label((j, b))]
             for b in axes] for a in axes]


def diagonal(x, y, z):
    return [[x, 0, 0], [0, y, 0], [0, 0, z]]


def state(s, beta, fixed):
    # Numerator with denominator 64. 'fixed' holds all Z,Z,X outcome probabilities fixed.
    base = {"III": 64, "YZZ": 5*s, "IYZ": beta}
    for i, j in edges:
        for a in axes:
            base[label((i, a), (j, a))] = 4
    if fixed:
        del base["XXI"], base["YYI"]
        base.update(XYI=4, YXI=-4)
    return add(*[(v, words[w]) for w, v in base.items()])


def channel(a, x, y):
    u, v = x.denominator, y.denominator
    p, m = x.numerator, y.numerator
    weights = [(u+p)*(v+m), (u-p)*(v+m), (u+p)*(v-m), (u-p)*(v-m)]
    assert min(weights) >= 0 and sum(weights) == 4*u*v
    i, j, k, l = weights
    return add((2*i, a), (j, sandwich(U, a)), (k, sandwich(V, a)),
               (2*l, sandwich(D, a))), 8*u*v


def check(beta, fixed):
    pair = [state(s, beta, fixed) for s in (1, -1)]
    assert sandwich(spin, pair[0]) == pair[1]
    ca, cb = [coefficients(a, 64) for a in pair]
    assert [w for w in ca if ca[w] != cb[w]] == ["YZZ"]
    rows = []
    e = F(1, 16)
    for x, y in product((F(1), F(1, 2), F(1, 4)), repeat=2):
        d, b, q = (x+y)/2, (y-x)/2, x*y
        ts, scores, probabilities = [], [], []
        for s, a in zip((1, -1), pair):
            out, den = channel(a, x, y)
            assert transpose(out) == out
            c = coefficients(out, den*64)
            assert c["III"] == 1 and sum(map(abs, c.values()))-1 <= F(41+beta, 64)
            diag = [F(out[i][i], 8*64*den) for i in range(8)]
            assert sum(diag) == 1 and min(diag) > 0
            probabilities.append(diag)
            z = 0 if fixed else b*e
            assert [[c[label((i, a))] for a in axes] for i in range(3)] == [
                [0, 0, z], [0, 0, -z], [0, 0, 0]]
            c01, c12, c20 = [connected(c, i, j) for i, j in edges]
            if fixed:
                assert c01 == [[0, q*e, 0], [-q*e, 0, 0], [0, 0, e]]
                assert c["ZZI"] == e
                assert all(c[w] == 0 for w in ("ZII", "IZI", "IIX", "ZIX", "IZX", "ZZX"))
            else:
                assert c01 == diagonal(d*e, d*e, e+z*z)
            assert c20 == diagonal(d*e, q*e, d*e)
            expected = diagonal(e, d*e, d*e)
            expected[1][2] = (beta*d+5*s*b)/64
            assert c12 == expected
            tangent = (c12[2][1]-c12[1][2])/(c12[1][1]+c12[2][2])
            assert tangent == -(beta+5*s*b/d)/8
            ts.append(tangent)
            scores.append(1/(1+tangent*tangent))
        assert probabilities[0] == probabilities[1]
        assert (scores[0] == scores[1]) == (b == 0 or beta == 0)
        if beta and b:
            assert (scores[0] < scores[1]) == (b > 0)
        if x == F(1, 4) and y == 1 and beta:
            assert ts == [F(-3, 4), 0] and scores == [F(16, 25), 1]
        rows.append([str(r) for r in (x, y, *ts, *scores)])
    return rows


if __name__ == "__main__":
    results = {}
    for beta in (0, 3):
        main = check(beta, False)
        assert main == check(beta, True)
        results[str(F(beta, 64))] = main
    print(json.dumps(dict(columns=["x", "y", "tan+", "tan-", "cos_squared+", "cos_squared-"],
                          coordinate_rows_by_beta=results,
                          checked_states=72,
                          trace_rules=["1 + 2 cos", "cos for fixed ZZX probabilities"]),
                     indent=2))
