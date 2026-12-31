import math
import numpy as np

from center_emergence import (
    block_center_dimension,
    block_fixed_algebra_dimension,
    common_pinching_fixed_dimension,
    dephasing_superoperator,
    fixed_space_dimension,
    haar_average_pinching_coefficients,
    haar_average_pinching_superoperator,
    minimal_record_dimensions,
    pinching_superoperator,
    projector,
    record_capacity,
)

TOL = 1e-10


def qutrit_projectors():
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    normals = [e0, (e0 + e1) / math.sqrt(2.0), (e0 + e1 + e2) / math.sqrt(3.0)]
    identity = np.eye(3, dtype=complex)
    return [identity - projector(v) for v in normals]


def test_one_realized_plane_pinching_has_nontrivial_operational_center():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    superop = pinching_superoperator(p)
    assert fixed_space_dimension(superop) == 5
    assert block_fixed_algebra_dimension(3, 2) == 5
    assert block_center_dimension(3, 2) == 2


def test_three_irreducible_branch_pinchings_have_only_scalar_common_fixed_algebra():
    assert common_pinching_fixed_dimension(qutrit_projectors()) == 1


def test_haar_average_restores_symmetry_and_has_only_scalar_fixed_points():
    lam, beta = haar_average_pinching_coefficients(3, 2)
    assert lam == 0.5
    assert beta == 1.0 / 6.0
    superop = haar_average_pinching_superoperator(3, 2)
    assert fixed_space_dimension(superop) == 1
    values = np.linalg.eigvals(superop)
    assert sum(abs(value - 1.0) < TOL for value in values) == 1
    assert sum(abs(value - 0.5) < TOL for value in values) == 8


def test_bounded_dephasing_is_invertible_at_finite_parameter_but_exact_pinching_is_singular():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    finite = dephasing_superoperator(p, parameter=2.0, rate=1.0)
    exact = pinching_superoperator(p)
    assert np.linalg.matrix_rank(finite, TOL) == 9
    assert abs(np.linalg.det(finite).real - math.exp(-8.0)) < TOL
    assert np.linalg.matrix_rank(exact, TOL) == 5
    assert abs(np.linalg.det(exact)) < TOL


def test_fixed_ambient_factor_has_finite_exact_record_capacity():
    assert record_capacity(12, 3) == 4
    assert record_capacity(3, 3) == 1
    hilbert, algebra = minimal_record_dimensions(64, 3)
    assert hilbert == 192
    assert algebra == 576


def test_nontrivial_basis_dephasing_is_not_fully_unitarily_covariant():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    omega = np.exp(2j * np.pi / 3)
    fourier = np.array([[omega ** (j * k) for k in range(3)] for j in range(3)], dtype=complex) / math.sqrt(3.0)
    x = np.diag([1.0, -1.0, 0.0]).astype(complex)
    delta = pinching_superoperator(p)
    p_rot = fourier @ p @ fourier.conj().T
    delta_rot = pinching_superoperator(p_rot)
    vec = x.reshape(-1)
    assert np.linalg.norm(delta @ vec - delta_rot @ vec) > 0.1


def test_nondemolition_of_event_projector_does_not_make_the_record_central():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    unitary = np.diag([1.0, np.exp(0.3j), np.exp(0.7j)]).astype(complex)
    assert np.linalg.norm(unitary @ p @ unitary.conj().T - p) < TOL
    cross_block = np.zeros((3, 3), dtype=complex)
    cross_block[0, 2] = 1.0
    assert np.linalg.norm(p @ cross_block - cross_block @ p) == 1.0
    evolved = unitary @ cross_block @ unitary.conj().T
    assert np.linalg.norm(evolved) == 1.0
