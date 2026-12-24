import math
import numpy as np

from process_phase import (
    algebra_rank,
    branch_cp_superoperator,
    coherent_port,
    loop_amplitude,
    projector,
)

TOL = 1e-12


def fixtures():
    p = projector(np.array([1.0, 0.0], dtype=complex))
    q = projector(np.array([1.0, 1.0], dtype=complex))
    r_plus = projector(np.array([1.0, 1.0j], dtype=complex))
    r_minus = projector(np.array([1.0, -1.0j], dtype=complex))
    return p, q, r_plus, r_minus


def test_equal_metric_triangles_have_opposite_bargmann_phases():
    p, q, r_plus, r_minus = fixtures()
    for r in (r_plus, r_minus):
        assert abs(np.trace(p @ q).real - 0.5) < TOL
        assert abs(np.trace(q @ r).real - 0.5) < TOL
        assert abs(np.trace(r @ p).real - 0.5) < TOL
    assert abs(np.angle(np.trace(p @ q @ r_plus)) - math.pi / 4) < TOL
    assert abs(np.angle(np.trace(p @ q @ r_minus)) + math.pi / 4) < TOL


def test_generated_algebra_saturates_before_face_orientation_appears():
    p, q, r_plus, r_minus = fixtures()
    assert algebra_rank([p]) == 2
    assert algebra_rank([p, q]) == 4
    assert algebra_rank([p, q, r_plus]) == 4
    assert algebra_rank([p, q, r_minus]) == 4


def test_opposite_holonomy_loops_define_same_actualized_cp_map():
    p, q, r_plus, r_minus = fixtures()
    m_plus = loop_amplitude(p, q, r_plus)
    m_minus = loop_amplitude(p, q, r_minus)
    expected_plus = (1.0 - 1.0j) * p / 4.0
    expected_minus = (1.0 + 1.0j) * p / 4.0
    assert np.linalg.norm(m_plus - expected_plus) < TOL
    assert np.linalg.norm(m_minus - expected_minus) < TOL
    assert np.linalg.norm(branch_cp_superoperator(m_plus) - branch_cp_superoperator(m_minus)) < TOL
    out_plus = m_plus @ p @ m_plus.conj().T
    out_minus = m_minus @ p @ m_minus.conj().T
    assert np.linalg.norm(out_plus - out_minus) < TOL
    assert abs(np.trace(out_plus).real - 1.0 / 8.0) < TOL


def test_coherent_recombination_exposes_erased_process_phase():
    p, q, r_plus, r_minus = fixtures()
    m_plus = loop_amplitude(p, q, r_plus)
    m_minus = loop_amplitude(p, q, r_minus)
    dark = coherent_port(m_plus, m_minus, math.pi / 2)
    bright = coherent_port(m_plus, m_minus, -math.pi / 2)
    assert np.linalg.norm(dark) < TOL
    bright_probability = np.trace(bright @ p @ bright.conj().T).real
    assert abs(bright_probability - 1.0 / 4.0) < TOL


def test_phase_rotation_never_changes_a_single_branch_cp_map():
    p, q, r_plus, _ = fixtures()
    m = loop_amplitude(p, q, r_plus)
    for phase in (0.13, -0.7, math.pi):
        rotated = np.exp(1.0j * phase) * m
        assert np.linalg.norm(branch_cp_superoperator(rotated) - branch_cp_superoperator(m)) < TOL
