import math
import numpy as np

from soft_descent import (
    archive_dimensions,
    closure_projectors,
    cumulative_residue,
    holonomy_order,
    orientation_operator,
    qutrit_holonomy,
    reachable_residues,
    soft_descent,
    spectral_pinching,
    superoperator_spectrum,
)

TOL = 1e-10


def frob(x):
    return float(np.linalg.norm(x))


def test_soft_descent_semigroup_and_commutator_contraction():
    h = qutrit_holonomy()
    x = np.array(
        [[0.2, 0.3 + 0.1j, -0.2j], [0.3 - 0.1j, -0.4, 0.25], [0.2j, 0.25, 0.2]],
        dtype=complex,
    )
    eta = 0.6
    xi = 0.35
    lhs = soft_descent(h, soft_descent(h, x, xi), eta)
    rhs = soft_descent(h, x, eta * xi)
    assert frob(lhs - rhs) < TOL

    before = h @ x - x @ h
    after = h @ soft_descent(h, x, eta) - soft_descent(h, x, eta) @ h
    assert abs(frob(after) - eta * frob(before)) < TOL


def test_soft_descent_is_invertible_until_exact_pinching():
    h = qutrit_holonomy()
    eta = 0.5
    spectrum = superoperator_spectrum(h, eta)
    assert sum(abs(v - 1.0) < TOL for v in spectrum) == 3
    assert sum(abs(v - eta) < TOL for v in spectrum) == 6
    assert abs(np.prod(spectrum).real - eta**6) < TOL

    exact = superoperator_spectrum(h, 0.0)
    assert sum(abs(v - 1.0) < TOL for v in exact) == 3
    assert sum(abs(v) < TOL for v in exact) == 6


def test_angle_and_orientation_observables_are_fixed():
    h = qutrit_holonomy()
    angle = (h + h.conj().T) / 2.0
    orient = orientation_operator(h)
    for eta in (0.0, 0.2, 0.75, 1.0):
        assert frob(soft_descent(h, angle, eta) - angle) < TOL
        assert frob(soft_descent(h, orient, eta) - orient) < TOL


def test_soft_images_interpolate_between_sharp_events_and_exact_descent():
    h = qutrit_holonomy()
    _, p1, p2 = closure_projectors()
    for p in (p1, p2):
        assert frob(soft_descent(h, p, 1.0) - p) < TOL
        assert frob(soft_descent(h, p, 0.0) - spectral_pinching(h, p)) < TOL
    assert frob(soft_descent(h, p1, 0.0) @ soft_descent(h, p1, 0.0) - soft_descent(h, p1, 0.0)) > 0.3
    assert frob(soft_descent(h, p2, 0.0) @ soft_descent(h, p2, 0.0) - soft_descent(h, p2, 0.0)) > 0.3


def test_qutrit_holonomy_has_exact_finite_order_24():
    h = qutrit_holonomy()
    assert holonomy_order(h, max_order=48) == 24
    assert frob(np.linalg.matrix_power(h, 24) - np.eye(3)) < TOL
    assert frob(np.linalg.matrix_power(h, 12) - np.eye(3)) > 1.0


def test_cyclic_compression_is_exact_for_net_holonomy_but_loses_ancestry():
    order = 24
    a = (1, 1, -1)
    b = (1, -1, 1)
    assert a != b
    assert cumulative_residue(a, order) == cumulative_residue(b, order) == 1

    h = qutrit_holonomy()
    prod_a = np.linalg.matrix_power(h, cumulative_residue(a, order))
    prod_b = np.linalg.matrix_power(h, cumulative_residue(b, order))
    assert frob(prod_a - prod_b) < TOL

    assert len(reachable_residues(order, max_depth=23)) == 24
    dims = archive_dimensions(order=24, fiber_dimension=3)
    assert dims == {"center": 24, "hilbert": 72, "algebra": 216}


def test_exact_qutrit_unsharpness_formulas():
    h = qutrit_holonomy()
    _, p1, p2 = closure_projectors()
    eta = 0.5
    d1 = frob(soft_descent(h, p1, eta) @ soft_descent(h, p1, eta) - soft_descent(h, p1, eta))
    d2 = frob(soft_descent(h, p2, eta) @ soft_descent(h, p2, eta) - soft_descent(h, p2, eta))
    want1 = math.sqrt((eta - 1.0) ** 2 * (25.0 * eta**2 + 34.0 * eta + 17.0) / 128.0)
    want2 = math.sqrt(2.0 * (eta - 1.0) ** 2 * (3.0 * eta**2 + 4.0 * eta + 2.0) / 27.0)
    assert abs(d1 - want1) < TOL
    assert abs(d2 - want2) < TOL
