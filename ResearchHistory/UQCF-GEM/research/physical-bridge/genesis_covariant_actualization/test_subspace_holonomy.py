import math
import numpy as np

from subspace_holonomy import (
    algebra_dimension,
    branch_product,
    direct_rotation,
    intersection_projector,
    loop_holonomy,
    polar_split,
    projector,
    pure_state_trace_distance,
    sequential_projection,
)

TOL = 1e-11


def example_projectors():
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    n0 = e0
    n1 = (e0 + e1) / math.sqrt(2.0)
    n2 = (e0 + e1 + e2) / math.sqrt(3.0)
    identity = np.eye(3, dtype=complex)
    return identity - projector(n0), identity - projector(n1), identity - projector(n2)


def test_direct_rotation_is_unitary_and_intertwines_projectors():
    p0, p1, _ = example_projectors()
    u = direct_rotation(p0, p1)
    assert np.linalg.norm(u.conj().T @ u - np.eye(3)) < TOL
    assert np.linalg.norm(u @ p0 @ u.conj().T - p1) < TOL


def test_rank_two_loop_has_exact_noncentral_holonomy():
    p0, p1, p2 = example_projectors()
    h = loop_holonomy([p0, p1, p2])
    c = (math.sqrt(6.0) + math.sqrt(2.0)) / 4.0
    s = (math.sqrt(6.0) - math.sqrt(2.0)) / 4.0
    expected = np.array(
        [[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]],
        dtype=complex,
    )
    assert np.linalg.norm(h - expected) < TOL
    restricted = p0 @ h @ p0
    assert np.linalg.norm(restricted - np.trace(restricted) * p0 / 2.0) > 0.1


def test_first_two_records_derive_carrier_and_loop_moves_it():
    p0, p1, p2 = example_projectors()
    carrier = intersection_projector(p0, p1)
    h = loop_holonomy([p0, p1, p2])
    moved = h @ carrier @ h.conj().T
    c2 = (2.0 + math.sqrt(3.0)) / 4.0
    s = (math.sqrt(6.0) - math.sqrt(2.0)) / 4.0
    assert abs(np.trace(carrier @ moved).real - c2) < TOL
    assert abs(pure_state_trace_distance(carrier, moved) - s) < TOL


def test_event_record_itself_distinguishes_loop_orientation():
    p0, p1, p2 = example_projectors()
    carrier = intersection_projector(p0, p1)
    h = loop_holonomy([p0, p1, p2])
    forward = h @ carrier @ h.conj().T
    reverse = h.conj().T @ carrier @ h
    assert abs(np.trace(p2 @ forward).real - 5.0 / 6.0) < TOL
    assert abs(np.trace(p2 @ reverse).real - 1.0 / 2.0) < TOL
    assert abs(pure_state_trace_distance(forward, reverse) - 1.0 / 2.0) < TOL


def test_event_tuple_has_no_nontrivial_matrix_commutant():
    p0, p1, p2 = example_projectors()
    assert algebra_dimension([p0, p1, p2]) == 9


def test_covariance_under_common_unitary():
    p0, p1, p2 = example_projectors()
    omega = np.exp(2j * np.pi / 3)
    v = np.array(
        [[omega ** (j * k) for k in range(3)] for j in range(3)],
        dtype=complex,
    ) / math.sqrt(3.0)
    rotated = [v @ p @ v.conj().T for p in (p0, p1, p2)]
    h = loop_holonomy([p0, p1, p2])
    h_rotated = loop_holonomy(rotated)
    assert np.linalg.norm(h_rotated - v @ h @ v.conj().T) < TOL


def test_actualized_subspace_history_has_exact_polar_geometry_accessibility_split():
    p0, p1, p2 = example_projectors()
    amplitude = branch_product([p0, p1, p2, p0])
    expected = np.array(
        [[0.0, 0.0, 0.0], [0.0, 1.0 / 2.0, -1.0 / 3.0], [0.0, 0.0, 2.0 / 3.0]],
        dtype=complex,
    )
    assert np.linalg.norm(amplitude - expected) < TOL
    unitary, positive = polar_split(amplitude, p0)
    expected_unitary = np.array(
        [
            [1.0, 0.0, 0.0],
            [0.0, 7.0 / math.sqrt(53.0), -2.0 / math.sqrt(53.0)],
            [0.0, 2.0 / math.sqrt(53.0), 7.0 / math.sqrt(53.0)],
        ],
        dtype=complex,
    )
    assert np.linalg.norm(unitary - expected_unitary) < TOL
    assert np.linalg.norm(amplitude - unitary @ positive) < TOL
    assert np.linalg.norm(positive - positive.conj().T) < TOL
    assert np.min(np.linalg.eigvalsh(positive)) > -TOL


def test_luders_history_itself_transfers_and_reads_order_without_direct_rotation_postulate():
    p0, p1, p2 = example_projectors()
    carrier = intersection_projector(p0, p1)
    forward_probability, forward = sequential_projection(carrier, [p1, p2, p0])
    reverse_probability, reverse = sequential_projection(carrier, [p2, p1, p0])
    assert abs(forward_probability - 5.0 / 9.0) < TOL
    assert abs(reverse_probability - 4.0 / 9.0) < TOL
    assert abs(pure_state_trace_distance(forward, reverse) - 1.0 / math.sqrt(5.0)) < TOL
    assert abs(np.trace(p2 @ forward).real - 14.0 / 15.0) < TOL
    assert abs(np.trace(p2 @ reverse).real - 2.0 / 3.0) < TOL
