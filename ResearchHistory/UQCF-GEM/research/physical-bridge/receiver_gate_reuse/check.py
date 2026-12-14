"""Compare recorded, pooled and omitted terminal splits of the native receiver."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as native

m = native.m
P = m.p0
Q = m.eye - P
H = m.p2 @ m.p1 @ P
K = m.legs
errors = []
def check(actual, expected):
    residual = float(np.linalg.norm(actual - expected))
    assert residual < 1e-10, residual
    errors.append(residual)

check(K[3], Q @ H)
check(K[4], P @ H)
for j, k in enumerate(K):
    check(k @ Q, k if j == 0 else 0)
    check(k @ P, 0 if j == 0 else k)
    # The two successive operations are identical amplitude by amplitude.
    check(k @ H, k @ K[3] if j == 0 else k @ K[4])

rec = native.record
fresh = native.writer @ native.x
used = native.rotate @ fresh
def lift(k):
    return np.kron(rec,k)

def squared(v):
    return float(np.vdot(v,v).real)

conditional = []
for i, p in [(1,.5),(3,0.),(4,1.)]:
    output = lift(K[i]) @ fresh
    weight = squared(output)
    check(weight, .25 if i==1 else .125)
    check(lift(K[i]) @ used, 0)
    prob = squared(lift(P) @ output) / weight
    check(prob,p)
    conditional.append(round(prob,12))

# A coherent terminal path and its dephased alternative are physically different.
h = lift(H) @ fresh
h /= np.linalg.norm(h)
rho = np.outer(h,h.conj())
split = m.act(lift(Q),rho) + m.act(lift(P),rho)
distance = np.linalg.norm(rho-split,ord='nuc')/2
check(distance,.5)
for k in K:
    check(m.act(lift(k),rho), m.act(lift(k),split))
old_carrier = lambda state: np.einsum("aiaj->ij",state.reshape(5,3,5,3))
readings = m.source.consumer.event_readings
before = readings(old_carrier(rho))
after = readings(old_carrier(split))
check(before, [.5,1.,1.])
check(after, [.5,.5,2/3])
print(json.dumps(dict(coherent_readings=before.tolist(), pooled_readings=after.tolist(), checks=len(errors), maximum_residual=max(errors),
    active_next_given_tags_1_3_4=conditional,
    state_distance_before_next_read=float(distance),
    fresh_terminal_path_probability=squared(lift(H) @ fresh)),indent=2))
