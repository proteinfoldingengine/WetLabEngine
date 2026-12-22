"""Exact independent interpolation check for candidate 46, source sign −1, pair 01.

Run python check39.py > check39.json from the workspace root.
Optional positional arguments give the archived result, Pauli inputs and Batch 38
crossing result, in that order. Only the Python 3 standard library is needed.

Each connected matrix entry has degree at most two in each interpolation
parameter. Its determinant has degree at most six in each. We interpolate
degree four from 25 values and verify equality on a seven by seven grid.
The degree-six bound then guarantees the polynomial identity everywhere.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled")

ARCHIVE_HASH = "a60feb6ab4506e8049d72c6a4e85627ae6f9137e3509aa9da44e14f6f151df56"
PAULI_HASH = "3cc5e04be992c99022c76d3f6309ab2cb00c8658d7621ad0ace613d1337cd218"
CROSSING_HASH = "b4731fcaa43a1cc15db513cbcfbcb8422697c36ee4ea30f0a17185f0b31eab7e"
AXES = "XYZ"
EIGHT = range(8)
FIVE = range(5)
KNOTS = tuple(F(i, 4) for i in FIVE)
TEST = KNOTS + (F(1, 3), F(2, 3))
BRACKET = ("0.21949303007447", "0.21949303007448")


def load(path, digest):
    b = path.read_bytes()
    assert sha256(b).hexdigest() == digest, path
    return json.loads(b, parse_float=F)


def dyadic(s):
    """Read a hexadecimal binary number without a floating-point conversion."""
    mantissa, exponent = s.lower().split("p")
    integer, fractional = mantissa.split(".")
    return int(integer + fractional, 16) * F(2) ** (int(exponent) - 4 * len(fractional))


def pauli_action(word, j):
    """Return the row and phase exponent of a Pauli word acting on column j."""
    row, phase = j, 0
    for op, mask in zip(word, (4, 2, 1)):
        if op in "XY":
            row ^= mask
        if op == "Y":
            phase += 1
        if op in "YZ" and j & mask:
            phase += 2
    return row, phase % 4


def from_pauli(coefficients):
    # Each matrix is a pair of real and imaginary rational arrays.
    words = ["III"]
    for i, a in product(range(3), AXES):
        words.append("I" * i + a + "I" * (2-i))
    for (i, j), a, b in product(((0, 1), (1, 2), (2, 0)), AXES, AXES):
        word = ["I"] * 3
        word[i], word[j] = a, b
        words.append("".join(word))
    assert len(coefficients) == 36 and len(set(words)) == 37
    out = [[[F(0) for _ in EIGHT] for _ in EIGHT] for _ in range(2)]
    for w, coefficient in zip(words, [F(1), *coefficients]):
        for column in EIGHT:
            row, phase = pauli_action(w, column)
            out[phase % 2][row][column] += (-1)**(phase // 2) * coefficient / 8
    return out


def trace_and_positivity(rho):
    # Real representation of a Hermitian matrix, then exact Schur complements.
    x, y = rho
    a = [u + [-v for v in w] for u, w in zip(x, y)] + [w + u for u, w in zip(x, y)]
    assert len(a) == 16 and all(len(r) == 16 for r in a)
    assert a == list(map(list, zip(*a)))
    while a:
        pivot = a[0][0]
        assert pivot > 0
        a = [[v - row[0] * u / pivot for v, u in zip(row[1:], a[0][1:])] for row in a[1:]]
    return sum(x[i][i] for i in EIGHT)


def b_conjugation(matrix):
    # B = ZII − XXI.  B flips both leading bits in its off-diagonal term.
    sign = [1 if i < 4 else -1 for i in EIGHT]
    return [[sign[i]*sign[j]*matrix[i][j] - sign[i]*matrix[i][j^6]
             - sign[j]*matrix[i^6][j] + matrix[i^6][j^6]
             for j in EIGHT] for i in EIGHT]


def moments(rho, q):
    """Form the two single-site means and nine pair moments after the channel."""
    post = []
    for part in rho:
        conjugate = b_conjugation(part)
        post.append([[(1+q)*part[i][j]/2 + (1-q)*conjugate[i][j]/4
                      for j in EIGHT] for i in EIGHT])
    assert sum(post[0][i][i] - rho[0][i][i] for i in EIGHT) == 0
    out = []
    for a, b in product("IXYZ", repeat=2):
        if a == b == "I":
            continue
        real, imag = F(0), F(0)
        for j in EIGHT:
            i, phase = pauli_action(a+b+"I", j)
            x, y = post[0][j][i], post[1][j][i]
            u, v = ((x, y), (-y, x), (-x, -y), (y, -x))[phase]
            real += u
            imag += v
        assert imag == 0
        out.append(real)
    return out


def det01(left, right, t):
    # Interpolate the state moments before centering each entry.
    m = [(1-t)*u + t*v for u, v in zip(left, right)]
    a, b, c, d, e, f, g, h, i = (
        m[4+4*j+k] - m[3+4*j]*m[k] for j, k in product(range(3), repeat=2)
    )
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def basis(x):
    return [comb(4, k)*x**k*(1-x)**(4-k) for k in FIVE]


def solve(values):
    # Interpolate each column in the first variable, then transpose.
    rows = [basis(x) + list(v) for x, v in zip(KNOTS, values)]
    for i in FIVE:
        pivot = rows[i][i]
        assert pivot
        rows[i] = [v/pivot for v in rows[i]]
        for j in FIVE:
            if j != i:
                factor = rows[j][i]
                rows[j] = [a - factor*b for a, b in zip(rows[j], rows[i])]
    return list(zip(*(row[5:] for row in rows)))


def profile(coefficients, q):
    return [sum(v*w for v, w in zip(column, basis(q))) for column in zip(*coefficients)]


def check(left, right, old_q_power, old_pauli):
    samples = {}
    for q in TEST:
        u, v = moments(left, q), moments(right, q)
        samples[q] = {t: det01(u, v, t) for t in TEST}
        if old_q_power is not None:
            assert samples[q][0] == sum(c*q**k for k, c in enumerate(reversed(old_q_power)))
    coeff = solve(solve([[samples[q][t] for t in KNOTS] for q in KNOTS]))
    assert [row[-1] for row in coeff] == old_pauli[::-1]
    for q in TEST:
        at_q = profile(coeff, q)
        for t in TEST:
            assert sum(c*w for c, w in zip(at_q, basis(t))) == samples[q][t]
    # The derivative in q is a convex combination of these 20 differences.
    derivative = [[4*(coeff[i+1][j] - coeff[i][j]) for j in FIVE] for i in range(4)]
    floor = min(map(min, derivative))
    assert floor > 0
    lo, hi = (profile(coeff, F(q)) for q in BRACKET)
    assert max(lo) < 0 < min(hi)
    return {
        "bernstein": [list(map(str, row)) for row in coeff],
        "dq_bernstein": [list(map(str, row)) for row in derivative],
        "dq_lower_bound": str(floor),
        "at_q_lower_bernstein_t": list(map(str, lo)),
        "at_q_upper_bernstein_t": list(map(str, hi)),
        "degree_six_grid_checks": len(TEST)**2,
        "unique_simple_root_for_every_t": True
    }


def main():
    parser = ArgumentParser(description=__doc__)
    for name, default in (("archive", "archive39/82/RESULT.json"),
                          ("pauli", "../batch38/candidate46.json"),
                          ("crossing", "../batch38/exit38.json")):
        parser.add_argument(name, type=Path, nargs="?", default=default)
    args = parser.parse_args()
    source = load(args.archive, ARCHIVE_HASH)
    assert source["all_valid"] and (source["candidate_index"], source["lambda"], source["edge"]) == (46, -1, [0, 1])
    raw = [[[dyadic(cell[k]) for cell in row] for row in source["input_hex"]] for k in range(2)]
    trace = trace_and_positivity(raw)
    assert trace != 1 and trace > 0
    normalized = [[[x/trace for x in row] for row in part] for part in raw]
    pauli = from_pauli(list(map(F, load(args.pauli, PAULI_HASH)["coefficients"])))
    assert trace_and_positivity(normalized) == trace_and_positivity(pauli) == 1
    prior = list(map(F, load(args.crossing, CROSSING_HASH)["crossing"]["bernstein"]))
    old_q = list(map(F, source["determinant_coefficients_descending"]))
    print(json.dumps({
        "candidate": 46, "lambda": -1, "edge": [0, 1],
        "source_sha256": {"archive": ARCHIVE_HASH, "pauli": PAULI_HASH, "crossing": CROSSING_HASH},
        "raw_trace": str(trace), "positive_definite_inputs": True,
        "coefficient_order": "First index q, second t, both increasing on [0,1]",
        "t_zero": "Normalized archived state or raw algebraic control as labeled",
        "t_one": "Batch 38 rational Pauli reconstruction",
        "q_bracket": list(BRACKET),
        "normalized": check(normalized, pauli, None, prior),
        "raw": check(raw, pauli, old_q, prior)
    }, indent=2))


if __name__ == "__main__":
    main()
