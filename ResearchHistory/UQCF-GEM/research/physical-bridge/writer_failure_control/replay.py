"""Recover the control and alignment subspaces from a stopped receiver writer."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "rank_access_frontier"))
sys.path.insert(0, str(root / "repeated_quiet_receiver"))
from subspace_holonomy import direct_rotation
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run
from record_dilation import isometry_from_kraus

m = run.m
errors = []


def check(actual, expected):
    residual = float(np.linalg.norm(actual - expected))
    assert residual < 1e-10, residual
    errors.append(residual)


def span(matrix):
    basis, singular, _ = np.linalg.svd(matrix, full_matrices=False)
    frame = basis[:, singular > 1e-10]
    return frame @ frame.conj().T


def derive(legs, gate, archived):
    passed = np.array([gate @ k for k in legs])
    coefficients = passed.reshape(len(legs), -1)
    record = np.eye(len(legs)) - span(coefficients)
    active = [k @ gate for k in passed]
    commutators = np.vstack([a @ b - b @ a for a in active for b in active])
    line = gate - span(commutators.conj().T)
    for a in active:
        check((gate-line) @ a @ line, 0)
    joint_gate = np.kron(m.eye, gate)
    source = span(joint_gate @ archived @ (np.eye(9) - joint_gate))
    destination = span(np.kron(m.eye, line) @ source)
    return record, line, direct_rotation(source, destination) @ archived


record, line, route = derive(m.legs, m.p0, m.routes["archived"])
check(record, np.diag([1,0,0,1,0]))
check(line, m.proj(m.x))
check(route @ np.kron(m.eye, m.eye - m.p0), run.unitary @ np.kron(m.eye, m.eye - m.p0))
writer = isometry_from_kraus(run.legs)
contact = np.kron(record, route) + np.kron(np.eye(5)-record, np.eye(9))
target = np.vstack([run.unitary @ k if tag in (0,3) else k for tag,k in enumerate(run.legs)])
check(contact.conj().T @ contact, np.eye(45))
check(contact @ writer, target)
rng = np.random.default_rng(284)
for trial in range(12):
    def random_basis(size):
        return np.linalg.qr(rng.normal(size=(size,size)) + 1j*rng.normal(size=(size,size)))[0]
    basis = random_basis(5)
    carrier = random_basis(3)
    lifted = np.kron(m.eye, carrier)
    rotated = [sum(row[i] * carrier @ k @ carrier.conj().T for i,k in enumerate(m.legs))
               for row in basis]
    rec, ray, action = derive(rotated, carrier @ m.p0 @ carrier.conj().T,
                              lifted @ m.routes["archived"] @ lifted.conj().T)
    check(rec, basis @ record @ basis.conj().T)
    check(ray, carrier @ line @ carrier.conj().T)
    w = isometry_from_kraus([np.kron(m.eye,k) for k in rotated])
    c = np.kron(rec,action) + np.kron(np.eye(5)-rec,np.eye(9))
    check(c @ w, np.kron(basis,lifted) @ target @ lifted.conj().T)

# A fixed writer and perfectly informative record are compatible with either
# follow-on contact. Compare the two choices on an original certainty branch.
arrived = m.act(run.unitary,run.conditions["quiet_x"])
before = m.act(run.legs[0],arrived)
check(np.trace(before), 1)
gate = np.kron(m.eye,m.p0)
idle_pass = float(np.trace(gate @ before).real)
active_pass = float(np.trace(gate @ m.act(route,before)).real)
check(idle_pass, 0)
check(active_pass, 24/41)
code = writer @ writer.conj().T
joint_result = m.act(target, arrived)
outside = float(np.trace((np.eye(45)-code) @ joint_result).real)
check(outside, 24/41)
check(np.trace(writer.conj().T @ joint_result @ writer), 17/41)
print(json.dumps(dict(checks=len(errors), maximum_residual=max(errors),
    record_rank=int(round(np.trace(record).real)), invariant_line_rank=int(round(np.trace(line).real)),
    outside_writer_range=outside, unchanged_writer_next_pass=idle_pass, controlled_contact_next_pass=active_pass), indent=2))
