import numpy as np

from record_dilation import (
    classical_record_profile,
    coordinate_plane_instrument,
    dephase_pointer,
    fourier_matrix,
    instrument_channel,
    isometry_from_kraus,
    kraus_span_rank,
    max_record_commutator_norm,
    pointer_probabilities,
    pointer_state,
    reversal_permutation,
)

TOL = 1e-12


def test_coordinate_plane_instrument_is_normalized_and_has_minimal_pointer_rank_three():
    kraus = coordinate_plane_instrument()
    completeness = sum((k.conj().T @ k for k in kraus), np.zeros((3, 3), complex))
    assert np.linalg.norm(completeness - np.eye(3)) < TOL

    isometry = isometry_from_kraus(kraus)
    assert isometry.shape == (9, 3)
    assert np.linalg.norm(isometry.conj().T @ isometry - np.eye(3)) < TOL
    assert kraus_span_rank(kraus) == 3


def test_symmetric_pin_pointer_state_has_exact_overlap_pattern():
    kraus = coordinate_plane_instrument()
    rho = np.eye(3) / 3.0
    pointer = pointer_state(kraus, rho)
    expected = np.array(
        [
            [1 / 3, 1 / 6, 1 / 6],
            [1 / 6, 1 / 3, 1 / 6],
            [1 / 6, 1 / 6, 1 / 3],
        ],
        dtype=complex,
    )
    assert np.linalg.norm(pointer - expected) < TOL
    assert np.linalg.norm(np.sort(np.linalg.eigvalsh(pointer)) - np.array([1 / 6, 1 / 6, 2 / 3])) < TOL


def test_fourier_readout_detects_coherence_destroyed_by_record_dephasing():
    kraus = coordinate_plane_instrument()
    rho = np.eye(3) / 3.0
    pointer = pointer_state(kraus, rho)
    fourier = fourier_matrix(3)

    coherent = pointer_probabilities(pointer, fourier)
    classical = pointer_probabilities(dephase_pointer(pointer), fourier)

    assert np.linalg.norm(coherent - np.array([2 / 3, 1 / 6, 1 / 6])) < TOL
    assert np.linalg.norm(classical - np.array([1 / 3, 1 / 3, 1 / 3])) < TOL
    assert abs((coherent[0] - classical[0]) - 1 / 3) < TOL


def test_system_channel_preserves_populations_and_halves_coherences():
    kraus = coordinate_plane_instrument()
    rho = np.array(
        [
            [1 / 2, 1 / 4, -1j / 8],
            [1 / 4, 1 / 3, 1 / 7],
            [1j / 8, 1 / 7, 1 / 6],
        ],
        dtype=complex,
    )
    out = instrument_channel(kraus, rho)
    expected = rho.copy()
    for i in range(3):
        for j in range(3):
            if i != j:
                expected[i, j] *= 0.5
    assert np.linalg.norm(out - expected) < TOL


def test_record_preserving_pointer_operations_cannot_recombine_outcomes():
    diagonal = np.diag([1.0, np.exp(0.3j), np.exp(-0.7j)])
    fourier = fourier_matrix(3)
    assert max_record_commutator_norm(diagonal) < TOL
    assert max_record_commutator_norm(fourier) > 0.9


def test_exact_classical_record_requires_direct_sum_capacity():
    profile = classical_record_profile(system_dim=3, outcomes=3)
    assert profile == {
        "pointer_dim": 3,
        "hilbert_dim": 9,
        "full_algebra_dim": 81,
        "classical_record_algebra_dim": 27,
        "record_center_dim": 3,
    }


def test_symmetric_pointer_witness_is_orientation_blind():
    kraus = coordinate_plane_instrument()
    rho = np.eye(3) / 3.0
    pointer = pointer_state(kraus, rho)
    reversal = reversal_permutation(3)
    assert np.linalg.norm(reversal @ pointer @ reversal.conj().T - pointer) < TOL
    assert np.linalg.norm(
        pointer_probabilities(pointer, fourier_matrix(3))
        - pointer_probabilities(reversal @ pointer @ reversal.conj().T, fourier_matrix(3))
    ) < TOL
