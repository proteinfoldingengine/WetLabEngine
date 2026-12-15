import math
import numpy as np

from writer_gauge import (
    coordinate_plane_instrument,
    phase_gauge,
    branch_map_difference,
    pointer_state,
    fourier_matrix,
    pointer_probabilities,
    diagonal_record_probabilities,
    closure_power,
    closure_concurrence,
    closure_entanglement_entropy,
    closure_survival_weight,
)

TOL = 1e-12


def test_phase_gauge_leaves_every_branch_map_and_classical_record_probability_unchanged():
    kraus = coordinate_plane_instrument()
    gauged = phase_gauge(kraus, (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0))
    rho = np.array(
        [[0.5, 0.2, 0.1j], [0.2, 0.3, -0.05], [-0.1j, -0.05, 0.2]],
        dtype=complex,
    )
    assert max(branch_map_difference(k, g, rho) for k, g in zip(kraus, gauged)) < TOL
    assert np.linalg.norm(
        diagonal_record_probabilities(pointer_state(kraus, rho))
        - diagonal_record_probabilities(pointer_state(gauged, rho))
    ) < TOL


def test_same_instrument_moves_the_bright_fourier_mode_under_phase_gauge():
    kraus = coordinate_plane_instrument()
    rho = np.eye(3) / 3.0
    fourier = fourier_matrix(3)
    original = pointer_probabilities(pointer_state(kraus, rho), fourier)
    gauged = phase_gauge(kraus, (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0))
    shifted = pointer_probabilities(pointer_state(gauged, rho), fourier)
    assert np.linalg.norm(original - np.array([2 / 3, 1 / 6, 1 / 6])) < TOL
    assert np.linalg.norm(shifted - np.array([1 / 6, 2 / 3, 1 / 6])) < TOL
    assert np.linalg.norm(np.sort(original) - np.sort(shifted)) < TOL


def test_generic_phase_gauge_changes_fixed_coherent_readout_continuously():
    kraus = coordinate_plane_instrument()
    rho = np.eye(3) / 3.0
    fourier = fourier_matrix(3)
    gauged = phase_gauge(kraus, (0.0, math.pi, 0.0))
    probabilities = pointer_probabilities(pointer_state(gauged, rho), fourier)
    assert np.linalg.norm(probabilities - np.array([2 / 9, 7 / 18, 7 / 18])) < TOL


def test_repeated_qutrit_closure_consumes_inherited_entanglement_monotonically():
    entropies = [closure_entanglement_entropy(n) for n in range(1, 11)]
    assert all(entropies[i + 1] < entropies[i] for i in range(len(entropies) - 1))
    assert abs(entropies[0] - 0.7589434586132228) < TOL
    assert abs(entropies[-1] - 0.002149407146944834) < TOL


def test_closure_concurrence_has_exact_first_step_and_decays():
    assert abs(closure_concurrence(1) - 24 / 29) < TOL
    assert closure_concurrence(10) < closure_concurrence(2) < closure_concurrence(1)
    assert closure_concurrence(100) < 1e-12


def test_closure_power_formula_and_survival_weight():
    first = closure_power(1)
    assert np.linalg.norm(first - np.array([[1 / 2, -1 / 3], [0, 2 / 3]], float)) < TOL
    third = closure_power(3)
    expected = np.array(
        [[(1 / 2) ** 3, 2 * ((1 / 2) ** 3 - (2 / 3) ** 3)], [0, (2 / 3) ** 3]],
        float,
    )
    assert np.linalg.norm(third - expected) < TOL
    assert abs(closure_survival_weight(1) - 29 / 72) < TOL
    assert closure_survival_weight(3) < closure_survival_weight(2) < closure_survival_weight(1)
