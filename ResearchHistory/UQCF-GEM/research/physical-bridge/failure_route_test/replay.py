"""Resolve the receiver outcome after a failed P0 and an archived transport."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

model = run.m
native = model.source.consumer
archived = model.routes["archived"]
calibrated = run.unitary
gate = np.kron(model.eye, model.p0)
hit = run.legs[2].conj().T @ run.legs[2]
compression = native.closure_contraction()
absorption = native.qutrit_absorbing_channel_kraus(compression)
joint_absorption = [np.kron(model.eye, k) for k in absorption]
errors = []


def check(actual, expected):
    error = float(np.linalg.norm(np.asarray(actual) - expected))
    assert error < 1e-10, error
    errors.append(error)


def probability(effect, state):
    return float(np.trace(effect @ state).real)


def dual(operators, effect):
    return sum(k.conj().T @ effect @ k for k in operators)


def on_anchor(effect):
    embed = np.kron(model.eye, model.z[:, None])
    return embed.conj().T @ effect @ embed


def pull(unitary, effect):
    return unitary.conj().T @ effect @ unitary


check(pull(archived, gate), pull(calibrated, gate))
check(on_anchor(pull(archived, gate)), np.diag([1/2, 2/3, 0]))
check(on_anchor(pull(archived, hit)), np.diag([0, 1/9, 0]))
check(on_anchor(pull(calibrated, hit)), np.zeros((3, 3)))
check(dual(joint_absorption, hit), (4/9) * hit)
check(dual(joint_absorption, np.eye(9)), np.eye(9))
check(sorted(np.linalg.eigvals(compression).real), [1/2, 2/3])

# The two transmitted rays in the P0 plane span it. No common carrier unitary
# that preserves P0 can move both into the one-dimensional hit-free pass ray.
passed_columns = []
for label in model.eye[:2]:
    output = archived @ np.kron(label, model.z)
    carrier = np.kron(label.conj()[None, :], model.eye) @ output
    passed_columns.append(model.p0 @ carrier)
check(np.linalg.matrix_rank(np.column_stack(passed_columns), tol=1e-10), 2)

rows = {}
controls = {"quiet_x": (0, 24/41, 4/41),
            "quiet_in_plane": (3, 5/21, 5/126),
            "quiet_perp": (3, 1/2, 0)}
for name, (tag, pass_probability, archived_hit) in controls.items():
    contact = model.act(calibrated, run.conditions[name])
    returned = model.act(run.legs[tag], contact)
    weight = float(np.trace(returned).real)
    assert weight > 1e-10
    returned /= weight
    check(gate @ returned, 0)
    routed = model.act(archived, returned)
    calibrated_output = model.act(calibrated, returned)
    check(probability(gate, routed), pass_probability)
    check(probability(gate, calibrated_output), pass_probability)
    check(probability(hit, routed), archived_hit)
    check(probability(hit, calibrated_output), 0)
    hits = []
    for depth in range(7):
        hits.append(probability(hit, routed))
        check(hits[-1], (4/9)**depth * archived_hit)
        routed = native.apply_channel(joint_absorption, routed)
    rows[name] = dict(tag=tag, tag_weight=weight, next_gate=pass_probability,
                      calibrated_hit=probability(hit, calibrated_output),
                      archived_hit_by_absorptions=hits)

print(json.dumps(dict(reached=rows, checks=len(errors),
                      maximum_residual=max(errors)), indent=2))
