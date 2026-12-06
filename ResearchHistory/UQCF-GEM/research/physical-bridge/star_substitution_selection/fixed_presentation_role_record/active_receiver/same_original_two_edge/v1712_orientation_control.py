"""Exact mirrored presentation of the stock V1712 signed control."""
from fractions import Fraction
from runpy import run_path
from pathlib import Path

m = run_path(str(Path(__file__).with_name("v1712_exact_controls.py")))
X, g, rg, old = (m[k] for k in ("X", "g", "rg", "old"))
a, b, z = X(1, 1, Fraction(-1, 2)), X(0, -1, 1), X(0, 0, 0)
transpose_equal = [1, 0, 2]

def contrasts(source):
    with_source = rg([a, z, a, source], g, old["native_T"])
    reference = rg([a, z, a, z], g, old["native_T"])
    return ((with_source[1] - reference[1]) / g**2,
            (rg(with_source, g, old["native_T"])[0]
             - rg(reference, g, old["native_T"])[0]) / g**4)

first, top = contrasts(b)
rev = tuple(x[transpose_equal] for x in contrasts(b[transpose_equal]))
assert (a[transpose_equal] == a).all()
assert (first == a).all() and (top == z).all()
assert (rev[0] == X(-1, Fraction(1, 2), -1)).all()
assert (rev[1] == X(Fraction(3, 2), Fraction(-3, 4), Fraction(3, 2))).all()
print("Stock orientation:", first.tolist(), top.tolist())
print("Conjugated orientation:", rev[0].tolist(), rev[1].tolist())
