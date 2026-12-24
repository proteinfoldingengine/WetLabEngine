import itertools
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

TOL = 1e-12


def test_tetrahedral_instrument_is_normalized_and_uniform_from_symmetric_pin():
    projectors = tetrahedral_projectors()
    weight = tetrahedral_weight()
    identity = np.eye(3, dtype=complex)
    rho0 = identity / 3.0

    assert np.linalg.norm(sum(weight * p for p in projectors) - identity) < TOL
    first = [branch_probability(rho0, projectors, (index,), weight) for index in range(4)]
    assert max(abs(value - 0.25) for value in first) < TOL


def test_exact_transition_kernel_matches_tetrahedral_symmetry():
    matrix = transition_matrix(tetrahedral_projectors(), tetrahedral_weight())
    expected = np.full((4, 4), 5.0 / 24.0)
    np.fill_diagonal(expected, 3.0 / 8.0)
    assert np.linalg.norm(matrix - expected) < TOL
    assert np.linalg.norm(matrix.sum(axis=1) - np.ones(4)) < TOL


def test_history_distribution_is_normalized_and_prefix_consistent():
    projectors = tetrahedral_projectors()
    weight = tetrahedral_weight()
    rho0 = np.eye(3, dtype=complex) / 3.0
    depth_three = history_distribution(rho0, projectors, 3, weight)

    assert abs(sum(depth_three.values()) - 1.0) < TOL
    parent = branch_probability(rho0, projectors, (0, 1), weight)
    children = parent_probability_from_children(depth_three, (0, 1))
    assert abs(parent - 5.0 / 96.0) < TOL
    assert abs(children - parent) < TOL
    assert abs(depth_three[(0, 1, 2)] - 17.0 / 2304.0) < TOL


def test_noncommuting_history_order_survives_inside_branch_fibers():
    projectors = tetrahedral_projectors()
    weight = tetrahedral_weight()
    rho0 = np.eye(3, dtype=complex) / 3.0
    forward = (0, 1, 2)
    reverse = (0, 2, 1)

    assert abs(branch_probability(rho0, projectors, forward, weight) - 17.0 / 2304.0) < TOL
    assert abs(branch_probability(rho0, projectors, reverse, weight) - 17.0 / 2304.0) < TOL
    distance = conditioned_trace_distance(
        branch_state(rho0, projectors, forward, weight),
        branch_state(rho0, projectors, reverse, weight),
    )
    assert abs(distance - math.sqrt(422.0) / 51.0) < TOL

    amplitude_gap = np.linalg.norm(
        branch_amplitude(projectors, forward, weight)
        - branch_amplitude(projectors, reverse, weight)
    )
    assert abs(amplitude_gap - math.sqrt(5.0) / 24.0) < TOL


def test_direct_sum_history_algebra_is_minimal_for_exact_records_and_full_continuation():
    dimensions = canonical_history_dimensions(system_dimension=3, outcomes=4, depth=3)
    assert dimensions == {
        "histories": 64,
        "center_dimension": 64,
        "hilbert_dimension": 192,
        "algebra_dimension": 576,
    }
    assert algebra_dimension_lower_bound(system_dimension=3, records=64) == 576


def test_prefix_refinement_generates_a_rooted_tree_without_supplied_adjacency():
    assert history_tree_counts(outcomes=4, depth=3) == {
        "nodes": 85,
        "edges": 84,
        "leaves": 64,
    }
