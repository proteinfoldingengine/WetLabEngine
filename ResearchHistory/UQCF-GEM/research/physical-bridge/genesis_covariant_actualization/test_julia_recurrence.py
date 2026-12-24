import math

import numpy as np

from julia_recurrence import (
    closure_contraction,
    defect_operators,
    exact_history_capacity,
    julia_unitary,
    polar_unitary,
    record_projector,
    result_packet,
    sector_probabilities,
)

TOL = 1e-12


def test_julia_operator_is_unitary_and_has_the_expected_blocks():
    m = closure_contraction()
    d_m, d_ms = defect_operators(m)
    u = julia_unitary(m)

    assert u.shape == (4, 4)
    assert np.linalg.norm(u.conj().T @ u - np.eye(4)) < TOL
    assert np.linalg.norm(u @ u.conj().T - np.eye(4)) < TOL
    assert np.linalg.norm(u[:2, :2] - m) < TOL
    assert np.linalg.norm(u[:2, 2:] - d_ms) < TOL
    assert np.linalg.norm(u[2:, :2] - d_m) < TOL
    assert np.linalg.norm(u[2:, 2:] + m.conj().T) < TOL


def test_defect_output_is_full_rank_but_orientation_free():
    m = closure_contraction()
    d_m, _ = defect_operators(m)
    assert np.linalg.matrix_rank(d_m, TOL) == 2
    assert np.min(np.linalg.eigvalsh(d_m)) > 0.0
    assert np.linalg.norm(polar_unitary(d_m) - np.eye(2)) < TOL

    carrier = np.array([0.0, 1.0], dtype=complex)
    defect_weight = float(np.linalg.norm(d_m @ carrier) ** 2)
    assert abs(defect_weight - 4 / 9) < TOL


def test_reusing_the_same_julia_complement_does_not_preserve_the_old_record():
    m = closure_contraction()
    u = julia_unitary(m)
    q = record_projector(2)
    commutator = u @ q - q @ u

    assert abs(np.linalg.norm(commutator) - math.sqrt(43 / 18)) < TOL
    assert np.linalg.norm(u.conj().T @ q @ u - q) > 1.0

    carrier = np.array([0.0, 1.0], dtype=complex)
    initial = np.concatenate([carrier, np.zeros(2, dtype=complex)])
    one_cycle = sector_probabilities(u @ initial, 2)
    two_cycles = sector_probabilities(u @ (u @ initial), 2)
    assert np.linalg.norm(one_cycle - np.array([5 / 9, 4 / 9])) < TOL
    assert abs(two_cycles[1] - 0.07183752444742472) < TOL


def test_exact_full_history_storage_requires_fresh_orthogonal_capacity():
    assert exact_history_capacity(carrier_dim=2, outcomes=2, depth=1) == {
        "record_labels": 2,
        "minimum_hilbert_dim": 4,
        "minimum_block_algebra_dim": 8,
    }
    assert exact_history_capacity(carrier_dim=2, outcomes=2, depth=10) == {
        "record_labels": 1024,
        "minimum_hilbert_dim": 2048,
        "minimum_block_algebra_dim": 4096,
    }


def test_same_polar_transport_does_not_determine_the_defect_coupling():
    m = closure_contraction()
    first = 0.5 * m
    second = 0.8 * m

    assert np.linalg.norm(polar_unitary(first) - polar_unitary(second)) < TOL

    d_first, _ = defect_operators(first)
    d_second, _ = defect_operators(second)
    assert abs(np.linalg.norm(d_first - d_second) - 0.14941317573845816) < TOL
    assert abs(np.linalg.norm(julia_unitary(first) - julia_unitary(second)) - 0.4354866176686751) < TOL


def test_result_packet_freezes_the_boundary():
    packet = result_packet()
    assert packet["julia_unitarity_error"] < TOL
    assert packet["defect_rank"] == 2
    assert packet["first_cycle_success_probability"] == 5 / 9
    assert packet["first_cycle_defect_probability"] == 4 / 9
    assert packet["record_commutator_norm"] == math.sqrt(43 / 18)
    assert packet["depth_10_record_labels"] == 1024
    assert packet["same_polar_defect_gap"] > 0.14


def test_record_preserving_julia_reuse_occurs_only_in_the_zero_defect_control():
    rotation = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=complex)
    u = julia_unitary(rotation)
    q = record_projector(2)
    d_rotation, d_rotation_star = defect_operators(rotation)

    assert np.linalg.norm(d_rotation) < TOL
    assert np.linalg.norm(d_rotation_star) < TOL
    assert np.linalg.norm(u @ q - q @ u) < TOL
