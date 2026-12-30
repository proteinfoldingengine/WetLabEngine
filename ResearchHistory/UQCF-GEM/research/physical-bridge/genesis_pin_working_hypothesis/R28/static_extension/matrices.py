"""Independent exact matrix verifier of records.psv. Python 3 and SymPy."""
from itertools import product
from pathlib import Path

from sympy import I, Matrix, diag, eye, sqrt, zeros

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

Id, O = eye(2), zeros(2)
axes = {
    "X": Matrix([[0, 1], [1, 0]]),
    "Y": Matrix([[0, -I], [I, 0]]),
    "Z": diag(1, -1),
}
rays = {name + sign: (Id + s * axis) / 2
        for name, axis in axes.items() for sign, s in [("+", 1), ("-", -1)]}
assert len(rays) == 6
for P in rays.values():
    assert P.H == P and P*P == P and P.trace() == 1


def clean(A):
    return A.applyfunc(lambda x: x.expand())


def push(U, A):
    return clean(U * A * U.H)


def name_of(A):
    matches = [label for label, P in rays.items() if A == P]
    assert len(matches) == 1
    return matches[0]


def gates(P, Q):
    K = clean(P*Q - Q*P)
    assert K.H == -K
    # For K^2=-I/4, the even and odd power series give
    # exp(t K)=cos(t/2) I + 2 sin(t/2) K. Evaluate at pi/2 and pi.
    if K == O:
        U, W = Id, Id
    else:
        assert clean(K*K) == -Id/4
        U, W = clean((Id + 2*K)/sqrt(2)), 2*K
    for G in U, W:
        assert clean(G.H*G) == Id == clean(G*G.H)
    return K, U, W


# Complex unitary, not just a real coordinate permutation.
B = Matrix([[1, I], [1, -I]]) / sqrt(2)
assert clean(B.H*B) == Id
expected = {}
for i, j in product(rays, repeat=2):
    P, Q = rays[i], rays[j]
    K, U, W = gates(P, Q)
    P1, Q1 = push(U, P), push(U, Q)
    P2, Q2 = push(W, P), push(W, Q)
    moved = K != O
    assert (P1 != P) == (Q1 != Q) == moved
    assert (P2 != P) == (Q2 != Q) == moved
    assert (P*Q).trace() == (P1*Q1).trace() == (P2*Q2).trace()
    # Recompute the generator at the new pair before checking composition.
    K1, U1, W1 = gates(P1, Q1)
    assert (K1, U1, W1) == (K, U, W)
    assert clean(U1*U) == W
    assert push(U1, P1) == P2 and push(U1, Q1) == Q2
    if moved:
        # A nonidentity operator can fix both projectors. The full cycle
        # is a scalar phase and induces the identity channel.
        assert clean(W1*W) == -Id
        assert push(-Id, P) == P and push(-Id, Q) == Q
    assert push(Id, P) == P and push(Id, Q) == Q
    for change in (lambda A: A.conjugate(), lambda A: push(B, A)):
        R, S = change(P), change(Q)
        Kc, Uc, Wc = gates(R, S)
        assert (Kc, Uc, Wc) == (change(K), change(U), change(W))
        assert (push(Uc, R), push(Uc, S)) == (change(P1), change(Q1))
    expected[i, j] = (str(int(moved)), name_of(P1), name_of(Q1))

assert len(expected) == 36
assert sum(v[0] == "1" for v in expected.values()) == 24
assert expected["X+", "Y+"] == ("1", "Y-", "X+")


def validate(data):
    if not data.endswith(b"\n") or b"\r" in data:
        raise ValueError("Records require LF endings")
    seen = set()
    for line in data[:-1].decode("ascii").split("\n"):
        i, j, flag, k, l = line.split("|")
        key = i, j
        if key in seen or expected.get(key) != (flag, k, l):
            raise ValueError("Duplicate or invalid row: " + line)
        seen.add(key)
    if seen != set(expected):
        raise ValueError("Incomplete ordered pair set")


raw = Path(__file__).with_name("records.psv").read_bytes()
validate(raw)
validate(b"\n".join(reversed(raw[:-1].split(b"\n"))) + b"\n")
row = b"X+|Y+|1|Y-|X+\n"
assert raw.count(row) == 1
for bad in (
    raw.replace(row, b""),                        # missing pair
    raw + row,                                   # duplicate
    raw.replace(row, b"X+|X+|0|X+|X+\n"),         # another valid pair substituted
    raw.replace(row, b"X+|Y+|1|Y+|X+\n"),         # wrong sign
    raw.replace(row, b"X+|Y+|1|Y-\n"),            # damaged row
    raw.replace(row, b"X+|Y+|0|X+|Y+\n"),         # falsely stationary under U
    raw.replace(b"X+|X+|0|X+|X+\n", b"X+|X+|1|Y+|Y+\n"),  # false motion
):
    try:
        validate(bad)
    except ValueError:
        continue
    raise AssertionError("Bad records accepted")

# Centralizer control for a 1+2 spectrum. The swap uses zero-based indices
# 1 and 2. Compute the linear system on *all* complex 3x3 matrices.
symmetries = [diag(*signs) for signs in product((-1, 1), repeat=3)]
symmetries.append(Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]]))
units = []
for i, j in product(range(3), repeat=2):
    E = zeros(3)
    E[i, j] = 1
    units.append(E)
constraints = Matrix.vstack(*[
    Matrix.hstack(*[(S*E - E*S).reshape(9, 1) for E in units])
    for S in symmetries
])
basis = Matrix.hstack(diag(1, 0, 0).reshape(9, 1), diag(0, 1, 1).reshape(9, 1))
assert constraints.rank() == 7 and basis.rank() == 2
assert constraints * basis == zeros(constraints.rows, 2)
print("PASS 36 ordered pairs, 24 moved and 12 fixed under the specified update.")
print("PASS unitarity, composition, unitary and conjugation covariance, identity and phase.")
print("PASS complete records in either order and seven rejecting controls.")
print("PASS repeated-spectrum centralizer: rank 7, kernel diag(a,b,b).")
