import math
import numpy as np

from closure_descent import (
    commutant_dimension,
    direct_rotation,
    hermitian_part,
    holonomy_noncentrality,
    loop_holonomy,
    orientation_operator,
    projector,
    spectral_pinching,
)

TOL = 1e-10


def example_projectors():
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    identity = np.eye(3, dtype=complex)
    n0 = e0
    n1 = (e0 + e1) / math.sqrt(2.0)
    n2 = (e0 + e1 + e2) / math.sqrt(3.0)
    return identity - projector(n0), identity - projector(n1), identity - projector(n2)


def test_first_oriented_closure_is_three_records():
    p0, p1, p2 = example_projectors()
    h2 = loop_holonomy([p0, p1])
    h3 = loop_holonomy([p0, p1, p2])
    assert holonomy_noncentrality(h2, p0) < TOL
    assert abs(holonomy_noncentrality(h3, p0) - (math.sqrt(3.0) - 1.0) / 2.0) < TOL


def test_holonomy_commutant_is_canonical_exact_descent():
    p0, p1, p2 = example_projectors()
    h = loop_holonomy([p0, p1, p2])
    pinched_h = spectral_pinching(h, h)
    assert np.linalg.norm(pinched_h - h) < TOL
    assert commutant_dimension(h) == 3
    # Idempotence on a generic matrix.
    x = np.array([[1,2,3],[4,5,6],[7,8,10]], dtype=complex)
    ex = spectral_pinching(h, x)
    assert np.linalg.norm(spectral_pinching(h, ex) - ex) < TOL
    assert np.linalg.norm(h @ ex - ex @ h) < TOL


def test_angle_only_descent_preserves_qutrit_plane_but_loses_orientation():
    p0, p1, p2 = example_projectors()
    forward = loop_holonomy([p0, p1, p2])
    reverse = forward.conj().T
    c_forward = hermitian_part(forward)
    c_reverse = hermitian_part(reverse)
    assert np.linalg.norm(c_forward - c_reverse) < TOL
    assert commutant_dimension(c_forward) == 5
    assert np.linalg.norm(spectral_pinching(c_forward, p0) - p0) < TOL


def test_orientation_exact_descent_abelianizes_active_plane():
    p0, p1, p2 = example_projectors()
    h = loop_holonomy([p0, p1, p2])
    j = orientation_operator(h)
    assert np.allclose(np.linalg.eigvalsh(j), [-1.0, 0.0, 1.0], atol=TOL)
    assert commutant_dimension(j) == 3
    assert np.linalg.norm(orientation_operator(h.conj().T) + j) < TOL


def test_holonomy_descent_makes_later_events_unsharp():
    _, p1, p2 = example_projectors()
    p0, _, _ = example_projectors()
    h = loop_holonomy([p0, p1, p2])
    e1 = spectral_pinching(h, p1)
    e2 = spectral_pinching(h, p2)
    assert np.allclose(np.linalg.eigvalsh(e1), [0.5, 0.75, 0.75], atol=TOL)
    assert np.allclose(np.linalg.eigvalsh(e2), [2/3, 2/3, 2/3], atol=TOL)
    assert abs(np.linalg.norm(e1 @ e1 - e1) - math.sqrt(34.0)/16.0) < TOL
    assert abs(np.linalg.norm(e2 @ e2 - e2) - 2.0*math.sqrt(3.0)/9.0) < TOL


def test_direct_rotation_covariance_control():
    p0, p1, _ = example_projectors()
    u = direct_rotation(p0, p1)
    assert np.linalg.norm(u @ p0 @ u.conj().T - p1) < TOL
