#!/usr/bin/env python3
"""Frozen finite checks for the factorization-free history-algebra completion."""
from __future__ import annotations

import json
import math

import numpy as np

from history_algebra import (
    algebra_dimension_lower_bound,
    branch_amplitude,
    branch_probability,
    branch_state,
    canonical_history_dimensions,
    conditioned_trace_distance,
    history_distribution,
    history_tree_counts,
    parent_probability_from_children,
    tetrahedral_projectors,
    tetrahedral_weight,
    transition_matrix,
)


def rounded(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    projectors = tetrahedral_projectors()
    weight = tetrahedral_weight()
    identity = np.eye(3, dtype=complex)
    rho0 = identity / 3.0

    normalization_error = float(np.linalg.norm(sum(weight * p for p in projectors) - identity))
    transition = transition_matrix(projectors, weight)
    depth_three = history_distribution(rho0, projectors, 3, weight)
    total_probability_error = abs(sum(depth_three.values()) - 1.0)
    prefix = (0, 1)
    parent = branch_probability(rho0, projectors, prefix, weight)
    child_sum = parent_probability_from_children(depth_three, prefix)

    forward = (0, 1, 2)
    reverse = (0, 2, 1)
    forward_probability = branch_probability(rho0, projectors, forward, weight)
    reverse_probability = branch_probability(rho0, projectors, reverse, weight)
    state_distance = conditioned_trace_distance(
        branch_state(rho0, projectors, forward, weight),
        branch_state(rho0, projectors, reverse, weight),
    )
    amplitude_gap = float(
        np.linalg.norm(
            branch_amplitude(projectors, forward, weight)
            - branch_amplitude(projectors, reverse, weight)
        )
    )

    dimensions = canonical_history_dimensions(3, 4, 3)
    tree = history_tree_counts(4, 3)

    checks = {
        "normalization": normalization_error,
        "transition_rows": float(np.linalg.norm(transition.sum(axis=1) - np.ones(4))),
        "depth_three_total": total_probability_error,
        "prefix_consistency": abs(parent - child_sum),
        "forward_probability": abs(forward_probability - 17.0 / 2304.0),
        "reverse_probability": abs(reverse_probability - 17.0 / 2304.0),
        "state_distance": abs(state_distance - math.sqrt(422.0) / 51.0),
        "amplitude_gap": abs(amplitude_gap - math.sqrt(5.0) / 24.0),
        "algebra_bound": abs(algebra_dimension_lower_bound(3, 64) - 576),
    }
    for name, error in checks.items():
        assert error < 1e-11, (name, error)

    result = {
        "status": "PASS",
        "system_dimension": 3,
        "outcomes": 4,
        "instrument_weight": rounded(weight),
        "normalization_error": rounded(normalization_error),
        "transition_diagonal": rounded(transition[0, 0]),
        "transition_off_diagonal": rounded(transition[0, 1]),
        "depth_three_total_probability_error": rounded(total_probability_error),
        "prefix_01_probability": rounded(parent),
        "prefix_01_child_sum_error": rounded(abs(parent - child_sum)),
        "history_012_probability": rounded(forward_probability),
        "history_021_probability": rounded(reverse_probability),
        "history_order_state_distance": rounded(state_distance),
        "history_order_amplitude_gap": rounded(amplitude_gap),
        "depth_three_histories": dimensions["histories"],
        "depth_three_center_dimension": dimensions["center_dimension"],
        "depth_three_minimum_hilbert_dimension": dimensions["hilbert_dimension"],
        "depth_three_minimum_algebra_dimension": dimensions["algebra_dimension"],
        "depth_three_tree_nodes": tree["nodes"],
        "depth_three_tree_edges": tree["edges"],
        "first_step_minimum_recursive_hilbert_dimension": 3 * 4,
        "fixed_qutrit_factor_center_dimension": 1,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
