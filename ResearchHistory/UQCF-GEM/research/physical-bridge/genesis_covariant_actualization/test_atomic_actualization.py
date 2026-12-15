import math
import numpy as np

from atomic_actualization import (
    amplitude_damping_state,
    choi_from_kraus,
    grassmannian_average_coefficients,
    map_idempotence_error,
    minimal_face_path,
    normalized_corank_one_density,
    projector,
)

TOL = 1e-11


def test_cp_atomic_branch_has_rank_one_choi_and_two_subbranches_do_not():
    p = projector(np.array([1.0, 0.0, 0.0], dtype=complex))
    n = np.eye(3, dtype=complex) - p
    atomic = choi_from_kraus([p])
    split = choi_from_kraus([p, n / math.sqrt(2.0)])
    assert np.linalg.matrix_rank(atomic, tol=1e-10) == 1
    assert np.linalg.matrix_rank(split, tol=1e-10) == 2


def test_atomic_repeatable_contractive_branch_is_projective_in_control():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    assert map_idempotence_error(p) < TOL
    assert np.linalg.norm(p.conj().T @ p - p) < TOL
    assert np.linalg.norm(p, 2) <= 1.0 + TOL


def test_nonorthogonal_idempotent_cannot_be_trace_nonincreasing():
    oblique = np.array([[1.0, 1.0], [0.0, 0.0]], dtype=complex)
    assert np.linalg.norm(oblique @ oblique - oblique) < TOL
    assert np.linalg.norm(oblique, 2) > 1.0 + 0.1
    assert np.max(np.linalg.eigvalsh(oblique.conj().T @ oblique)) > 1.0 + 0.1


def test_minimal_face_path_is_full_rank_until_stable_sharp_endpoint():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    for strength in (0.1, 0.5, 0.9):
        k, j = minimal_face_path(p, strength)
        assert abs(np.linalg.det(k) - (1.0 - strength)) < TOL
        assert np.linalg.matrix_rank(k, tol=1e-10) == 3
        assert np.linalg.norm(k.conj().T @ k + j.conj().T @ j - np.eye(3)) < TOL
        assert map_idempotence_error(k) > 1e-3
    k0, _ = minimal_face_path(p, 0.0)
    k1, j1 = minimal_face_path(p, 1.0)
    assert map_idempotence_error(k0) < TOL
    assert map_idempotence_error(k1) < TOL
    assert np.linalg.norm(k1 - p) < TOL
    assert np.linalg.norm(j1 - (np.eye(3) - p)) < TOL


def test_covariant_corank_one_instrument_normalization_and_average_channel():
    d = 3
    c = normalized_corank_one_density(d)
    # Haar average of a rank-(d-1) projector is ((d-1)/d) I.
    assert abs(c * (d - 1) / d - 1.0) < TOL
    a, b = grassmannian_average_coefficients(d, d - 1)
    assert abs(a - 5.0 / 8.0) < TOL
    assert abs(b - 1.0 / 8.0) < TOL
    assert abs(a + d * b - 1.0) < TOL


def test_finite_time_amplitude_damping_keeps_faithful_state_full_rank():
    rho = np.diag([0.4, 0.6]).astype(complex)
    for time in (0.1, 1.0, 10.0):
        evolved = amplitude_damping_state(rho, gamma=1.0, time=time)
        assert np.min(np.linalg.eigvalsh(evolved)) > 0.0
    asymptotic = amplitude_damping_state(rho, gamma=1.0, time=1000.0)
    assert np.min(np.linalg.eigvalsh(asymptotic)) < 1e-12


def test_transverse_first_singularity_is_corank_one_in_control_family():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    k_near, _ = minimal_face_path(p, 1.0 - 1e-6)
    k_end, _ = minimal_face_path(p, 1.0)
    derivative = (np.linalg.det(k_near) - np.linalg.det(k_end)) / 1e-6
    assert abs(derivative - 1.0) < 1e-8
    assert np.linalg.matrix_rank(k_end, tol=1e-10) == 2
