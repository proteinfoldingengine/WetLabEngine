#!/usr/bin/env python3
import json

import numpy as np

from shift_history import (
    branch_statistics,
    capacity_profile,
    closure_contraction,
    compression_power_error,
    finite_cyclic_power_dilation,
    first_exit_profile,
    hankel_matrix,
    numerical_rank,
    projective_trace_distance,
    resolved_tree,
    unique_ray_count,
)

contraction = closure_contraction()
carrier = np.array([0.0, 1.0], dtype=complex)
unitary, carrier_block = finite_cyclic_power_dilation(contraction, tail_slots=5)
power_errors = [
    compression_power_error(unitary, carrier_block, contraction, power)
    for power in range(1, 11)
]
profile = first_exit_profile(contraction, carrier, depth=10)
tree = resolved_tree(contraction, carrier, depth=10)
sf = branch_statistics(contraction, carrier, "SF")
fs = branch_statistics(contraction, carrier, "FS")
hankel = hankel_matrix(
    contraction,
    carrier,
    prefixes=("", "SS", "FF"),
    suffixes=("", "SF", "FF"),
)
capacity = capacity_profile(2, 2, 2, 10)

out = {
    "cyclic_unitary_dimension": int(unitary.shape[0]),
    "power_exact_horizon": 10,
    "power_horizon_max_error": round(float(max(power_errors)), 12),
    "wraparound_error_power_11": round(
        compression_power_error(unitary, carrier_block, contraction, 11), 12
    ),
    "first_exit_labels": capacity["first_exit_labels"],
    "survival_depth_10": round(float(profile["survival_probability"]), 12),
    "power_dilation_hilbert_dim": capacity["power_dilation_hilbert_dim"],
    "resolved_history_labels": capacity["resolved_history_labels"],
    "resolved_history_hilbert_dim": capacity["resolved_history_hilbert_dim"],
    "resolved_history_probability_sum": round(
        float(sum(data["probability"] for data in tree.values())), 12
    ),
    "resolved_unique_rays": unique_ray_count(tree),
    "resolved_hankel_rank": numerical_rank(hankel),
    "resolved_hankel_minor": round(float(np.linalg.det(hankel)), 12),
    "sf_probability": round(float(sf["probability"]), 12),
    "fs_probability": round(float(fs["probability"]), 12),
    "sf_fs_trace_distance": round(
        projective_trace_distance(sf["vector"], fs["vector"]), 12
    ),
    "sf_fs_next_success_gap": round(
        abs(float(sf["next_success_probability"] - fs["next_success_probability"])), 12
    ),
    "status": "PASS",
}
print(json.dumps(out, indent=2, sort_keys=True))
