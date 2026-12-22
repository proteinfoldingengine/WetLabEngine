"""Exact fixed-fixture replay and finite-tilt checks. Python 3.10+, standard library.
Run python tilt37.py > tilt37.check and compare with tilt37.json.
The finite grid checks the formulas. The all-finite-tilt conclusion needs the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# Dense complex matrices with exact (real, imaginary) entries.
bits = list(product((0, 1), repeat=3))
idx = range(8)
edges = [(0, 1), (1, 2), (2, 0)]
signs = [-1, 0, 1]
grid = [F(-4, 5), F(-1, 2), F(0), F(1, 2), F(4, 5)]
c, x, y = F(1, 20), F(3, 5), F(4, 5)


def mul(p, q):
    a, b = p
    d, e = q
    return a*d-b*e, b*d+a*e


def total(entries):
    a, b = zip(*entries)
    return sum(a), sum(b)


def matrix(entry):
    return [[entry(i, j) for j in idx] for i in idx]


def compose(A, B):
    return matrix(lambda i, j: total(mul(A[i][k], B[k][j]) for k in idx))


def expect(A, B):
    a, b = total(mul(A[i][j], B[j][i]) for i in idx for j in idx)
    assert b == 0
    return a


def pauli(*factors):
    def entry(i, j):
        target = list(bits[j])
        val = (1, 0)
        for site, axis in factors:
            z = 1 - 2*target[site]
            if axis in "XY":
                target[site] ^= 1
            if axis == "Y":
                val = mul(val, (0, z))
            if axis == "Z":
                val = mul(val, (z, 0))
        return val if tuple(target) == bits[i] else (0, 0)
    return matrix(entry)


I = pauli()
P = [sum(1-2*b for b in row) for row in bits]


def state(sign):
    # Coefficients in hundredths, including the identity, then divide by eight.
    terms = [(100, I)]
    for i, j in edges:
        for word, weight in [('XX', 3), ('YY', 3), ('XY', 4), ('YX', -4),
                             ('ZZ', 5), ('XYZ', sign), ('YXZ', -sign)]:
            terms.append((weight, pauli(*zip((i, j, 3-i-j), word))))
    # Each (I +/- Q)/8 is diagonal in a product basis. Its mixture weight
    # is the absolute coefficient. The remaining mass multiplies I/8.
    mass = F(sum(abs(w) for w, _ in terms[1:]), 100)
    assert mass == F(57 + 6*abs(sign), 100) < 1
    A = matrix(lambda i, j: total(mul((w, 0), Q[i][j]) for w, Q in terms))
    assert expect(A, I) == 800
    for i, j in product(idx, repeat=2):
        a, b = A[i][j]
        assert A[j][i] == (a, -b) and (P[i] == P[j] or a == b == 0)
    return A, mass


def reductions(A):
    # All six nonempty proper subsets, by explicit partial trace.
    out = {}
    for mask in range(1, 7):
        for i, j in product(idx, repeat=2):
            if (i ^ j) & (7 ^ mask) == 0:
                key = mask, i & mask, j & mask
                out[key] = total([out.get(key, (0, 0)), A[i][j]])
    assert len(out) == 60
    return out


def moments(A):
    power, traces = I, []
    for k in range(1, 9):
        power = compose(power, A)
        traces.append(F(expect(power, I), 800**k))
    return traces


def corr(A, i, j):
    def value(a, b):
        r, t = (i, a), (j, b)
        return expect(A, pauli(r, t)) - expect(A, pauli(r))*expect(A, pauli(t))
    return [[value(a, b) for b in 'XYZ'] for a in 'XYZ']


def check(sign, A, u):
    # exp(s P)/cosh(s)^3 acts on columns. Commutation was checked in state().
    w = [prod(1+u*(1-2*b) for b in row) for row in bits]
    scaled_Z = sum(A[j][j][0]*w[j] for j in idx)/800
    assert scaled_Z == 1+3*c*u*u
    B = matrix(lambda i, j: mul(A[i][j], (w[j]/(800*scaled_Z), 0)))
    assert expect(B, I) == 1
    diagonal = tuple(B[j][j][0] for j in idx)
    M = sum(P[j]*diagonal[j] for j in idx)/3
    assert M == u*(1+2*c+c*u*u)/scaled_Z

    h, f = F(sign, 100), (1-u*u)/scaled_Z
    a, b, z = f*c*x, f*(c*y+h*u), f*f*c*(1-c*u*u)
    blocks = [corr(B, i, j) for i, j in edges]
    assert all(C == [[a, b, 0], [-b, a, 0], [0, 0, z]] for C in blocks)
    assert a > 0 and b > 0 and z > 0
    assert corr(B, 0, 2)[0][1] == -b  # sorting the wrap edge reverses its sign
    # Each polar is the plane block divided by sqrt(det), plus unit z.
    # Multiply the three plane numerators as complex numbers. T = 1 + 2r/sqrt(d).
    numerator, d = (1, 0), 1
    for C in blocks:
        numerator = mul(numerator, tuple(C[0][:2]))
        d *= C[0][0]*C[1][1] - C[0][1]*C[1][0]
    r = numerator[0]
    assert r < 0 and d > 0
    return diagonal, M, 4*r*r/d  # (1-T)^2, so larger values imply smaller T


def first_response(sign, A):
    assert sum(P[j]*A[j][j][0] for j in idx) == 0
    jet = matrix(lambda i, j: mul(A[i][j], (F(P[j], 800), 0)))
    mp = sum(P[j]*jet[j][j][0] for j in idx)/3
    assert mp == F(11, 10)
    # Local means vanish at zero. Differentiate the uncentered pair terms.
    omega = 0
    for i, j in edges:
        J = [[expect(jet, pauli((i, a), (j, b))) for b in 'XYZ'] for a in 'XYZ']
        h = F(sign, 100)
        assert J == [[0, h, 0], [-h, 0, 0], [0, 0, 0]]
        omega += (x*J[0][1]-y*J[0][0])/c
    co, si = mul(mul((x, y), (x, y)), (x, y))
    T, tp = 1+2*co, -2*si*omega
    assert T == F(-109, 125) and tp/mp == -sign*F(144, 625)
    return dict(h=h, T=T, dT=tp, dM=mp, ratio=tp/mp)


def main():
    states, masses = zip(*(state(sign) for sign in signs))
    left, ref, right = states
    assert reductions(left) == reductions(ref) == reductions(right)
    # Eight power sums determine the characteristic polynomial in dimension 8.
    assert moments(left) == moments(right)
    assert moments(left)[1] != moments(ref)[1]
    base = [first_response(sign, A) for sign, A in zip(signs, states)]
    rows = []
    for u in grid:
        diag, M, gaps = zip(*(check(sign, A, u) for sign, A in zip(signs, states)))
        assert diag[0] == diag[1] == diag[2] and M[0] == M[1] == M[2]
        l, mid, r = gaps
        assert mid == (1-base[1]['T'])**2
        assert (l < mid < r) if u > 0 else (l > mid > r) if u < 0 else l == mid == r
        rows.append(dict(u=u, M=M[0], squared_trace_gaps=gaps))
    print(json.dumps(dict(
        h_order=[item['h'] for item in base], pauli_mass=masses,
        proper_base_marginals_matched=6, nonzero_pair_spectral_moments_matched=8,
        base=base, finite_cases=len(grid)*len(states),
        key="squared_trace_gaps = (1-T)^2 in h_order. T < 1 throughout this grid.",
        grid=rows), default=str, indent=2))


if __name__ == '__main__':
    main()
