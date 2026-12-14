"""Rebuild the correction on a P0 failure using only subspaces and stock transport."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "repeated_quiet_receiver"))
sys.path.insert(0, str(root / "rank_access_frontier"))
from subspace_holonomy import direct_rotation

with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

model = run.m
V = model.routes["archived"]
U = run.unitary
gate = np.kron(model.eye, model.p0)
failure = np.eye(9) - gate
first_loss = run.legs[1]
hit = run.legs[2].conj().T @ run.legs[2]
errors = []


def check(actual, expected):
    error = float(np.linalg.norm(actual - expected))
    assert error < 1e-10, error
    errors.append(error)


def span(matrix):
    basis, singular, _ = np.linalg.svd(matrix, full_matrices=False)
    frame = basis[:, singular > 1e-10]
    return frame @ frame.conj().T


def correction(outgoing, target):
    source = span(outgoing)
    destination = span(target @ source)
    return direct_rotation(source, destination)


# Range of K1* K1 is the part tested by the first loss after entering P0.
target = span(first_loss.conj().T @ first_loss)
outgoing = gate @ V @ failure
source = span(outgoing)
destination = span(target @ source)
rotate = correction(outgoing, target)
check(np.trace(source), 2)
check(np.trace(destination), 2)
check(np.linalg.norm(source - destination, ord=2), 1 / np.sqrt(2))
check(rotate @ source @ rotate.conj().T, destination)
check(rotate @ gate, gate @ rotate)
check(rotate @ V @ failure, U @ failure)
check(hit @ rotate @ V @ failure, 0)
for tag in (0, 3):
    check(rotate @ V @ run.legs[tag], U @ run.legs[tag])

# Covariance under a generic joint change of coordinates, mixing both factors.
rng = np.random.default_rng(284)
change, _ = np.linalg.qr(rng.normal(size=(9,9)) + 1j*rng.normal(size=(9,9)))
adjoint = change.conj().T
check(correction(change @ outgoing @ adjoint, change @ target @ adjoint),
      change @ rotate @ adjoint)

target_controls = {}
for tag in (1, 2, 3, 4):
    leg = run.legs[tag]
    alternative_target = span(leg.conj().T @ leg)
    try:
        candidate = correction(outgoing, alternative_target)
    except ValueError as error:
        target_controls[tag] = dict(rejected=str(error))
        continue
    restricted = candidate @ V @ failure
    worst_hit = np.linalg.norm(restricted.conj().T @ hit @ restricted, ord=2)
    target_controls[tag] = dict(worst_hit=float(worst_hit))
assert target_controls[1]["worst_hit"] < 1e-12
assert "rejected" in target_controls[2]
assert target_controls[4]["worst_hit"] > .01

rows = {}
for name, initial in run.conditions.items():
    contact = model.act(U, initial)
    for tag in (0,3):
        branch = model.act(run.legs[tag], contact)
        weight = np.trace(branch).real
        if weight < 1e-10:
            continue
        branch /= weight
        sample_rotation = correction(gate @ V @ span(branch), target)
        calibrated = model.act(U, branch)
        actual = model.act(sample_rotation @ V, branch)
        rows[f"{name}_{tag}"] = dict(weight=float(weight),
            occupied_rank=int(np.linalg.matrix_rank(branch, tol=1e-10)),
            state_distance=float(np.linalg.norm(actual - calibrated, ord="nuc")/2))
        check(model.act(rotate @ V, branch), calibrated)
        check(np.trace(gate @ actual), np.trace(gate @ calibrated))
        check(np.trace(hit @ actual), np.trace(hit @ calibrated))
        if name == "opening_focus" and tag == 0:
            for key, state in (("state_specific",actual), ("calibrated",calibrated)):
                pointer = model.pointer(state)
                rows[f"{name}_{tag}"][key + "_pointer_P0"] = float(np.trace(model.p0 @ pointer).real)
            assert rows["opening_focus_0"]["state_distance"] > .06

# A pure coherent pointer with weight on both moving sectors exposes the cost
# of replacing the whole instrument failure domain by a single state's support.
pointer = (model.z + model.x) / np.sqrt(2)
probe = np.kron(pointer, model.z)
specific = correction(gate @ V @ probe[:,None], target)
output = specific @ V @ probe
goal = U @ probe
distance = np.sqrt(max(0., 1-abs(np.vdot(output,goal))**2))
check(np.vdot(output, gate @ output), np.vdot(goal, gate @ goal))
check(np.vdot(output, hit @ output), 0)
assert distance > .01
print(json.dumps(dict(checks=len(errors), maximum_residual=max(errors),
    target_controls=target_controls, reached_state_specific=rows, coherent_probe_state_distance=float(distance)),
    indent=2))
