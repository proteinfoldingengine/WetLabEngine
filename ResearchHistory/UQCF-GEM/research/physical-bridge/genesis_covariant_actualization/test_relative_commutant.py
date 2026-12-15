import numpy as np

from relative_commutant import (
    active_qutrit_projectors,
    algebra_dimension,
    commutant_dimension,
    coordinate_plane_kraus,
    coordinate_plane_projectors,
    embed_with_multiplicity,
    heisenberg_channel,
    max_pair_commutator_norm,
    partial_trace_system,
    record_capacity_profile,
    selective_product_record_state,
)

TOL = 1e-10


def test_irreducible_qutrit_events_leave_only_scalar_relative_commutant():
    projectors = active_qutrit_projectors()
    assert algebra_dimension(projectors) == 9
    assert commutant_dimension(projectors) == 1
    assert max_pair_commutator_norm(projectors) > 0.6


def test_commuting_coordinate_events_have_nontrivial_but_nonindependent_commutant():
    projectors = coordinate_plane_projectors()
    assert algebra_dimension(projectors) == 3
    assert commutant_dimension(projectors) == 3
    assert max_pair_commutator_norm(projectors) < TOL


def test_latent_multiplicity_produces_record_factor_without_creating_capacity():
    projectors = active_qutrit_projectors()
    doubled = embed_with_multiplicity(projectors, 2)
    tripled = embed_with_multiplicity(projectors, 3)
    assert algebra_dimension(doubled) == 9
    assert commutant_dimension(doubled) == 4
    assert algebra_dimension(tripled) == 9
    assert commutant_dimension(tripled) == 9
    assert record_capacity_profile(active_dim=3, record_dim=3) == {
        "ambient_dim": 9,
        "active_algebra_dim": 9,
        "record_algebra_dim": 9,
        "joint_algebra_dim": 81,
        "orthogonal_record_labels": 3,
    }


def test_event_channel_fixes_relative_commutant_pointwise():
    record = np.array(
        [[0.6, 0.1 - 0.2j], [0.1 + 0.2j, 0.4]],
        dtype=complex,
    )
    observable = np.kron(np.eye(3), record)
    kraus = embed_with_multiplicity(coordinate_plane_kraus(), 2)
    assert np.linalg.norm(heisenberg_channel(kraus, observable) - observable) < TOL


def test_selective_event_cannot_write_blank_product_record():
    rho = np.array(
        [[0.5, 0.1, 0.0], [0.1, 0.3, 0.0], [0.0, 0.0, 0.2]],
        dtype=complex,
    )
    sigma = np.array(
        [[0.7, 0.15], [0.15, 0.3]],
        dtype=complex,
    )
    sigma /= np.trace(sigma)
    for outcome in range(3):
        result = selective_product_record_state(rho, sigma, outcome)
        assert np.linalg.norm(result - sigma) < TOL


def test_preexisting_entanglement_can_be_steered_but_is_not_a_blank_record_write():
    # Maximally entangled qutrit-system/qutrit-record state.
    psi = np.zeros(9, dtype=complex)
    for index in range(3):
        psi[3 * index + index] = 1 / np.sqrt(3)
    state = np.outer(psi, psi.conj())
    kraus = coordinate_plane_kraus()
    records = []
    for operator in kraus:
        extended = np.kron(operator, np.eye(3))
        branch = extended @ state @ extended.conj().T
        branch /= np.trace(branch)
        records.append(partial_trace_system(branch, 3, 3))
    assert np.linalg.norm(records[0] - records[1]) > 0.5
    assert np.linalg.norm(records[1] - records[2]) > 0.5
    # The records overlap: steering used preexisting correlations, not orthogonal writing.
    assert np.trace(records[0] @ records[1]).real > 0.0
