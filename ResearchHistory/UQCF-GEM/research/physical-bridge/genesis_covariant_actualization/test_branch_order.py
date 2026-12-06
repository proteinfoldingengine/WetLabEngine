import math
import numpy as np

from branch_order import (
    branch_update,
    cumulative_amplitude,
    is_projector,
    prefix_precedes,
    projector,
    selector_mixture_defect,
    swap_covariance_defect,
)

TOL = 1e-12


def qutrit_planes():
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    identity = np.eye(3, dtype=complex)
    n0 = e0
    n1 = (e0 + e1) / math.sqrt(2.0)
    n2 = (e0 + e1 + e2) / math.sqrt(3.0)
    return [identity - projector(n) for n in (n0, n1, n2)]


def test_affine_definite_projector_selector_must_be_constant():
    p = projector(np.array([1.0, 0.0], dtype=complex))
    q = projector(np.array([0.0, 1.0], dtype=complex))
    defect = selector_mixture_defect(p, q, 0.5)
    assert abs(defect - 0.25) < TOL


def test_maximally_mixed_state_has_no_covariant_proper_projector_selector():
    p = projector(np.array([1.0, 0.0], dtype=complex))
    swap = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    assert abs(swap_covariance_defect(p, swap) - math.sqrt(2.0)) < TOL


def test_realized_history_has_canonical_prefix_order():
    p0, p1, p2 = qutrit_planes()
    h1 = (p0,)
    h2 = (p0, p1)
    h3 = (p0, p1, p2)
    assert prefix_precedes(h1, h2)
    assert prefix_precedes(h1, h3)
    assert prefix_precedes(h2, h3)
    assert not prefix_precedes((p1,), h2)


def test_noncommuting_order_changes_cumulative_amplitude():
    p0, p1, p2 = qutrit_planes()
    forward = cumulative_amplitude((p0, p1, p2))
    reverse = cumulative_amplitude((p0, p2, p1))
    assert np.linalg.norm(forward - reverse) > 0.2


def test_commuting_events_do_not_encode_order():
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    q = np.diag([1.0, 0.0, 1.0]).astype(complex)
    assert is_projector(p)
    assert is_projector(q)
    forward = cumulative_amplitude((p, q))
    reverse = cumulative_amplitude((q, p))
    assert np.linalg.norm(forward - reverse) < TOL


def test_same_covariant_branch_law_generates_order_sensitive_successors():
    p0, p1, p2 = qutrit_planes()
    carrier = projector(np.array([0.0, 0.0, 1.0], dtype=complex))
    probability_forward, state_forward = branch_update(carrier, (p1, p2, p0))
    probability_reverse, state_reverse = branch_update(carrier, (p2, p1, p0))
    assert abs(probability_forward - 5.0 / 9.0) < TOL
    assert abs(probability_reverse - 4.0 / 9.0) < TOL
    assert np.linalg.norm(state_forward - state_reverse) > 0.6
