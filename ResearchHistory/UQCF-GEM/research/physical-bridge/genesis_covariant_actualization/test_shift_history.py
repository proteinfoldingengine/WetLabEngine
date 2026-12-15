import math
import itertools

import numpy as np

from shift_history import (
    closure_contraction,
    defect_operator,
    finite_cyclic_power_dilation,
    compression_power_error,
    first_exit_profile,
    dilation_profile_at_horizon,
    resolved_tree,
    branch_statistics,
    projective_trace_distance,
    unique_ray_count,
    capacity_profile,
)

TOL = 1e-11


def test_finite_cyclic_dilation_is_unitary_and_reproduces_exact_powers_before_wraparound():
    contraction = closure_contraction()
    unitary, carrier_block = finite_cyclic_power_dilation(contraction, tail_slots=3)

    assert unitary.shape == (14, 14)
    assert np.linalg.norm(unitary.conj().T @ unitary - np.eye(14)) < TOL

    for power in range(1, 7):
        assert compression_power_error(unitary, carrier_block, contraction, power) < TOL

    assert compression_power_error(unitary, carrier_block, contraction, 7) > 0.8


def test_linear_wandering_defect_profile_matches_the_finite_dilation_slots():
    contraction = closure_contraction()
    carrier = np.array([0.0, 1.0], dtype=complex)
    depth = 10

    profile = first_exit_profile(contraction, carrier, depth)
    dilation_profile = dilation_profile_at_horizon(contraction, carrier, tail_slots=5)

    assert len(profile["defect_probabilities"]) == depth
    assert abs(profile["defect_probabilities"][0] - 4 / 9) < TOL
    assert abs(profile["defect_probabilities"][1] - 67 / 324) < TOL
    assert abs(profile["survival_probability"] - 0.0013719772939067702) < TOL
    assert abs(sum(profile["defect_probabilities"]) + profile["survival_probability"] - 1.0) < TOL
    assert np.linalg.norm(
        np.array(profile["defect_probabilities"] + [profile["survival_probability"]])
        - np.array(dilation_profile)
    ) < TOL


def test_resolved_binary_history_tree_is_exponential_and_normalized():
    contraction = closure_contraction()
    carrier = np.array([0.0, 1.0], dtype=complex)
    tree = resolved_tree(contraction, carrier, depth=10)

    assert len(tree) == 1024
    assert all(data["probability"] > 0.0 for data in tree.values())
    assert abs(sum(data["probability"] for data in tree.values()) - 1.0) < TOL
    assert unique_ray_count(tree) == 1024


def test_same_success_defect_counts_do_not_determine_current_state_or_future_law():
    contraction = closure_contraction()
    carrier = np.array([0.0, 1.0], dtype=complex)

    sf = branch_statistics(contraction, carrier, "SF")
    fs = branch_statistics(contraction, carrier, "FS")

    assert sf["successes"] == fs["successes"] == 1
    assert sf["defects"] == fs["defects"] == 1
    assert abs(sf["probability"] - 67 / 324) < TOL
    assert abs(fs["probability"] - 71 / 324) < TOL

    distance = projective_trace_distance(sf["vector"], fs["vector"])
    assert abs(distance - 0.12884341999193077) < TOL

    assert abs(sf["next_success_probability"] - 1511 / 2412) < TOL
    expected_fs_next = (74971 + 3024 * math.sqrt(11)) / 135468
    assert abs(fs["next_success_probability"] - expected_fs_next) < TOL
    assert abs(sf["next_success_probability"] - fs["next_success_probability"]) > 1e-3


def test_linear_power_memory_and_resolved_history_capacity_are_different_requirements():
    profile = capacity_profile(carrier_dim=2, defect_rank=2, outcomes=2, depth=10)
    assert profile == {
        "power_dilation_hilbert_dim": 22,
        "first_exit_labels": 11,
        "resolved_history_labels": 1024,
        "resolved_history_hilbert_dim": 2048,
        "resolved_history_algebra_dim": 4096,
    }


def test_resolved_process_has_exact_rank_three_linear_predictive_state():
    from shift_history import hankel_matrix, numerical_rank

    contraction = closure_contraction()
    carrier = np.array([0.0, 1.0], dtype=complex)
    prefixes = ("", "SS", "FF")
    suffixes = ("", "SF", "FF")
    hankel = hankel_matrix(contraction, carrier, prefixes, suffixes)

    assert numerical_rank(hankel) == 3
    assert abs(np.linalg.det(hankel) - 52675 / 76527504) < TOL
