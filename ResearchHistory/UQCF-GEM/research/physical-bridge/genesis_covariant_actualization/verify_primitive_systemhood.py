#!/usr/bin/env python3
from __future__ import annotations

import json
import math
import numpy as np

from primitive_systemhood import (
    active_basis,
    active_projector,
    algebra_dimension,
    branch_product,
    direct_rotation,
    intersection_projector,
    lueders_branch,
    loop_holonomy,
    polar_split,
    projector,
    sequential_unnormalized,
)

TOL = 1e-11


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    ambient = 5
    e = np.eye(ambient, dtype=complex)
    normals = [
        e[0],
        (e[0] + e[1]) / math.sqrt(2.0),
        (e[0] + e[1] + e[2]) / math.sqrt(3.0),
    ]
    identity = np.eye(ambient, dtype=complex)
    records = [identity - projector(n) for n in normals]
    active = active_projector(normals)
    basis = active_basis(normals)
    spectator = identity - active
    restricted = [basis.conj().T @ p @ basis for p in records]

    # Primitive face descent: a non-hyperplane filter factors through an intermediate face.
    p = np.diag([1, 1, 0, 0, 0]).astype(complex)
    q = np.diag([1, 1, 1, 0, 0]).astype(complex)
    rho = np.diag([0.30, 0.25, 0.20, 0.15, 0.10]).astype(complex)
    factorization_error = np.linalg.norm(
        lueders_branch(rho, p) - lueders_branch(lueders_branch(rho, q), p)
    )

    p0, p1, p2 = restricted
    two_amplitude = p0 @ p1 @ p0
    two_unitary, _ = polar_split(two_amplitude, p0)
    two_rotation_defect = np.linalg.norm(two_unitary - np.eye(3))
    two_direct_defect = np.linalg.norm(
        direct_rotation(p1, p0) @ direct_rotation(p0, p1) - np.eye(3)
    )

    active_h = loop_holonomy(restricted)
    full_h = loop_holonomy(records)
    lifted = basis @ active_h @ basis.conj().T + spectator
    spectator_split_error = np.linalg.norm(full_h - lifted)

    carrier = intersection_projector(p0, p1)
    moved = active_h @ carrier @ active_h.conj().T
    return_probability = float(np.trace(carrier @ moved).real)
    state_distance = math.sqrt(max(0.0, 1.0 - return_probability))

    history = [p1, p2, p0]
    sequential = sequential_unnormalized(carrier, history)
    amplitude = branch_product(history)
    composition_error = np.linalg.norm(sequential - amplitude @ carrier @ amplitude.conj().T)

    # Extract the nontrivial active holonomy angle from the retained plane.
    p0_values, p0_vectors = np.linalg.eigh(p0)
    retained_basis = p0_vectors[:, p0_values > 0.5]
    block = retained_basis.conj().T @ active_h @ retained_basis
    angle = abs(math.atan2(float(block[1, 0].real), float(block[0, 0].real)))

    checks = {
        "face_factorization_error": factorization_error,
        "two_event_polar_defect": two_rotation_defect,
        "two_event_direct_loop_defect": two_direct_defect,
        "spectator_split_error": spectator_split_error,
        "lueders_word_composition_error": composition_error,
    }
    for name, value in checks.items():
        assert value < TOL, (name, value)
    assert np.linalg.matrix_rank(active, TOL) == 3
    assert algebra_dimension(restricted) == 9
    assert abs(angle - math.pi / 12.0) < TOL

    result = {
        "active_algebra_dimension": algebra_dimension(restricted),
        "active_dimension": int(np.linalg.matrix_rank(active, TOL)),
        "active_retained_rank": int(round(np.trace(p0).real)),
        "ambient_dimension": ambient,
        "first_orientation_word_length": 3,
        "hyperplane_retained_rank": ambient - 1,
        "lueders_word_composition_error": round_float(composition_error),
        "primitive_face_factorization_error": round_float(factorization_error),
        "qutrit_holonomy_angle": round_float(angle),
        "qutrit_holonomy_angle_over_pi": round_float(angle / math.pi),
        "qutrit_carrier_return_probability": round_float(return_probability),
        "qutrit_carrier_state_distance": round_float(state_distance),
        "spectator_dimension": ambient - int(np.linalg.matrix_rank(active, TOL)),
        "spectator_split_error": round_float(spectator_split_error),
        "status": "PASS",
        "two_event_direct_loop_defect": round_float(two_direct_defect),
        "two_event_polar_defect": round_float(two_rotation_defect),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
