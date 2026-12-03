import math
import numpy as np

from record_tradeoff import (
    projector,
    pinch,
    idempotence_defect,
    qutrit_holonomy_records,
    block_algebra_dimension,
    central_completion_dimension,
    nested_history_amplitude,
)

TOL = 1e-12


def test_qutrit_future_records_are_not_accessible_after_first_exact_descent():
    p0, p1, p2 = qutrit_holonomy_records()
    assert abs(np.linalg.norm(p0 @ p1 - p1 @ p0) - math.sqrt(2) / 2) < TOL
    assert abs(np.linalg.norm(p0 @ p2 - p2 @ p0) - 2 / 3) < TOL


def test_pinching_next_records_destroys_projector_sharpness():
    p0, p1, p2 = qutrit_holonomy_records()
    d1 = pinch(p0, p1)
    d2 = pinch(p0, p2)
    assert np.allclose(np.linalg.eigvalsh(d1), [0.5, 0.5, 1.0], atol=TOL)
    assert np.allclose(np.linalg.eigvalsh(d2), [1 / 3, 2 / 3, 1.0], atol=TOL)
    assert abs(idempotence_defect(d1) - math.sqrt(2) / 4) < TOL
    assert abs(idempotence_defect(d2) - 2 * math.sqrt(2) / 9) < TOL


def test_branch_complete_central_record_has_unique_block_dimension():
    assert block_algebra_dimension(d=3, rank=2) == 5
    assert block_algebra_dimension(d=5, rank=3) == 13


def test_exact_history_archive_requires_central_growth():
    assert central_completion_dimension(history_count=1, fiber_dimension=3) == (3, 9)
    assert central_completion_dimension(history_count=4, fiber_dimension=3) == (12, 36)
    assert central_completion_dimension(history_count=64, fiber_dimension=3) == (192, 576)


def test_nested_persistent_records_are_order_blind():
    p0 = np.diag([1.0, 1.0, 1.0, 0.0])
    p1 = np.diag([1.0, 1.0, 0.0, 0.0])
    p2 = np.diag([1.0, 0.0, 0.0, 0.0])
    forward = nested_history_amplitude([p0, p1, p2])
    reverse = nested_history_amplitude([p2, p1, p0])
    assert np.linalg.norm(forward - reverse) < TOL
    assert np.linalg.norm(forward - p2) < TOL


def test_noncommuting_holonomy_tuple_cannot_be_persistent_central_records():
    p0, p1, p2 = qutrit_holonomy_records()
    commutators = [
        np.linalg.norm(p0 @ p1 - p1 @ p0),
        np.linalg.norm(p0 @ p2 - p2 @ p0),
        np.linalg.norm(p1 @ p2 - p2 @ p1),
    ]
    assert min(commutators) > 0.4
