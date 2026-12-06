"""Check whether the archived rung-one metric supplies V1712's orientation."""
import ast
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

import numpy as np

archive = Path(sys.argv[1])
path = archive / "rung1_real.py"
assert subprocess.check_output(["git", "hash-object", str(path)], text=True).strip() == "ff32b2384321e210563c98ee131bbddcf3fff489"
defs = [x for x in ast.parse(path.read_text()).body
        if isinstance(x, ast.FunctionDef) and x.name in ("roll", "native_jacobian", "metric")]
assert {x.name for x in defs} == {"roll", "native_jacobian", "metric"}
scope = {"np": np}
exec(compile(ast.Module(body=defs, type_ignores=[]), str(path), "exec"), scope)

n, g = 3, F(17, 100)
def exact(q):
    return [[F(i == j) + g/2 * (
        F((i-1)%n == j)*q[i] + F((j-1)%n == i)*q[j]
        - F(i == j)*(q[(i-1)%n]+q[(j-1)%n]))
        for j in range(n)] for i in range(n)]

def comparison(q, s):
    expected, observed = exact(q), exact([q[i] for i in s])
    carried = [[expected[s[i]][s[j]] for j in range(n)] for i in range(n)]
    for x in (q, [q[i] for i in s]):
        a = np.array(x,dtype=float)
        np.testing.assert_allclose(scope["metric"](a),np.array(exact(x),dtype=float),
                                   rtol=0,atol=5e-16)
    return sum((observed[i][j]-carried[i][j])**2 for i in range(n) for j in range(n))

q = [F(1), F(1), F(-1,2)]
reflection = (1,0,2)
loss = comparison(q,reflection)
assert loss == F(27,4)*g*g
results = {"reflection_squared_frobenius":str(loss), "equivariant_permutations":[]}
for s in itertools.permutations(range(n)):
    rotated = all(s[(i-1)%n] == (s[i]-1)%n for i in range(n))
    assert (comparison([F(1),F(2),F(3)],s)==0) == rotated
    if rotated:
        results["equivariant_permutations"].append(s)
print(json.dumps(results,sort_keys=True))
