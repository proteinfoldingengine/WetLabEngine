import math
import numpy as np

from phase_sync_resource import (
    active_holonomy,
    average_bell_concurrence,
    bargmann_invariant,
    bell_branch_concurrence,
    bell_branch_probability,
    canonical_defect,
    gauge_states,
    ordered_triangle,
    residual_pancharatnam_phase,
    synchronization_defect,
)

TOL = 1e-12


def test_bargmann_phase_is_gauge_invariant_and_orientation_sensitive():
    plus = ordered_triangle(+1)
    minus = ordered_triangle(-1)
    phases = (0.37, -1.2, 2.4)

    b_plus = bargmann_invariant(plus)
    b_gauged = bargmann_invariant(gauge_states(plus, phases))
    b_minus = bargmann_invariant(minus)

    assert abs(b_plus - (1 + 1j) / 4) < TOL
    assert abs(b_minus - (1 - 1j) / 4) < TOL
    assert abs(b_plus - b_gauged) < TOL
    assert abs(np.angle(b_plus) - math.pi / 4) < TOL
    assert abs(np.angle(b_minus) + math.pi / 4) < TOL


def test_parallelizing_two_edges_leaves_the_loop_phase_on_the_third():
    states = ordered_triangle(+1)
    edge_phases, residual = residual_pancharatnam_phase(states)
    assert abs(edge_phases[0]) < TOL
    assert abs(edge_phases[1]) < TOL
    assert abs(residual - math.pi / 4) < TOL


def test_qutrit_holonomy_is_a_nonzero_synchronization_defect():
    h = active_holonomy()
    expected = math.sqrt(4 - math.sqrt(6) - math.sqrt(2))
    assert np.linalg.norm(h.conj().T @ h - np.eye(3)) < TOL
    assert abs(synchronization_defect(h) - expected) < TOL
    assert synchronization_defect(h) > 0.0


def test_canonical_defect_completes_the_closure_amplitude():
    m = np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)
    d = canonical_defect(m)
    assert np.linalg.norm(m.conj().T @ m + d.conj().T @ d - np.eye(2)) < TOL
    assert np.linalg.norm(d - d.conj().T) < TOL
    assert np.min(np.linalg.eigvalsh(d)) >= -TOL


def test_exact_bell_branch_probabilities_and_concurrences():
    m = np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)
    d = canonical_defect(m)

    p_success = bell_branch_probability(m)
    p_failure = bell_branch_probability(d)
    c_success = bell_branch_concurrence(m)
    c_failure = bell_branch_concurrence(d)

    assert abs(p_success - 29 / 72) < TOL
    assert abs(p_failure - 43 / 72) < TOL
    assert abs(c_success - 24 / 29) < TOL
    assert abs(c_failure - 12 * math.sqrt(11) / 43) < TOL


def test_local_record_completion_consumes_average_entanglement():
    m = np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)
    d = canonical_defect(m)
    average = average_bell_concurrence((m, d))
    expected = (2 + math.sqrt(11)) / 6
    loss = 1 - expected

    assert abs(average - expected) < TOL
    assert abs(loss - (4 - math.sqrt(11)) / 6) < TOL
    assert average < 1.0
