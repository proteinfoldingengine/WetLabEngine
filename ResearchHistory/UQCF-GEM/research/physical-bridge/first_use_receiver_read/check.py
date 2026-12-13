"""Replay on the old carrier, retaining its original five-dimensional record."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as stock

s, v = (stock.writer @ q for q in (stock.z, stock.x))
U = stock.rotate
A = U @ v
frames = [np.column_stack([s, v]), np.column_stack([s, A])]
reads = [np.kron(stock.record, k) for k in stock.m.legs]
identity = np.eye(15)
errors = []
def check(value, expected):
    residual = float(np.linalg.norm(value - expected))
    assert residual < 1e-10, residual
    errors.append(residual)

def outer(a):
    return np.outer(a, a.conj())

results = {}
for prefix, operation in [('read_first', identity), ('rotate_then_read', U)]:
    weights = []
    for age, frame in enumerate(frames):
        columns = [k @ operation @ frame for k in reads]
        effects = [c.conj().T @ c for c in columns]
        event = sum(effects[1:])
        wanted = float(age == int(prefix == 'rotate_then_read')) / 2
        check(event, np.diag([0, wanted]))
        check(effects[2], np.zeros((2,2)))
        check(sum(effects), np.eye(2))
        for c in columns[1:]:
            check(c[:,0], np.zeros(15))
        check(columns[0], frames[1] @ np.diag([1, np.sqrt(1-wanted)]))
        weights.append([float(e[1,1].real.round(12)) for e in effects])
    results[prefix] = weights
a = stock.record[1]-stock.record[3]
a /= np.linalg.norm(a)
b = stock.record[1]+stock.record[4]
b /= np.linalg.norm(b)
record_only = np.eye(5)-outer(stock.record[0])-outer(a)
for age, frame in enumerate(frames):
    check(frame.conj().T @ np.kron(record_only, np.eye(3)) @ frame,
          np.diag([0, 3/8 if age == 0 else 0]))
check(abs(np.vdot(a,b))**2, .25)
# Known logical x, joint Helstrom control.
check(np.linalg.norm(outer(v)-outer(A), ord='nuc')/2, 1/np.sqrt(2))
print(json.dumps(dict(checks=len(errors), maximum_residual=max(errors),
    outcome_probabilities_x_fresh_then_used=results), indent=2))
