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


def example_normals(d=3):
    e = np.eye(d, dtype=complex)
    n0 = e[0]
    n1 = (e[0] + e[1]) / math.sqrt(2.0)
    n2 = (e[0] + e[1] + e[2]) / math.sqrt(3.0)
    return [n0, n1, n2]


def event_projectors(d=3):
    identity = np.eye(d, dtype=complex)
    return [identity - projector(n) for n in example_normals(d)]


def test_nonmaximal_pruning_factors_through_an_intermediate_face():
    d = 5
    p = np.diag([1, 1, 0, 0, 0]).astype(complex)
    q = np.diag([1, 1, 1, 0, 0]).astype(complex)
    rho = np.array(
        [
            [0.30, 0.02, 0.01, 0.00, 0.00],
            [0.02, 0.25, 0.03, 0.00, 0.00],
            [0.01, 0.03, 0.20, 0.02, 0.00],
            [0.00, 0.00, 0.02, 0.15, 0.01],
            [0.00, 0.00, 0.00, 0.01, 0.10],
        ],
        dtype=complex,
    )
    direct = lueders_branch(rho, p)
    factored = lueders_branch(lueders_branch(rho, q), p)
    assert np.linalg.norm(direct - factored) < TOL
    assert np.linalg.matrix_rank(p) == 2
    assert np.linalg.matrix_rank(q) == 3
    assert d - np.linalg.matrix_rank(p) >= 2


def test_hyperplane_pruning_has_no_intermediate_projection_rank():
    for d in range(2, 8):
        retained_rank = d - 1
        assert not any(retained_rank < q_rank < d for q_rank in range(d + 1))


def test_retained_state_nondisturbance_selects_lueders_over_a_twist():
    p = np.diag([1, 1, 0]).astype(complex)
    plus = np.array([1.0, 1.0, 0.0], dtype=complex) / math.sqrt(2.0)
    rho = projector(plus)
    assert np.linalg.norm(lueders_branch(rho, p) - rho) < TOL

    # A non-scalar unitary acting inside the retained plane is repeatable but disturbs retained states.
    twist = np.diag([1.0, 1j, 1.0]).astype(complex)
    twisted = twist @ p @ rho @ p @ twist.conj().T
    assert np.linalg.norm(twisted - rho) > 0.5


def test_two_event_closed_word_is_positive_and_has_trivial_polar_transport():
    p0, p1, _ = event_projectors()
    amplitude = p0 @ p1 @ p0
    assert np.linalg.norm(amplitude - amplitude.conj().T) < TOL
    assert np.min(np.linalg.eigvalsh(amplitude)) > -TOL
    unitary, positive = polar_split(amplitude, p0)
    assert np.linalg.norm(unitary - np.eye(3)) < TOL
    assert np.linalg.norm(positive - amplitude) < TOL
    assert np.linalg.norm(direct_rotation(p1, p0) @ direct_rotation(p0, p1) - np.eye(3)) < TOL


def test_three_primitive_events_define_a_qutrit_active_quotient_inside_larger_ambient_space():
    d = 5
    identity = np.eye(d, dtype=complex)
    normals = example_normals(d)
    records = [identity - projector(n) for n in normals]
    active = active_projector(normals)
    basis = active_basis(normals)

    assert np.linalg.matrix_rank(active, TOL) == 3
    assert d - np.linalg.matrix_rank(active, TOL) == 2

    restricted = [basis.conj().T @ p @ basis for p in records]
    assert all(abs(np.trace(p).real - 2.0) < TOL for p in restricted)
    assert algebra_dimension(restricted) == 9

    spectator = identity - active
    for record in records:
        assert np.linalg.norm(record @ spectator - spectator) < TOL
        assert np.linalg.norm(spectator @ record - spectator) < TOL


def test_ambient_holonomy_is_active_qutrit_holonomy_plus_spectator_identity():
    d = 5
    identity = np.eye(d, dtype=complex)
    normals = example_normals(d)
    records = [identity - projector(n) for n in normals]
    active = active_projector(normals)
    basis = active_basis(normals)
    spectator = identity - active

    full_h = loop_holonomy(records)
    restricted = [basis.conj().T @ p @ basis for p in records]
    active_h = loop_holonomy(restricted)
    lifted = basis @ active_h @ basis.conj().T + spectator

    assert np.linalg.norm(full_h - lifted) < TOL
    assert np.linalg.norm(full_h @ spectator - spectator) < TOL


def test_first_oriented_active_closure_is_qutrit_and_lueders_word_is_native_composition():
    p0, p1, p2 = event_projectors()
    carrier = intersection_projector(p0, p1)
    h = loop_holonomy([p0, p1, p2])
    moved = h @ carrier @ h.conj().T

    assert np.linalg.matrix_rank(carrier, TOL) == 1
    assert np.linalg.norm(p0 @ h @ p0 - np.trace(p0 @ h @ p0) * p0 / 2.0) > 0.1
    assert np.linalg.norm(moved - carrier) > 0.2

    rho = carrier
    history = [p1, p2, p0]
    sequential = sequential_unnormalized(rho, history)
    amplitude = branch_product(history)
    direct = amplitude @ rho @ amplitude.conj().T
    assert np.linalg.norm(sequential - direct) < TOL
