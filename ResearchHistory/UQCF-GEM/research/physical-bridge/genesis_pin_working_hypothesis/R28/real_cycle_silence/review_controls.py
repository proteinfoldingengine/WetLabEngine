"""Recompute two independent-review boundary controls using exact arithmetic."""
import sympy as s
from pathlib import Path
from runpy import run_path

star = run_path(str(Path(__file__).resolve().parents[1] / 'star_192' / 'verify.py'))
D, edits, states = (star[name] for name in ('D', 'edits', 'states'))

# Nonspanning pure family with shared nonmaximal marginals and nonreal triangle.
a, b = s.sqrt(3)/2, s.Rational(1, 2)
vectors = [s.Matrix([a, 0, 0, k*b]) for k in (1, s.I, -1)]
local = s.diag(s.Rational(3,4), s.Rational(1,4))
for v in vectors:
    matrix = s.Matrix(2, 2, list(v))
    if matrix*matrix.H != local or matrix.T*matrix.conjugate() != local:
        raise ValueError("unexpected local reduction")
rank = s.Matrix.hstack(*vectors).rank()
triangle = s.expand(s.prod((vectors[i].H*vectors[(i+1)%3])[0] for i in range(3)))
if (rank, triangle) != (2, s.Rational(1,4)+3*s.I/16):
    raise ValueError("unexpected nonspanning control")
print("cycle rank", rank, "marginal", list(local.diagonal()), "triangle", triangle)

# Compare all admitted directed edges under exchange extended by identity.
cross = inner = outer = keep = 0
for x in states:
    for y in edits(x):
        if D.get(y, y) in set(edits(D.get(x, x))):
            keep += 1
        elif x in D and y in D:
            inner += 1
        elif x not in D and y not in D:
            outer += 1
        else:
            cross += 1
if (keep, cross, inner, outer) != (18624, 2304, 0, 0):
    raise ValueError("unexpected edge control")
print("STAR-192 directed edges kept", keep, "crossing broken", cross,
      "internal broken", inner, "external broken", outer)
