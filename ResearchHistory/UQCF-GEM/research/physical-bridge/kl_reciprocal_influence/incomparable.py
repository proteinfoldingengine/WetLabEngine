"""Exact arithmetic for three extensions of the same two-leaf isometry.

Use Python 3.10+ with NumPy. Each real matrix is stored as (A+B sqrt(2))/4.
The test uses integer matrix products only. All integers are small.
"""
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

charts = ["".join(pair) for pair in product("123", repeat=2)]
basis = list(product(charts, "0xy"))
identity = np.eye(len(basis), dtype=np.int64)
def ket(s, tag):
    return identity[:, basis.index((s, tag))]

def columns(f):
    return np.column_stack([f(s, e) for s, e in basis])

def holder(s):
    return s.translate(str.maketrans("12", "21"))

def leaf(e):
    return {"0":"0", "x":"y", "y":"x"}[e]

H = columns(lambda s, e: ket(holder(s), e))
F = columns(lambda s, e: ket(s[::-1], leaf(e)))
blank = [i for i, (_, e) in enumerate(basis) if e == "0"]
singles = ["31", "13", "32", "23"]
split = ["12", "21"]
# Twice the nine prescribed output columns, in chart order.
def first(s):
    if s == "33":
        return sum(ket(t, e) for t in split for e in "xy")
    if s in singles:
        return 2 * ket(s.replace("3", s.replace("3", "")), "xy"[s.index("3")])
    return 2 * ket(s, "0")

M2 = np.column_stack([first(s) for s in charts])
diff2 = 2 * identity[:, blank] - M2
stock = 4 * identity - diff2 @ diff2.T
zero = np.zeros_like(identity)
L = columns(lambda s, e: ket(s[::-1] if s in singles and e == "0" else s, e))

# A different extension forbids AA -> 31 on all three inputs.
def no_return(s, e):
    z = np.zeros(len(basis), dtype=np.int64)
    if e == "0":
        return 2 * first(s), z
    if s in singles:
        return 4 * ket(s, e), z
    if s in split:
        target = "3"+s[1] if e == "x" else s[0]+"3"
        return 4 * ket(target, "0"), z
    sign = 1 if e == "x" else -1
    if s in ("11", "22"):
        h = 1 if s == "11" else -1
        return 2 * h * sign * (ket("12", e) - ket("21", e)), 2 * ket("33", e)
    assert s == "33"
    w2 = sum(ket(t, "x") - ket(t, "y") for t in split)
    return z, 2 * ket("33", "0") + sign * w2

extreme = tuple(np.column_stack(part) for part in zip(*(no_return(*c) for c in basis)))
def comparable(s, t):
    def below(u, v):
        return all(a == b or b == "3" for a, b in zip(u, v))
    return below(s, t) or below(t, s)

def audit(name, A, B, expected):
    assert np.array_equal(A.T @ A + 2 * B.T @ B, 16 * identity)
    assert not (A.T @ B + B.T @ A).any()
    assert np.array_equal(A[:, blank], 2 * M2) and not B[:, blank].any()
    for g in (F, H):
        for m in (A, B):
            assert np.array_equal(g @ m, m @ g)
    # These three examples have no irrational cross terms in the weights.
    assert not (A * B).any()
    W16 = A*A + 2*B*B
    def weight(s, t):
        return sum(W16[i, j] for i, (u, _) in enumerate(basis) if u == t
                   for j, (v, _) in enumerate(basis) if v == s)
    bad = {(s, t):weight(s, t) for s in charts for t in charts
           if not comparable(s, t) and weight(s, t)}
    cost = sum(bad.values())
    back = weight("11", "31")
    exact = W16[basis.index(("31", "0")), basis.index(("11", "x"))]
    assert (cost, back, exact) == expected
    assert weight("31", "11") == 16
    assert back == weight("11", "13") == weight("22", "32") == weight("22", "23")
    assert cost >= 8 and (back or cost >= 32)
    print(f"{name}: C={cost/16:g}, 31->AA=1, AA->31={back/16:g}, AA,x->31,0={exact/16:g}")
    print("  " + ", ".join(f"{s}->{t} {w/16:g}" for (s,t), w in bad.items()))

audit("reflection", stock, zero, (8, 16, 16))
audit("leaf swap", L @ stock, zero, (8, 16, 0))
audit("no chart return", *extreme, (32, 0, 0))
cycle = [("31", "0"), ("11", "x"), ("13", "0"), ("11", "y")]
for a, b in zip(cycle, cycle[1:] + cycle[:1]):
    assert np.array_equal(L @ stock @ ket(*a), 4 * ket(*b))
print("PASS. Exact unitarity, both symmetries, nine blank columns and the four-cycle.")
