"""Test which output factors a single downstream contact must access."""
import contextlib
import io
import json
import sys
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root / "writer_failure_control"))
with contextlib.redirect_stdout(io.StringIO()):
    import replay as previous

m, run = previous.m, previous.run
writer, target = previous.writer, previous.target
errors = []
def check(actual, expected):
    err = float(np.linalg.norm(np.asarray(actual)-expected))
    assert err < 1e-10, err
    errors.append(err)

def record(state):
    return np.trace(state.reshape(5,9,5,9), axis1=1, axis2=3)

rows = {}
for name, initial in run.conditions.items():
    arrived = m.act(run.unitary,initial)
    idle, active = m.act(writer,arrived), m.act(target,arrived)
    diff = record(active)-record(idle)
    check(np.diag(diff),0)
    rows[name] = float(np.linalg.norm(diff,ord="nuc")/2)
    if name == "quiet_x":
        pair = m.act(run.legs[0],arrived)
        ptr = m.pointer(pair)
        check(idle,np.kron(np.diag([1,0,0,0,0]),np.kron(ptr,m.proj(m.z))))
        routed = m.act(run.unitary,pair)
        weights = np.diag(ptr).real
        check(weights,[0,36/41,5/41])
        passes = [float(np.trace(np.kron(m.proj(e),m.p0) @ routed).real) for e in m.eye]
        check(passes,[0,24/41,0])
        check(weights[2]*2/3,10/123)
assert max(rows.values()) > .01
print(json.dumps(dict(checks=len(errors),maximum_residual=max(errors),
    record_trace_distances=rows, no_old_pointer_TV_lower_bound=10/123,
    no_carrier_pass_gap=24/41),indent=2))
