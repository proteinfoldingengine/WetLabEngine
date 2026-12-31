import math
import numpy as np

from event_geometry import (
    bargmann_invariant,
    canonical_transport,
    fubini_study_distance,
    projector,
    support_projector,
    triangle_holonomy,
)

TOL = 1e-12


def phase_on_ray(projector_matrix: np.ndarray, unitary: np.ndarray) -> complex:
    values, vectors = np.linalg.eigh(projector_matrix)
    vector = vectors[:, np.argmax(values)]
    return np.vdot(vector, unitary @ vector)


def test_transport_maps_ordered_ray_and_reverses_by_adjoint():
    p = projector([1, 0, 0])
    q = projector([1, 1j, 0])
    u_pq = canonical_transport(p, q)
    u_qp = canonical_transport(q, p)

    assert np.linalg.norm(u_pq.conj().T @ u_pq - np.eye(3)) < TOL
    assert np.linalg.norm(u_pq @ p @ u_pq.conj().T - q) < TOL
    assert np.linalg.norm(u_qp - u_pq.conj().T) < TOL


def test_transport_is_covariant_and_uses_only_pair_support():
    p = projector([1, 0, 0])
    q = projector([1, 1, 0])
    omega = np.exp(2j * np.pi / 3)
    v = np.array([[omega ** (j * k) for k in range(3)] for j in range(3)], dtype=complex) / math.sqrt(3)

    u = canonical_transport(p, q)
    transformed = canonical_transport(v @ p @ v.conj().T, v @ q @ v.conj().T)
    support = support_projector(p, q)

    assert np.linalg.norm(transformed - v @ u @ v.conj().T) < TOL
    assert np.linalg.norm((u - np.eye(3)) @ (np.eye(3) - support)) < TOL


def test_equal_metric_triangles_have_opposite_bargmann_and_holonomy_phase():
    p = projector([1, 0])
    q = projector([1, 1])
    r_plus = projector([1, 1j])
    r_minus = projector([1, -1j])

    triples = [(p, q, r_plus), (p, q, r_minus)]
    overlaps = []
    bargmann_phases = []
    holonomy_phases = []
    for triple in triples:
        a, b, c = triple
        overlaps.append((np.trace(a @ b).real, np.trace(b @ c).real, np.trace(c @ a).real))
        bargmann_phases.append(np.angle(bargmann_invariant(a, b, c)))
        h = triangle_holonomy(a, b, c)
        holonomy_phases.append(np.angle(phase_on_ray(a, h)))

    assert np.allclose(overlaps[0], (0.5, 0.5, 0.5), atol=TOL)
    assert np.allclose(overlaps[1], overlaps[0], atol=TOL)
    assert abs(bargmann_phases[0] - math.pi / 4) < TOL
    assert abs(bargmann_phases[1] + math.pi / 4) < TOL
    assert abs(holonomy_phases[0] + math.pi / 4) < TOL
    assert abs(holonomy_phases[1] - math.pi / 4) < TOL


def test_triangle_holonomy_returns_first_ray_and_matches_bargmann_phase():
    p = projector([1, 0, 0])
    q = projector([1, 1, 0])
    r = projector([1, 1j, 1])
    h = triangle_holonomy(p, q, r)
    phase = phase_on_ray(p, h)
    bargmann = bargmann_invariant(p, q, r)

    assert np.linalg.norm(h.conj().T @ h - np.eye(3)) < TOL
    assert np.linalg.norm(h @ p @ h.conj().T - p) < TOL
    assert abs(abs(phase) - 1.0) < TOL
    assert abs(np.angle(phase) + np.angle(bargmann)) < TOL


def test_fubini_study_distance_is_fixed_by_overlap():
    p = projector([1, 0])
    q = projector([1, 1])
    assert abs(fubini_study_distance(p, q) - math.pi / 4) < TOL
