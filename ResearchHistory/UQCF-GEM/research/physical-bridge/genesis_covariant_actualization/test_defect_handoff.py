import math
import numpy as np

from defect_handoff import (
    accessible_handoff_state,
    closure_contraction,
    common_transport_complement,
    defect_handoff_channel_kraus,
    handoff_isometry,
    handoff_unitary,
    minimal_record_multiplicity,
    apply_channel,
    canonical_qutrit_lift,
    polar_factors,
    record_projector,
)

TOL = 1e-12


def test_common_transport_complement_is_a_normalized_instrument_and_shares_polar_transport():
    m = closure_contraction()
    v, _ = polar_factors(m)
    n = common_transport_complement(m)
    assert np.linalg.norm(m.conj().T @ m + n.conj().T @ n - np.eye(2)) < TOL
    v_n, _ = polar_factors(n)
    assert np.linalg.norm(v_n - v) < TOL


def test_qutrit_scalar_anchor_is_too_small_for_closed_defect_handoff():
    m = closure_contraction()
    assert minimal_record_multiplicity(m) == 2
    assert np.linalg.matrix_rank(m.conj().T @ m, TOL) == 2


def test_four_dimensional_handoff_isometry_and_unitary_are_exact():
    m = closure_contraction()
    n = common_transport_complement(m)
    w = handoff_isometry(m)
    u = handoff_unitary(m)
    assert w.shape == (4, 2)
    assert np.linalg.norm(w.conj().T @ w - np.eye(2)) < TOL
    assert np.linalg.norm(w[:2] - m) < TOL
    assert np.linalg.norm(w[2:] - n) < TOL
    assert np.linalg.norm(u.conj().T @ u - np.eye(4)) < TOL
    assert np.linalg.norm(u[:, :2] - w) < TOL


def test_accessible_scalar_record_and_oriented_successor_are_both_present():
    m = closure_contraction()
    carrier = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex)
    record_weight, active = accessible_handoff_state(m, carrier)
    assert abs(record_weight - 5 / 9) < TOL
    assert abs(np.trace(active).real - 4 / 9) < TOL
    assert abs(record_weight + np.trace(active).real - 1.0) < TOL


def test_qutrit_handoff_channel_updates_the_lift_but_has_open_system_kraus_rank_three():
    m = closure_contraction()
    n = common_transport_complement(m)
    tau = np.array([[0.19, -0.07], [-0.07, 0.31]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    kraus = defect_handoff_channel_kraus(m)
    evolved = apply_channel(kraus, lifted)
    expected = canonical_qutrit_lift(n @ tau @ n.conj().T)
    assert len(kraus) == 3
    assert np.linalg.matrix_rank(np.column_stack([k.reshape(-1, order='F') for k in kraus]), TOL) == 3
    assert np.linalg.norm(sum(k.conj().T @ k for k in kraus) - np.eye(3)) < TOL
    assert np.linalg.norm(evolved - expected) < TOL


def test_same_finite_handoff_unitary_cannot_preserve_the_old_record_on_reuse():
    m = closure_contraction()
    u = handoff_unitary(m)
    q = record_projector(2)
    assert abs(np.linalg.norm(u @ q - q @ u) - math.sqrt(43 / 18)) < TOL


def test_common_transport_handoff_is_covariant():
    m = closure_contraction()
    angle = 0.37
    z = np.array([[math.cos(angle), -math.sin(angle)], [math.sin(angle), math.cos(angle)]], dtype=complex)
    transformed = z @ m @ z.conj().T
    n_transformed = common_transport_complement(transformed)
    assert np.linalg.norm(n_transformed - z @ common_transport_complement(m) @ z.conj().T) < TOL


def test_result_packet_freezes_the_handoff_boundary():
    from defect_handoff import result_packet
    packet = result_packet()
    assert packet["minimum_scalar_record_multiplicity"] == 2
    assert packet["minimum_coherent_handoff_dimension"] == 4
    assert packet["predictive_record_algebra_dimension"] == 5
    assert packet["qutrit_handoff_kraus_rank"] == 3
    assert packet["common_transport_completeness_error"] < TOL
    assert packet["handoff_unitarity_error"] < TOL
