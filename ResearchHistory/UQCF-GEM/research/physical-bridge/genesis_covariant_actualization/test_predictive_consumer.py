import numpy as np

from predictive_consumer import (
    active_event_projectors,
    canonical_qutrit_lift,
    reconstruct_active_state,
    closure_contraction,
    defect_matrix,
    minimal_coherent_writer_dimension,
    qutrit_absorbing_channel_kraus,
    apply_channel,
    event_readings,
    next_success_weight_from_readings,
    kraus_linear_rank,
    full_qutrit_closure_amplitude,
)

TOL = 1e-12


def test_original_event_tuple_reconstructs_full_subnormalized_active_state():
    tau = np.array([[0.19, -0.07], [-0.07, 0.31]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    p0, p1, p2 = active_event_projectors()
    readings = np.array([np.trace(p @ lifted).real for p in (p0, p1, p2)])
    recovered = reconstruct_active_state(readings)
    assert np.linalg.norm(recovered - tau) < TOL
    assert abs(readings[0] - np.trace(tau).real) < TOL


def test_qutrit_lift_is_normalized_positive_and_uses_anchor_as_scale_reference():
    tau = np.array([[0.21, 0.08], [0.08, 0.34]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    assert abs(np.trace(lifted).real - 1.0) < TOL
    assert np.min(np.linalg.eigvalsh(lifted)) >= -TOL
    assert abs(lifted[0, 0].real - (1.0 - np.trace(tau).real)) < TOL


def test_one_dimensional_anchor_cannot_coherently_write_rank_two_defect():
    m = closure_contraction()
    delta = defect_matrix(m)
    assert np.linalg.matrix_rank(delta, TOL) == 2
    assert minimal_coherent_writer_dimension(m) == 4


def test_absorbing_qutrit_channel_writes_scale_at_state_level():
    m = closure_contraction()
    tau = np.array([[0.12, -0.03], [-0.03, 0.28]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    kraus = qutrit_absorbing_channel_kraus(m)
    output = apply_channel(kraus, lifted)
    expected_active = m @ tau @ m.conj().T
    expected = canonical_qutrit_lift(expected_active)
    assert np.linalg.norm(output - expected) < TOL
    assert np.linalg.norm(sum(k.conj().T @ k for k in kraus) - np.eye(3)) < TOL


def test_absorbing_channel_requires_multiple_kraus_operators_for_rank_two_defect():
    m = closure_contraction()
    kraus = qutrit_absorbing_channel_kraus(m)
    assert len(kraus) == 3
    assert np.linalg.matrix_rank(defect_matrix(m), TOL) == 2


def test_normalized_active_branch_alone_erases_scale_but_qutrit_readout_restores_it():
    ray = np.array([[0.4, 0.2], [0.2, 0.1]], dtype=complex)
    ray = ray / np.trace(ray).real
    tau_a = 0.7 * ray
    tau_b = 0.3 * ray
    rho_a = tau_a / np.trace(tau_a).real
    rho_b = tau_b / np.trace(tau_b).real
    assert np.linalg.norm(rho_a - rho_b) < TOL
    p0, _, _ = active_event_projectors()
    read_a = np.trace(p0 @ canonical_qutrit_lift(tau_a)).real
    read_b = np.trace(p0 @ canonical_qutrit_lift(tau_b)).real
    assert abs(read_a - 0.7) < TOL
    assert abs(read_b - 0.3) < TOL
    assert abs(read_a - read_b) > 0.39


def test_native_event_readings_determine_the_next_absolute_success_weight():
    tau = np.array([[0.19, -0.07], [-0.07, 0.31]], dtype=complex)
    readings = event_readings(canonical_qutrit_lift(tau))
    predicted = next_success_weight_from_readings(readings)
    m = closure_contraction()
    direct = np.trace(m.conj().T @ m @ tau).real
    assert abs(predicted - direct) < TOL


def test_absorbing_channel_has_three_linearly_independent_kraus_operators():
    kraus = qutrit_absorbing_channel_kraus(closure_contraction())
    assert kraus_linear_rank(kraus) == 3


def test_ordered_qutrit_closure_is_a_native_consumer_of_the_lifted_state():
    tau = np.array([[0.19, -0.07], [-0.07, 0.31]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    branch = full_qutrit_closure_amplitude()
    m = closure_contraction()
    assert np.linalg.norm(branch[1:, 1:] - m) < TOL
    assert np.linalg.norm(branch[0, :]) < TOL
    assert np.linalg.norm(branch[:, 0]) < TOL
    native_weight = np.trace(branch.conj().T @ branch @ lifted).real
    direct_weight = np.trace(m.conj().T @ m @ tau).real
    assert abs(native_weight - direct_weight) < TOL
