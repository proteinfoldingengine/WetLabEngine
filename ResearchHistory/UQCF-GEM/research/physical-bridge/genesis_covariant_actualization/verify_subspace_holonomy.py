#!/usr/bin/env python3
"""Frozen checks for the minimal rank-two internal holonomy construction."""
from __future__ import annotations

import json
import math
import numpy as np

from subspace_holonomy import (
    algebra_dimension,
    branch_product,
    intersection_projector,
    loop_holonomy,
    polar_split,
    projector,
    pure_state_trace_distance,
    sequential_projection,
)

TOL = 1e-11


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    identity = np.eye(3, dtype=complex)

    n0 = e0
    n1 = (e0 + e1) / math.sqrt(2.0)
    n2 = (e0 + e1 + e2) / math.sqrt(3.0)
    p0, p1, p2 = [identity - projector(v) for v in (n0, n1, n2)]

    holonomy = loop_holonomy([p0, p1, p2])
    reverse_holonomy = holonomy.conj().T
    carrier = intersection_projector(p0, p1)
    forward = holonomy @ carrier @ holonomy.conj().T
    reverse = reverse_holonomy @ carrier @ reverse_holonomy.conj().T

    cosine = (math.sqrt(6.0) + math.sqrt(2.0)) / 4.0
    sine = (math.sqrt(6.0) - math.sqrt(2.0)) / 4.0
    expected_holonomy = np.array(
        [[1.0, 0.0, 0.0], [0.0, cosine, -sine], [0.0, sine, cosine]],
        dtype=complex,
    )

    carrier_return = float(np.trace(carrier @ forward).real)
    forward_p2 = float(np.trace(p2 @ forward).real)
    reverse_p2 = float(np.trace(p2 @ reverse).real)
    orientation_distance = pure_state_trace_distance(forward, reverse)
    carrier_distance = pure_state_trace_distance(carrier, forward)
    restricted = p0 @ holonomy @ p0
    scalar_part = np.trace(restricted) * p0 / 2.0

    branch_amplitude = branch_product([p0, p1, p2, p0])
    branch_unitary, branch_positive = polar_split(branch_amplitude, p0)
    expected_branch_unitary = np.array(
        [[1.0, 0.0, 0.0],
         [0.0, 7.0 / math.sqrt(53.0), -2.0 / math.sqrt(53.0)],
         [0.0, 2.0 / math.sqrt(53.0), 7.0 / math.sqrt(53.0)]],
        dtype=complex,
    )
    forward_branch_probability, forward_branch = sequential_projection(carrier, [p1, p2, p0])
    reverse_branch_probability, reverse_branch = sequential_projection(carrier, [p2, p1, p0])
    branch_orientation_distance = pure_state_trace_distance(forward_branch, reverse_branch)
    branch_forward_readout = float(np.trace(p2 @ forward_branch).real)
    branch_reverse_readout = float(np.trace(p2 @ reverse_branch).real)

    checks = {
        "holonomy_exact": float(np.linalg.norm(holonomy - expected_holonomy)),
        "carrier_rank": abs(float(np.trace(carrier).real) - 1.0),
        "carrier_return": abs(carrier_return - (2.0 + math.sqrt(3.0)) / 4.0),
        "carrier_distance": abs(carrier_distance - sine),
        "forward_p2": abs(forward_p2 - 5.0 / 6.0),
        "reverse_p2": abs(reverse_p2 - 1.0 / 2.0),
        "orientation_distance": abs(orientation_distance - 1.0 / 2.0),
        "algebra_dimension": abs(algebra_dimension([p0, p1, p2]) - 9),
        "branch_polar_unitary": float(np.linalg.norm(branch_unitary - expected_branch_unitary)),
        "branch_polar_reconstruction": float(np.linalg.norm(branch_amplitude - branch_unitary @ branch_positive)),
        "forward_branch_probability": abs(forward_branch_probability - 5.0 / 9.0),
        "reverse_branch_probability": abs(reverse_branch_probability - 4.0 / 9.0),
        "branch_orientation_distance": abs(branch_orientation_distance - 1.0 / math.sqrt(5.0)),
        "branch_forward_readout": abs(branch_forward_readout - 14.0 / 15.0),
        "branch_reverse_readout": abs(branch_reverse_readout - 2.0 / 3.0),
    }
    for name, error in checks.items():
        assert error < TOL, (name, error)
    noncentral_norm = float(np.linalg.norm(restricted - scalar_part))
    assert noncentral_norm > 0.1

    result = {
        "ambient_dimension": 3,
        "record_rank": 2,
        "generated_algebra_dimension": algebra_dimension([p0, p1, p2]),
        "holonomy_angle_radians": round_float(math.pi / 12.0),
        "holonomy_exact_error": round_float(checks["holonomy_exact"]),
        "restricted_noncentral_norm": round_float(noncentral_norm),
        "derived_carrier_return_probability": round_float(carrier_return),
        "derived_carrier_trace_distance": round_float(carrier_distance),
        "forward_record_readout": round_float(forward_p2),
        "reverse_record_readout": round_float(reverse_p2),
        "orientation_readout_gap": round_float(forward_p2 - reverse_p2),
        "forward_reverse_state_distance": round_float(orientation_distance),
        "branch_polar_angle_radians": round_float(math.atan2(2.0, 7.0)),
        "branch_polar_unitary_error": round_float(checks["branch_polar_unitary"]),
        "branch_polar_reconstruction_error": round_float(checks["branch_polar_reconstruction"]),
        "forward_branch_probability": round_float(forward_branch_probability),
        "reverse_branch_probability": round_float(reverse_branch_probability),
        "branch_forward_reverse_state_distance": round_float(branch_orientation_distance),
        "branch_forward_record_readout": round_float(branch_forward_readout),
        "branch_reverse_record_readout": round_float(branch_reverse_readout),
        "branch_record_readout_gap": round_float(branch_forward_readout - branch_reverse_readout),
        "status": "PASS",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
